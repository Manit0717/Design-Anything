"""Build a public location index and an optional private full-text procedure library."""
import csv, hashlib, re, sqlite3, sys
from collections import Counter
from pathlib import Path
from urllib.parse import quote
base=Path(__file__).resolve().parents[1]
src=Path(sys.argv[1]).resolve()
db=Path(sys.argv[2]).resolve()
if base in db.parents or db.exists(): raise SystemExit('Use a new database outside the repository')
conn=sqlite3.connect(db)
conn.execute('create virtual table passages using fts5(path,heading,body,kind,topics)')
terms={
'direction':'art direction|typography|visual hierarchy|photography|hero section|font pairing|layout grid|palette',
'interface':'component state|empty state|loading state|form validation|onboarding|streaming ui|user flow|navigation menu',
'system':'design token|design system|theme provider|semantic color|css variable|component library|storybook',
'motion':'gsap|framer motion|scrolltrigger|keyframe|easing|spring animation|view transition|choreography',
'scene':'webgl|glsl|three[.]js|meshstandardmaterial|3d model|shader|react three fiber|raycast',
'accessibility':'aria-|wcag|screen reader|keyboard navigation|alt text|focus trap|reduced motion|color contrast',
'architecture':'server component|state management|dependency injection|composition pattern|component api|typescript|react hook',
'performance':'lighthouse|lazy load|layout shift|core web vitals|bundle size|tree shaking|profiling|waterfall|caching',
'content':'seo|metadata|copywriting|microcopy|localization|content strategy|canonical url',
'testing':'playwright|unit test|end.to.end test|regression test|test suite|test driven|browser test|visual diff',
'delivery':'deploy|pull request|release notes|continuous integration|github actions|rollback',
'workflow':'task decomposition|implementation plan|worktree|task list|checkpoint|subagent|dependency graph',
'research':'knowledge graph|reverse engineering|context window|embedding|retrieval|semantic search|documentation search',
'integration':'mcp server|tool call|oauth|webhook|api client|rate limit|connector',
'review':'code review|design review|review checklist|usability audit|quality gate|root cause'}
rules={k:re.compile(r'\b(?:'+v+')',re.I) for k,v in terms.items()}
sources=list(csv.reader(open(base/'research/licenses.tsv'),delimiter='\t'))[1:]
cache={}; counts=Counter(); out=[]
for *_,path in list(csv.reader(open(src/'skills-index.tsv'),delimiter='\t'))[1:]:
 raw=(src/'Files/Skills'/path).read_bytes()
 digest=hashlib.sha256(raw).hexdigest()
 if digest not in cache:
  text=raw.decode('utf-8-sig')
  tags=Counter(); sections=0; heading='Overview'
  for block in re.split(r'(?m)(^#{1,5} [^\n]+$)',text):
   if block.startswith('#'):heading=block.strip('# ');continue
   if not block.strip():continue
   hits=[k for k,v in rules.items() if v.search(heading+' '+block)]
   tags.update(hits)
   kind='example' if '```' in block else 'check' if re.search(r'\b(test|validate|verify|assert)\b',heading,re.I) else 'steps' if re.search(r'(?m)^\s*(?:[0-9]+[.)]|[-*]) ',block) else 'notes'
   conn.execute('insert into passages values(?,?,?,?,?)',(path,heading,block,kind,' '.join(hits)))
   sections+=1
  cache[digest]=(sections,','.join(k for k,_ in tags.most_common()) or 'unclassified')
  counts.update(tags.keys())
 url=''
 if path.startswith(('repos/','Additional-Sources/')):
  _,folder,rel=path.split('/',2)
  num=int(folder[:2]) if folder[:2].isdigit() else 51
  url=sources[num-1][0].replace('/tree/','/blob/')+'/'+quote(rel)
 out.append([path,digest,*cache[digest],url])
conn.commit()
print(len(out),len(cache),conn.execute('select count(*) from passages').fetchone(),counts)
with open(base/'research/catalog.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['Path','SHA256','Sections','Signals','Pinned source if tracked in snapshot']);w.writerows(out)
