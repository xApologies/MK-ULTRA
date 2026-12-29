"""Read-only offline checks for ER104. Run as python -B -u verify.py."""
from pathlib import Path
from hashlib import sha256
import sys,runpy
if not __debug__:raise RuntimeError("Run without -O")
root=Path(__file__).resolve().parent
for name in ('fusion','archive'):
    rows=(root/(name+'.sha256')).read_text().splitlines()
    for row in rows:
        expected,f=row.split('  ',1)
        if sha256((root/f).read_bytes()).hexdigest()!=expected:raise ValueError(f)
    print("PASS",name,len(rows),"source digests")
for name in ('registered','response','event','square','pair','handoff','replay','seam_grid'):
    print('\n'+name+'.py',flush=True)
    runpy.run_path(str(root/(name+'.py')),run_name='__main__')
print('\nER104 verification complete.')
