"""ER100 offline checks. Run in this folder with Python 3.10+ and SymPy."""
from pathlib import Path
import runpy
import sys
if sys.flags.optimize:
    raise RuntimeError('Use ordinary Python without -O.')
root=Path(__file__).resolve().parent
for name in ['circulation','kernel_check','weights','layer','masks','resolution_check','wave_check']:
    print('\n'+name+'.py',flush=True)
    runpy.run_path(str(root/(name+'.py')),run_name='__main__')
print('\nCompleted all ER100 checks.')

