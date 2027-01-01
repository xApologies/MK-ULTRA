"""Delay through archived H2, then E043 intake. Control copies, with no edge identification."""
from pathlib import Path
import runpy, contextlib, io, sys, csv
import numpy as np
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
with contextlib.redirect_stdout(io.StringIO()) as log:g=runpy.run_path(str(here.parent/'gate/replay_gate.py'))
assert log.getvalue()==(here.parent/'gate/receipt.txt').read_text()
model=runpy.run_path(str(here/'check_order.py'))
def run(rows):
    mem=None
    for c,_ in rows:
        u=list(c);u[4],u[5]=u[5],u[4]
        out=g['run'](u,True,env=mem)
        mem=out[1]
        assert out[3]
    return mem,out[4]['1']['candidate'].ravel()
def measure(m):
    z=g['trial'](m)
    assert np.all(z[0][0]['C']>0) and np.all(z[0][1]['C']>0)
    assert np.array_equal(z[0][0]['C'],z[0][1]['C'])
    assert z[-1].item(1)==1 and z[-1].item(0)==0 and 0<z[-1].item(2)<1
    return z[-1].item(2),g['gross'](z)
rows=dict(model['words']())
out={w:run(z) for w,z in rows.items()}
tolerance=256*np.finfo(float).eps
records=[]
for test in ['all','adj_memory','corridor_memory','chi','persistent_memory','reset']:
    observed={w:measure({k:z if test in ('all',k) else 0*z for k,z in m.items()}) for w,(m,_) in out.items()}
    for w,(x,y) in observed.items():
        records.append((test,w,x,y))
        for v,(r,s) in observed.items():
            same=(test in ('persistent_memory','reset') or model['digits'](rows[w])==model['digits'](rows[v]))
            assert (abs(x-r)<tolerance)==same and (abs(y-s)<tolerance)==same
    print('PASS',test,14 if test not in ('reset','persistent_memory') else 1,'classes for the right/center response ratio and total gross fraction')
x,y='143025','410325'
assert rows[x][-1][0]==rows[y][-1][0] and x[-1]==y[-1]
assert sorted(v for _,v in rows[x])==sorted(v for _,v in rows[y])
L=out[x][1];H=out[y][1]
np.testing.assert_allclose(L,H[[1,0,2]],rtol=0,atol=tolerance)
assert measure(out[x][0])[0]<measure(out[y][0])[0]-tolerance
print('PASS equal gross profile multiset and final stock, swapped R4 components, different fresh gross response')
print('Fixed strip and inherited simulation parameters. A supplied restart of equal new components, no net current.')
if '--write' in sys.argv:
    with (here/'reentry.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['control','ordered_sites','right_over_center_response','gross_per_direction_fraction']);w.writerows(records)
else:
    with (here/'reentry.csv').open() as f: earlier=list(csv.DictReader(f))
    assert len(records)==len(earlier)
    for record,a in zip(records,earlier):
        assert record[:2]==(a['control'],a['ordered_sites'])
        np.testing.assert_allclose(record[2:],list(map(float,list(a.values())[2:])),atol=tolerance,rtol=0)

