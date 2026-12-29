"""Small exact checks for the algebraic tests, independent of any physical parameters."""
from itertools import product
from collections import Counter
from pathlib import Path
import json

def verify():
    r=json.loads((Path(__file__).parent/'contact.json').read_text())
    assert r['construction']['quotient_vertex_count']==7
    # Slot order is a,b followed by the six other vertices of the R01 pair.
    # This tests the hypothetical additive ledger only. Integers are test coordinates.
    def push(v):return (v[0]+v[1],)+v[2:]
    annihilated=set()
    for v in product(range(-1,2),repeat=8):
        if not any(push(v)):annihilated.add(v)
    assert annihilated=={(-j,j)+(0,)*6 for j in range(-1,2)}
    for f,g in product(range(6),repeat=2):
        j=f-g; gross=f+g
        v=(-j,j)+(0,)*6
        assert not any(push(v)) and v[1]-v[0]==2*j
        assert gross>=abs(j) and (gross==abs(j))==(not f or not g)
        assert (gross+j,gross-j)==(2*f,2*g)
    print('PASS all 6,561 ternary eight-slot balances and 36 directed test pairs. Only opposite a,b entries are invisible to the single R01 sum projection.')
    # Either placement of a single positive record among two otherwise indistinguishable pairs.
    assignments=[w for w in product((False,True),repeat=2) if sum(w)==1]
    assert {w[0] for w in assignments}=={True,False}
    # b=A->B is not used as an event here. s is a dimensionless stress summand
    # for a logic test of two weak inequalities and a strict nonzero condition.
    checks=0
    for a,b,s,limit in product(range(5),repeat=4):
        assert (s>0 and a+s<=limit and b+s<=limit)==(0<s<=min(limit-a,limit-b))
        checks+=1
    # Check the zero-balance corollary of the simultaneous symmetric gradient
    # identity on all square edge subsets with binary support and test contents.
    edges=((0,1),(3,2),(0,3),(1,2))
    cases=0
    for mask in product((False,True),repeat=4):
        for c in product(range(3),repeat=4):
            delta=[0]*4; drop=0
            for keep,(i,j) in zip(mask,edges):
                if keep:
                    diff=c[j]-c[i]
                    delta[i]+=diff;delta[j]-=diff
                    drop+=diff**2
            assert sum(x*d for x,d in zip(c,delta))==-drop
            assert any(delta)==bool(drop)
            cases+=1
    print('PASS two indistinguishable transfer assignments,',checks,'stress inequality cases and',cases,'square gradient identities. Integer grids only check the proof.')
if __name__=='__main__':verify()
