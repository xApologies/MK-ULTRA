"""A test of the projected next-mark menu, with no identification to native Bandwidth."""
import contextlib,io,runpy
from pathlib import Path
from collections import Counter
if not __debug__:raise RuntimeError('Run with assertions enabled')
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(Path(__file__).with_name('check_clock.py')))
rows,words,pairs,controls=[g[key] for key in ('rows','all_words','pairs','controls')]

def menu(prefix):
    q='012012'
    for m in prefix:q=g['advance'](q,int(m))
    return tuple(sorted((int(i),int(r['debit'])) for (s,i),r in rows.items() if s==q))
def amount(prefix):
    return dict(menu(prefix)).get(0,None)
def compare(t,reader):
    return Counter((int(words[x][t-1][2][5]!=words[y][t-1][2][5]),int(reader(x[:t])!=reader(y[:t]))) for x,y in pairs)
expected={
    6:{(0,0):768},
    9:{(0,0):728,(1,0):40},
    10:{(0,0):436,(1,1):168,(0,1):96,(1,0):68},
    11:{(0,0):240,(1,1):116,(0,1):280,(1,0):132},
    12:{(0,0):510,(1,0):258}}
for t,ref in expected.items():
    assert compare(t,menu)==compare(t,amount)==ref
    print('PASS',t,'(H5 differs, projected menu differs) counts',ref)
for name,x,y,*_ in controls:
    deltas=[(t,amount(x[:t]),amount(y[:t])) for t in range(1,13) if amount(x[:t])!=amount(y[:t])]
    assert menu(x[:11])==menu(y[:11])==((0,3),(3,0))
    assert deltas=={'X/Y':[(10,3,0)],'equal K':[(10,0,3)]}.get(name,[])
    print('PASS',name,'mark-0 menu contrasts (sample, first debit, second debit)',deltas)
