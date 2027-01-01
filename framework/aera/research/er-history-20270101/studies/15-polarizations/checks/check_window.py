"""Finite open record. Every identity uses rational linear algebra."""
import runpy
from pathlib import Path
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
replay=runpy.run_path(str(Path(__file__).with_name("check_occurrences.py")))['replay']
D=s.eye(6)-s.eye(6)[[1,2,3,4,5,0],:]
t=s.Symbol('t')
def matrix(blocks,mean):
    if mean:
        blocks=[s.diag(*[1/v for v in M*s.ones(36,1)])*M for M in blocks]
    rows=[]
    for n in range(1,17):
        w=s.diag(*[t if (j-n)%3==1 else 1 for j in range(6)])
        R=3*(blocks[n+1]+blocks[n-1]-2*blocks[n])+D.T*w*D*blocks[n]
        if mean:assert (R*s.ones(36,1)).applyfunc(s.expand)==s.zeros(6,1)
        rows.append(R[:5,:])
    return s.Matrix.vstack(*rows)
for c in range(1,8):
    _,_,B=replay(c)
    for mean in [False,True]:
        rank=35 if mean else 36
        # Deterministic row subsets for certificates, not model inputs.
        offset={3:9,7:6}.get(c,1) if mean else 1
        R=matrix(B,mean)[offset:,:rank]
        R0=R.subs(t,0);R1=R.subs(t,1)
        assert all(s.expand(v)==0 for v in R-(1-t)*R0-t*R1)
        ix=list(R0.T.to_DM().rref()[1])
        assert len(ix)==rank
        M=R0[ix,:].inv()*R1[ix,:]
        coeffs=[(-1)**j*a for j,a in enumerate(M.charpoly().all_coeffs())]
        assert coeffs[0]==1 and min(coeffs)>=0
        print('PASS route',c,'mean' if mean else 'sum','rank',rank,'certificate ends at interior layer',1+(max(ix)+offset)//5)
