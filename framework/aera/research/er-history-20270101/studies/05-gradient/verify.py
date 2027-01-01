"""Usage: python3 -I -B verify.py [optional path to the repository work.tsv]."""
import sys,subprocess,hashlib
from pathlib import Path
if not __debug__:raise RuntimeError("Run with assertions enabled")
root=Path(__file__).resolve().parent
if (root/'SHA256SUMS.txt').exists():
    for entry in (root/'SHA256SUMS.txt').read_text().splitlines():
        digest,name=entry.split('  ',1)
        path=(root/name).resolve()
        assert root in path.parents and hashlib.sha256(path.read_bytes()).hexdigest()==digest,name
    print('Verified package manifest',flush=True)
checks=sorted(root.glob('*/check_*.py'))
assert len(checks)==9
for f in checks:
    args=[sys.executable,'-I','-B',str(f)]
    if f.name=='check_source_path.py' and len(sys.argv)>1:
        args.append(str(Path(sys.argv[1]).resolve()))
    print(f.relative_to(root),flush=True)
    subprocess.run(args,cwd=f.parent,check=True)
print('All nine files passed. These are conditional mathematical checks, not physical validation.')
