"""Probe a trusted cloud-toolkit installation with isolated disposable inputs."""
import os,sys,tempfile,subprocess,json,concurrent.futures
from pathlib import Path
root=Path(sys.argv[1]).resolve(strict=True)
def probe(name):
 with tempfile.TemporaryDirectory() as tmp:
  home=Path(tmp)
  demo=home/'project'
  demo.mkdir()
  (demo/'main.js').write_text("export function OrbitSample(){return 42}\n")
  env=dict(HOME=tmp,PATH=os.environ['PATH'],CI='1',DO_NOT_TRACK='1',NO_COLOR='1',TMPDIR=tmp,XDG_CONFIG_HOME=tmp+'/.config',PYTHONDONTWRITEBYTECODE='1')
  def run(cmd,flag='',stdin=None):
   p=subprocess.run(cmd,input=stdin or '',cwd=demo,env=env,timeout=45,text=True,capture_output=True)
   if p.returncode or flag.lower() not in (p.stdout+p.stderr).lower():
    raise ValueError((p.stdout+p.stderr)[-350:])
   return p.stdout
  binary=root/'bin'/name
  if name=='repomix':
   run([binary,'.','-o','sample.xml'])
   assert 'OrbitSample' in (demo/'sample.xml').read_text()
   return 'packed source'
  if name=='codegraph':
   run([binary,'init'])
   run([binary,'query','OrbitSample'],'OrbitSample')
   return 'indexed symbol lookup'
  if name=='gsap':
   source=root.parent/'Toolkit-Copy/Files/Additional-Sources/GSAP/dist/gsap.js'
   run(['node','-e',"""const {gsap}=require(process.argv[1]);let p={x:0};const a=gsap.timeline({paused:true}).to(p,{duration:1,x:100,ease:'none'});for(let t of [0,.5,1,.25]){a.progress(t);if(p.x!==100*t)throw Error('wrong value')}""",source])
   return 'timeline forward and reverse seek'
  if name=='ui-search':
   run([sys.executable,root/'repos/15-ui-ux-pro-max-skill/src/ui-ux-pro-max/scripts/search.py','restaurant','--design-system'],'restaurant')
   return 'generated restaurant system'
  if name=='motion':
   subprocess.run(['node','smoke.cjs'],cwd=root/'motion',env=env,check=True,timeout=35,capture_output=True)
   return 'Framer Motion, Shimmer and Geist render'
  if name in commands:
   args,expected=commands[name]
   run([binary,*args.split()],expected)
   return args
  requests=[{'id':1,'method':'initialize','params':{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'design-check','version':'1'}}},{'method':'notifications/initialized'},{'id':2,'method':'tools/list','params':{}}]
  import threading,queue
  replies=queue.Queue()
  results={}
  proc=subprocess.Popen([binary,*servers[name]],cwd=demo,env=env,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
  def reader():
   for line in proc.stdout:
    if line.startswith('{'):replies.put(json.loads(line))
   replies.put(None)
  threading.Thread(target=reader,daemon=True).start()
  try:
   for item in requests:
    proc.stdin.write(json.dumps(dict(item,jsonrpc='2.0'))+'\n')
    proc.stdin.flush()
    if 'id' not in item: continue
    while True:
     result=replies.get(timeout=25)
     if result is None:raise ValueError('Server closed')
     if result.get('id')==item['id']:
      results[item['id']]=result['result']
      break
  finally:
   proc.stdin.close()
   try:proc.wait(timeout=3)
   except subprocess.TimeoutExpired:
    proc.kill()
    proc.wait()
  assert results[1]['serverInfo'] and results[2]['tools']
  return 'MCP negotiation and listing of '+str(len(results[2]['tools']))+' tools'
commands={'ecc':('catalog components --json','nextjs'),'impeccable':('detect --list-rules --json','color'),'rtk':('read main.js','OrbitSample'),'astryx':('component Button','Button'),'rea':('capabilities','evidence_records'),'github-mcp-server':('list-scopes','read'),'transitions-dev':('list','free')}
servers={'playwright-mcp':['--headless','--isolated'],'context7-mcp':[],'graphify-mcp':[],'serena':['start-mcp-server','--enable-web-dashboard','false','--enable-gui-log-window','false']}
def report(name):
 try:return name+' PASS '+probe(name)
 except Exception as e:
  if '--verbose' in sys.argv:print(name,repr(e),file=sys.stderr)
  return name+' UNVERIFIED '+type(e).__name__
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(3) as pool:
  rows=list(pool.map(report,[*commands,*servers,'repomix','codegraph','gsap','motion','ui-search']))
 print(*rows,sep='\n')
 sys.exit(any('UNVERIFIED' in r for r in rows))
