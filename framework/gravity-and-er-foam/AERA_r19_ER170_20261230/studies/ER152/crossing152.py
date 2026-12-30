"""ER152 | Recover a prior R37 pair from two R61 toy means and a known moved slot.
No claim that these observations or an authorized wrap occur at P1.
"""
from itertools import product
from collections import Counter
P=tuple(product(range(1,7),repeat=2))
D=tuple(product((0,1),(-1,1)))
def step(p,d):
    i,s=d
    q=list(p)
    q[i]=(q[i]-1+s)%6+1
    return tuple(q)
def observation(p,d):
    return d, sum(p)//2, sum(step(p,d))//2
sizes=Counter(observation(p,d) for p,d in product(P,D))
totals=Counter()
for p,d in product(P,D):
    i,s=d
    key=observation(p,d)
    _,y,z=key
    wrap=abs(z-y)>=2
    assert wrap==(p[i]==(6 if s>0 else 1))
    if wrap:
        assert y+z-3==p[1-i]
        assert sizes[key]==1
    else:
        parity=int((z-y)==1) if s>0 else int((z-y)==0)
        assert sum(p)==2*y+parity
        assert (sizes[key]==1)==(sum(p) in ((2,11) if s>0 else (3,12)))
    totals[wrap,sizes[key]==1]+=1
assert totals=={(True,True):24,(False,True):8,(False,False):112}
print('PASS For a known signed R37 slot step, two R61 means identify the ordered start in all 24 wraps and 8 of 120 nonwrap crossings.')
