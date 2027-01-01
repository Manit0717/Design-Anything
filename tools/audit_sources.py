"""Check source revisions and byte equality against the guide catalog. No network."""
from pathlib import Path
import csv,subprocess,hashlib,sys
base=Path(__file__).resolve().parents[1]
root=Path(sys.argv[1]).resolve()/'Files'
def table(name):
 with open(base/'research'/name) as f:return list(csv.reader(f,delimiter='\t'))[1:]
projects=sorted((root/'cloud-toolkit/repos').glob('[0-9][0-9]-*'))+[root/'Additional-Sources'/n for n in ('GSAP','rea')]
sources=table('licenses.tsv')
assert len(projects)==len(sources)==51
for d,row in zip(projects,sources):
 commit=subprocess.check_output(['git','-C',d,'rev-parse','HEAD'],text=True).strip()
 if commit!=row[0].split('/')[-1]:raise ValueError(d.name)
print('Verified 51 snapshot revisions')
files={}
for path,digest,_,_,url in table('catalog.tsv'):
 b=(root/'Skills'/path).read_bytes()
 if hashlib.sha256(b).hexdigest()!=digest:raise ValueError(path)
 if url:
  prefix,project,rel=path.split('/',2)
  repo=projects[int(project[:2])-1] if prefix=='repos' else projects[-1]
  if b!=(repo/rel).read_bytes():raise ValueError('Source mismatch '+path)
 files[path]=digest
print('Verified',len(files),'paths and',len(set(files.values())),'distinct guide hashes')
for _,name,path,n,_ in table('evidence.tsv'):
 line=(root/'Skills'/path).read_text().splitlines()[int(n)-1]
 if name not in line.lower():raise ValueError((path,n))
print('Verified',len(table('evidence.tsv')),'mechanism locations')
