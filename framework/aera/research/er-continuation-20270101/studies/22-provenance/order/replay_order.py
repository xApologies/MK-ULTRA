"""Observe the pinned control before inferring its recurrence. Run with a repository root."""
from pathlib import Path
from fractions import Fraction
import runpy, io, contextlib, sys
import numpy as np
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()) as saved:
    env=runpy.run_path(str(here.parent/'gate/replay_gate.py'))
assert saved.getvalue()==(here.parent/'gate/receipt.txt').read_text()
print('PASS pinned H2 and E043 re-entry checks')
order=runpy.run_path(str(here/'check_order.py'))
def observe(rows):
    mem=None
    snapshots=[]
    for n,(c,_) in enumerate(rows,1):
        # Map the second contact in the conserved-chain order (5,4).
        c=list(c);c[4],c[5]=c[5],c[4]
        mem=env['run'](c,True,env=mem)[1]
        if n in [3,5,6]:snapshots.append(mem['adj_memory'].ravel()[:2].copy())
    return snapshots
def recover(t):
    z,u,v=t
    p=(v[0]-v[1])/(u[0]-u[1]);q=v[0]-p*u[0]
    assert 0<p and 0<q and p+q<1
    # Compare all classes, no supplied numerical memory coefficients.
    def discrepancy(d):
        m=np.zeros(2);pairs=[]
        for i,x in enumerate(d,1):
            m=p*m+q*np.array([1+min(0,float(x))/104,1-max(0,float(x))/104])
            if i in [3,5,6]:pairs.append(m)
        return np.max(abs(np.array(pairs)-t))
    rank=sorted((discrepancy(d),d) for d in order['D'])
    assert rank[0][0]<256*np.finfo(float).eps<rank[1][0]
    return p,q,rank[0][1]
fits=[]
for w,rows in order['words']():
    p,q,d=recover(observe(rows))
    assert w in order['D'][d]
    fits.append((p,q,d))
assert len(fits)==20 and len(set(d for p,q,d in fits))==14
print('PASS 20 supplied orders. Three observed memory pairs recover the correct 14 exposure classes.')
# Check the known archival fractions only AFTER the blind fits are complete.
for p,q,d in fits:
    for x,y in [(p,Fraction(81,100)),(q,Fraction(9,100))]:
        assert abs(x-float(y))<256*np.finfo(float).eps
print('PASS both inferred factors match 81/100 and 9/100 on every replay. This is an implementation check.')
