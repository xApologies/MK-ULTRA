"""Run from an extracted copy with Python and SymPy. No network required."""
from pathlib import Path
import hashlib,subprocess,sys
if not __debug__:raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parent
hashes=root/'SHA256SUMS.txt'
if hashes.exists():
    for line in hashes.read_text().splitlines():
        digest,name=line.split('  ',1)
        f=(root/name).resolve()
        assert root in f.parents and hashlib.sha256(f.read_bytes()).hexdigest()==digest,name
    print('PASS all package digests',flush=True)
scripts=sorted(root.glob('*/check_*.py'))
assert len(scripts)==8
for script in scripts:
    print(script.relative_to(root),flush=True)
    subprocess.run([sys.executable,'-I','-B',str(script)],cwd=script.parent,check=True)
print('PASS all 8 programs. The native admission and all-time nonlinear stability claims are not established.')
