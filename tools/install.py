"""Install the reviewed original skill folders into a chosen project without overwrites."""
import shutil,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
if len(sys.argv)!=2:raise SystemExit('Usage: python3 tools/install.py /path/to/project')
project=Path(sys.argv[1]).resolve(strict=True)
target=project/'.agents'/'skills'
if not target.resolve().is_relative_to(project):raise SystemExit('Destination leaves project')
folders=[root/'apex-studio',*sorted((root/'skills').glob('design-*'))]
if len(folders)!=16:raise SystemExit('Incomplete skill pack')
for folder in folders:
 if not (folder/'SKILL.md').is_file() or (target/folder.name).exists():raise SystemExit('Missing or already installed: '+folder.name)
for folder in folders:
 shutil.copytree(folder,target/folder.name,ignore=shutil.ignore_patterns('__pycache__'))
routes=target/'apex-studio/routes.md'
routes.write_text(routes.read_text().replace('../skills/design-','../design-'))
print('Installed',len(folders),'skills in',target)
