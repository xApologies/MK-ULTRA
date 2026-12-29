"""Conditional incidence checks. Masks indicate allowed orientations only.
No material rates or physical activation, exchange or histories are chosen.
"""
from itertools import product
from collections import Counter

PAIRS=(('A','B'), ('D','C'), ('A','D'), ('B','C'))
ARCS=tuple(arc for e in PAIRS for arc in (e,e[::-1]))

def reach(s,edges):
    R={s}
    while True:
        new=R|{v for u,v in edges if u in R}
        if new==R:return R
        R=new

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    counts=Counter()
    cases=0
    for mask in product((False,True),repeat=8):
        edges={arc for arc,b in zip(ARCS,mask) if b}
        if ('A','B') not in edges:continue
        reverse=('B','A') in edges
        around={('B','C'),('C','D'),('D','A')}<=edges
        possible=reverse or around
        R=reach('B',edges)
        assert possible==('A' in R)
        if not possible:
            assert not any(u in R and v not in R for u,v in edges)
            assert any(v in R and u not in R for u,v in edges)
        # An allowed cycle admits an indicator vector in the incidence kernel.
        # No use of an arc is compelled. These are Boolean vectors, not units.
        others=sorted(edges-{('A','B')})
        has_vector=False
        for subset in product((False,True),repeat=len(others)):
            used={arc for arc,p in zip(others,subset) if p}|{('A','B')}
            balanced=all(sum(u==x for u,v in used)==sum(v==x for u,v in used) for x in 'ABCD')
            if balanced:
                assert 'A' in reach('B',used)
                has_vector=True
            cases+=1
        assert has_vector==possible
        counts[reverse,around]+=1
    assert counts=={(False,False):56,(False,True):8,(True,False):56,(True,True):8}
    print('PASS all 128 directed supports with AB available. 56 no return, 56 reverse only, 8 longer only, 8 both.',cases,'tested support/vector pairs.')
if __name__=='__main__':verify()
