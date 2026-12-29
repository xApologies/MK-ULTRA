"""ER102 offline verification. Python 3.10+ with SymPy."""
import runpy
from pathlib import Path
import sys
if sys.flags.optimize: raise RuntimeError('Run without -O')
root=Path(__file__).resolve().parent
for name in ('address','pairgate','seed_lift','dynamics','probes'):
    print('\n'+name+'.py',flush=True)
    runpy.run_path(str(root/(name+'.py')),run_name='__main__')
print('\nCompleted all ER102 checks.')

