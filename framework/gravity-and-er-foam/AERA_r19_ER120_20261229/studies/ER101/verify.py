"""ER101 offline verification. Python 3.10+ with SymPy."""
import runpy
from pathlib import Path
import sys
if sys.flags.optimize: raise RuntimeError('Run without -O')
root=Path(__file__).resolve().parent
for name in ('structural','matching_check','permission','hel_wave','schedules','retention'):
    print('\n'+name+'.py',flush=True)
    runpy.run_path(str(root/(name+'.py')),run_name='__main__')
print('\nCompleted all ER101 checks.')

