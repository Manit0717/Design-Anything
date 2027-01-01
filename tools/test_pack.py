from pathlib import Path
import re,csv,sys,subprocess,tempfile
from studio import camera,ratio
root=Path(__file__).resolve().parents[1]
def run(tool,*args):
 return subprocess.run([sys.executable,root/'tools'/tool,*args],text=True,capture_output=True)
assert ratio('000000','ffffff')==21
assert ratio('777777','ffffff')<4.5
assert camera(1,300,600,60)>camera(1,600,300,60)
with tempfile.TemporaryDirectory() as td:
 assert run('install.py',td).returncode==0
 assert run('install.py',td).returncode!=0
 skills=list(Path(td).glob('.agents/skills/*/SKILL.md'))
 assert len(skills)==16
 for p in skills:
  assert 'name: '+p.parent.name+'\n' in p.read_text()
 routes=Path(td)/'.agents/skills/apex-studio/routes.md'
 links=re.findall(r'\]\((.*?)\)',routes.read_text())
 assert len(links)==15 and all((routes.parent/link).exists() for link in links)
for q,k in [('scrolltrigger refresh','motion'),('shader webgl','scene'),('screen reader','accessibility'),('contrast','accessibility'),('playwright','testing')]:
 result=run('find.py',q,'--limit','1')
 assert 'design-'+k in result.stdout,(q,result.stdout,result.stderr)
rows=list(csv.reader(open(root/'research/catalog.tsv'),delimiter='\t'))[1:]
assert len(rows)==4154 and len(set(row[1] for row in rows))==2879
assert len((root/'research/methods.txt').read_text().splitlines())==51
print('Installation, overwrite protection, routes, search, calculations and catalog passed')
