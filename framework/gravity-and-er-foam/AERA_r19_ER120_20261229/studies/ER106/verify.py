from pathlib import Path
import runpy,sys
if not __debug__:raise RuntimeError('Run with assertions enabled')
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
for name in ('evidence','pushout','reversal','itinerary','transport'):
    print('\n'+name+'.py')
    runpy.run_path(str(d/(name+'.py')),run_name='__main__')
print('\nER106 verification complete. The tested comparisons do not select a physical lift.')
