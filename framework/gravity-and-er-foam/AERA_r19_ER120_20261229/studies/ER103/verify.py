"""Offline verification of ER103. No downloads or writes."""
from pathlib import Path
from hashlib import sha256
import sys,runpy
if not __debug__: raise RuntimeError("Please run without -O")
root=Path(__file__).resolve().parent
for row in (root/'archive.sha256').read_text().splitlines():
    claimed,path=row.split('  ',1)
    assert sha256((root/path).read_bytes()).hexdigest()==claimed,path
print('PASS six historical files match recorded hashes')
for name in ('seed','affinity','parity','replay','interval'):
    print('\n'+name+'.py',flush=True)
    runpy.run_path(str(root/(name+'.py')),run_name='__main__')
print('\nER103 verification complete.')
