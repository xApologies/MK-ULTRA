"""Study 35 offline checks, including immutable input hashes."""
import csv,hashlib,subprocess,sys
from pathlib import Path
if not __debug__: raise SystemExit('Enable assertions')
here=Path(__file__).resolve().parent
with (here/'sources.csv').open(encoding='utf8') as f:
    sources=list(csv.DictReader(f))
assert len(sources)==len({r['repository_path'] for r in sources})==21
for name in ['joint_history.csv','strand_history.csv']:
    r,=[r for r in sources if r['repository_path'].endswith('/'+name)]
    assert hashlib.sha256((here/'input'/name).read_bytes()).hexdigest()==r['sha256']
print("PASS  Study 35 ledger and both History inputs",flush=True)
for name in ['history','vera','delay','route']:
    p=here/(name+'_check.py')
    subprocess.run([sys.executable,'-I','-B','-X','utf8',str(p)],cwd=here,check=True)
manifest=here/'SHA256SUMS.txt'
if manifest.is_file():
    lines=manifest.read_text(encoding='utf8').splitlines()
    files={f.relative_to(here).as_posix():hashlib.sha256(f.read_bytes()).hexdigest() for f in here.rglob('*') if f.is_file() and f!=manifest and '__pycache__' not in f.parts}
    assert len(lines)==len(files) and {l[66:]:l[:64] for l in lines}==files
    print('PASS  Study 35 digests')
print('PASS  Four calculation programs. Physical attachment remains open.')
