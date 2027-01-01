"""Find concrete mechanism names and line locations. No source prose is copied."""
from pathlib import Path
import csv,re,sys
root=Path(__file__).resolve().parents[1]
folder=Path(sys.argv[1])/'Files/Skills'
patterns={
'motion':r'ScrollTrigger\.(?:refresh|batch|create|matchMedia)|gsap\.(?:context|timeline|matchMedia|quickTo|to|fromTo)|requestAnimationFrame|cancelAnimationFrame|useGSAP|useReducedMotion|useSpring|AnimatePresence|layoutId|startViewTransition|cubic-bezier|will-change|prefers-reduced-motion',
'scene':r'WebGLRenderer|PerspectiveCamera|ShaderMaterial|MeshStandardMaterial|useFrame|GLTFLoader|OrbitControls|gl_FragColor|Raycaster|setPixelRatio|BufferGeometry',
'accessibility':r'aria-(?:live|pressed|expanded|describedby|labelledby|hidden|invalid|atomic|current|controls|busy)|focus-visible|focus-within|showModal|tabindex|inert|skip link|WCAG 2[.][012]',
'interface':r'AbortController|setPointerCapture|pointercancel|aria-activedescendant|useOptimistic|useFormStatus|useChat|useCompletion|TextDecoderStream|ReadableStream|EventSource|IntersectionObserver|ResizeObserver',
'system':r'@property|@container|@layer|@theme|color-mix|oklch|light-dark|StyleX|createTheme|defineVars|Design Tokens Community Group|CSS Modules',
'architecture':r'Promise\.allSettled|Promise\.all|Suspense|useTransition|useDeferredValue|useSyncExternalStore|React\.lazy|React\.memo|useMemo|useCallback|useReducer|createContext|server actions|server components|dynamic import',
'performance':r'Largest Contentful Paint|Cumulative Layout Shift|Interaction to Next Paint|PerformanceObserver|fetchpriority|srcset|content-visibility|font-display|preconnect|resource hints|code splitting|tree shaking|web workers|virtualization',
'testing':r'getByRole|getByLabel|waitForResponse|toHaveScreenshot|toBeVisible|toHaveAccessibleName|axe-core|trace viewer|page\.route|page\.screenshot|page\.emulateMedia|mock service worker|fake timers|property-based testing|contract testing|snapshot testing',
'content':r'hreflang|sitemap\.xml|robots\.txt|Open Graph|schema\.org|JSON-LD|canonical URL|Intl\.NumberFormat|Intl\.DateTimeFormat|pluralization',
'delivery':r'canary deployment|blue.green deployment|git bisect|git revert|git worktree|git cherry-pick|semantic versioning|feature flags|branch protection|actions/checkout|pull_request_template',
'research':r'BM25|cosine similarity|vector search|full.text search|inverted index|knowledge graph|chunk overlap|topological sort|context window|retrieval.augmented generation',
'integration':r'Idempotency.Key|Retry.After|exponential backoff|circuit breaker|rate limiting|JSON Schema|structured output|webhook signature|OAuth 2\.0|stdio transport|server.sent events',
'workflow':r'acceptance criteria|dependency graph|critical path|implementation plan|test.driven development|red.green.refactor|decision log|rollback plan|task decomposition',
'review':r'heuristic evaluation|design critique|visual regression|root cause analysis|regression test|code smell|cyclomatic complexity|usability testing|design audit',
'direction':r'visual hierarchy|type scale|golden ratio|rule of thirds|negative space|art direction|font pairing|fluid type|optical sizing|variable font|baseline grid|responsive typography|editorial layout|focal point'}
rx=re.compile(r'(?<!\w)(?:'+'|'.join('(?P<'+key+'>'+pattern+')' for key,pattern in patterns.items())+r')(?!\w)',re.I)
rows=list(csv.reader(open(root/'research/catalog.tsv'),delimiter='\t'))[1:]
seen=set()
with open((Path(sys.argv[2]) if len(sys.argv)>2 else root/'research/evidence.tsv'),'w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['Specialist','Mechanism','Path','Line','Source'])
 for path,digest,_,__,url in sorted(rows,key=lambda r:not r[-1]):
  if digest in seen:continue
  seen.add(digest)
  matches=set()
  for n,line in enumerate((folder/path).read_text().splitlines(),1):
   for m in rx.finditer(line.lower()):
    name=m.group().lower()
    if name in matches:continue
    matches.add(name)
    w.writerow([m.lastgroup,name,path,n,url+'#L'+str(n) if url else ''])
