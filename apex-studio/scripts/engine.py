"""Generate an offline design handoff from a JSON brief. Standard library only."""
from pathlib import Path
from graphlib import TopologicalSorter
from urllib.parse import urlsplit,urlunsplit
from html import escape
import json,math,re,sys
from studio import camera,ratio

def sequence(graph):
 missing={dep for deps in graph.values() for dep in deps}-graph.keys()
 if missing:raise ValueError('Unknown prerequisite '+str(sorted(missing)))
 planner=TopologicalSorter(graph)
 planner.prepare()
 stages=[]
 while planner.is_active():
  batch=sorted(planner.get_ready())
  stages.append(batch)
  planner.done(*batch)
 return stages

def closure(graph,node):
 parents={}
 for parent,dependencies in graph.items():
  for child in dependencies:parents.setdefault(child,set()).add(parent)
 found=set()
 pending=[node]
 while pending:
  key=pending.pop()
  if key not in found:
   found.add(key)
   pending.extend(parents.get(key,()))
 return sorted(found-{node})

def resolve(tokens):
 result={}
 for stage in sequence({k:[v[1:]] if v.startswith('$') else [] for k,v in tokens.items()}):
  for k in stage:
   if not re.fullmatch('[a-z][a-z0-9-]*',k):raise ValueError('Invalid token')
   value=tokens[k]
   result[k]=result[value[1:]] if value.startswith('$') else value
   if not re.fullmatch('#[a-fA-F0-9]{6}',result[k]):raise ValueError('Six digit color required')
 return result

def ensure(color,bg,minimum=4.5):
 if ratio(color,bg)>=minimum:return color
 ink=max(['#ffffff','#000000'],key=lambda x:ratio(x,bg))
 if ratio(ink,bg)<minimum:raise ValueError('Unreachable contrast')
 for i in range(1,256):
  out='#'+''.join('%02x'%round((a*(255-i)+b*i)/255) for a,b in zip(bytes.fromhex(color[1:]),bytes.fromhex(ink[1:])))
  if ratio(out,bg)>=minimum:return out

def fluid(lo,hi,start=360,end=1440):
 if not (0<lo<=hi and 0<start<end):raise ValueError('Invalid type interval')
 slope=(hi-lo)/(end-start)
 return f'clamp({lo/16:g}rem, {(lo-slope*start)/16:.5f}rem + {100*slope:.5f}vw, {hi/16:g}rem)'

def columns(width,minimum,gap,cap=12):
 if min(width,minimum,cap)<=0 or gap<0:raise ValueError('Invalid grid')
 return max(1,min(cap,int((width+gap)//(minimum+gap))))

def spring(t,frequency=12,damping=.8):
 if t<0 or frequency<=0 or damping<0:raise ValueError('Invalid spring')
 x=t*frequency
 if damping==1:return 1-(1+x)*math.exp(-x)
 if damping<1:
  w=math.sqrt(1-damping*damping)
  return 1-math.exp(-damping*x)*(math.cos(w*x)+damping*math.sin(w*x)/w)
 w=math.sqrt(damping*damping-1)
 return 1-((damping+w)*math.exp((-damping+w)*x)-(damping-w)*math.exp((-damping-w)*x))/(2*w)

def progress(y,start,end):
 if end<=start:raise ValueError('Invalid scroll range')
 return min(1,max(0,(y-start)/(end-start)))

def settle(offset,velocity,width):
 if width<=0:raise ValueError('Invalid width')
 return offset+.15*velocity>=width/2

def inventory(urls):
 out=[]
 for url in urls:
  p=urlsplit(url)
  if p.scheme not in ('http','https') or not p.hostname or p.username is not None:raise ValueError('Expected public web URL')
  key=urlunsplit((p.scheme,p.netloc.lower(),p.path or '/',p.query,''))
  if key not in out:out.append(key)
 return out

def budget(metrics):
 out={}
 for metric,limit in [('LCP',2500),('INP',200),('CLS',.1)]:
  data=sorted(metrics.get(metric,[]))
  if any(not math.isfinite(n) or n<0 for n in data):raise ValueError('Invalid metric')
  n=data[math.ceil(.75*len(data))-1] if data else None
  out[metric]={'p75':n,'limit':limit,'pass':None if n is None else n<=limit}
 return out

def compile_brief(b):
 palette=resolve(b['colors'])
 paper=palette['surface']
 for role in ('text','action'):
  palette[role]=ensure(palette[role],paper)
 palette['on-action']=ensure(paper,palette['action'])
 screens=[]
 for w,h in b['viewports']:
  screens.append(dict(width=w,height=h,columns=columns(w-48,256,24),
                      camera=round(camera(b['radius'],w,h,36)*1.08,4)))
 stages=sequence(b['tasks'])
 plan=dict(palette=palette,contrast={k:round(ratio(palette[k],paper),3) for k in ('text','action')},
           screens=screens,stages=stages,impact={k:closure(b['tasks'],k) for k in b['tasks']},
           inventory=inventory(b.get('urls',[])),metrics=budget(b.get('metrics',{})))
 css=':root{'+''.join('--'+k+':'+v+';' for k,v in palette.items())+'--title:'+fluid(40,112)+';}'
 css+="""
*{box-sizing:border-box}body{margin:0;padding:6vw;background:var(--surface);color:var(--text);font:1.1rem/1.5 system-ui}
h1{font-size:var(--title);line-height:1;max-width:15ch;letter-spacing:-.06em;overflow-wrap:anywhere}
a{display:inline-block;padding:.9rem 1.4rem;border-radius:3rem;background:var(--action);color:var(--on-action)}
a:focus-visible{outline:3px solid var(--text);outline-offset:6px}details{margin:2rem 0;border-top:1px solid;padding:1rem 0}summary{cursor:pointer}
"""
 easing=', '.join(f'{spring(i/30):.5f}' for i in range(31))
 css+='@keyframes enter{from{transform:translateY(1.2rem)}to{transform:none}}@media(prefers-reduced-motion:no-preference){h1{animation:enter 1s linear('+easing+')}}'
 title,headline,summary,cta=[escape(b[key]) for key in ('title','headline','summary','action')]
 sections=''.join('<details><summary>'+escape(k)+'</summary><p>'+escape(v)+'</p></details>' for k,v in b['details'].items())
 if not sections:raise ValueError('Add at least one detail')
 html=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{summary}"><link rel="stylesheet" href="theme.css">
<header>{title}</header><main><h1>{headline}</h1><p>{summary}</p><a href="#details">{cta}</a><section id="details" tabindex="-1">{sections}</section></main></html>"""
 return plan,css,html

if __name__=='__main__':
 plan,css,html=compile_brief(json.loads(Path(sys.argv[1]).read_text()))
 dest=Path(sys.argv[2])
 dest.mkdir(parents=True,exist_ok=False)
 for name,data in [('plan.json',json.dumps(plan,indent=2)),('theme.css',css),('index.html',html)]:
  (dest/name).write_text(data)
