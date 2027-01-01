"""Extend a private guide library with supporting Markdown and plain text."""
from pathlib import Path
import hashlib,sqlite3,sys
root=Path(sys.argv[1])/'Files/Skills'
db=Path(sys.argv[2]).resolve(strict=True)
if Path(__file__).resolve().parents[1] in db.parents:raise SystemExit('Keep local texts outside the repo')
cache=set()
with sqlite3.connect(db) as c:
 c.execute("delete from passages where kind='reference'")
 for p in sorted(root.rglob('*')):
  if p.is_symlink() or p.suffix.lower() not in {'.md','.mdx','.txt','.rst'} or p.name.lower()=='skill.md' or not p.is_file():continue
  raw=p.read_bytes()
  h=hashlib.sha256(raw).digest()
  if h in cache or not raw.strip():continue
  cache.add(h)
  text=raw.decode(errors='replace')
  c.execute('insert into passages values(?,?,?,?,?)',(str(p.relative_to(root)),p.stem,text,'reference',''))
 print(len(cache),'supporting documents')
