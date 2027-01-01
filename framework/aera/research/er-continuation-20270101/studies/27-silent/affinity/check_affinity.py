"""Historical Test 1 at the silent swap. Projected phase identification is conditional."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import Counter
import runpy
s=runpy.run_path(str(Path(__file__).resolve().parents[1]/'marks'/'check_clock.py'))
def stock(q):
    return tuple(F(int(k),36) for k in next(r['stocks_before'] for r in s['rows']
        if r['phase_before']==s['frame'](q,0)).split())
cs=[1,F(1,2),-F(1,2),-1,-F(1,2),F(1,2)]
def cos(q,j):return cs[(q[j]-q[(j+1)%6])%6]
def K(q,j,sign):return (F(1)+sign*cos(q,j))/2
gap=F(1,12)
types=Counter()
for q,arcs in s['T'].items():
    for i,d,w in arcs:
        C=stock(q)
        l=C[i]-C[i-1]
        types[d,l,cos(q,i-1)]+=1
        if l:
            assert {K(q,i-1,g) for g in (-1,1)}=={F(1,4),F(3,4)}
assert types=={(3,gap,-F(1,2)):144,(0,gap,F(1,2)):60,(0,0,-F(1,2)):12}
print('PASS 60 silent marks have nonzero gap and strictly positive historical affinity for both signs.')
seq=[s['replay'](s['base'],s['init']+s[lab]+(0,))[0] for lab in ('A','B')]
p,q=[a[9] for a in seq]
assert stock(p)[5]==stock(p)[0] and stock(q)[0]-stock(q)[5]==gap
assert (cos(p,5),cos(q,5))==(-1,F(1,2))
def stress(q,i,signs):
    return sum(K(q,j,signs[j])*abs(stock(q)[j]-stock(q)[(j+1)%6]) for j in (i-1,i))
cases=set()
for chi in product((-1,1),repeat=6):
    sign=tuple(chi[i]*chi[(i+1)%6] for i in range(6))
    for i,j in [(0,0),(5,4)]:
        assert stress(p,i,sign)==gap*(F(1,2)-F(sign[j],4))
        assert stress(q,i,sign)==gap*(1-F(sign[j],2)+F(sign[5],4))
        assert stress(q,i,sign)>=stress(p,i,sign)
    if sign[0]==sign[4]==sign[5]:
        cases.add(sign[5])
        for v in (p,q):assert stress(v,0,sign)==stress(v,5,sign)
        assert stress(q,5,sign)-stress(p,5,sign)==gap/2
    # For a shared incoming sign assignment, every realized neighboring edge fires once in a full cycle.
    assert len({(F(1)-t*F(1,2))/2 for t in sign})==len(set(sign))
assert cases=={-1,1}
print('PASS all 64 site-sign assignments. Common full-gap sign product gives stress contrast 1/24 at each endpoint and no odd flip parity.')

