"""ER109. Source-image-preserving maps of a static Fusion carrier.

This test concerns motion of points, not motion of a state on the carrier.
No dynamics are supplied. Addresses follow the ER107 local alignment.
"""
from itertools import product, combinations
from math import prod
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

SEEDS = 'ABCD'
SITES = ('00','01','10','11')
NULL = {'A':('01','10'),'B':('00','11'),'C':('01','10'),'D':('00','11')}
EDGES = (('A','B',0),('D','C',0),('A','D',1),('B','C',1))


def carrier(seeds, edges):
    points = {(s,i) for s in seeds for i in SITES}
    q = {x:frozenset([x]) for x in points}
    for a,b,j in edges:
        x,y=(a,NULL[a][j]),(b,NULL[b][j])
        assert len(q[x])==len(q[y])==1
        q[x]=q[y]=frozenset([x,y])
    im={s:{q[s,i] for i in SITES} for s in seeds}
    assert all(len(X)==4 for X in im.values())
    return q,im


def seam_destinations(q, im, edges):
    for a,b,j in edges:
        port=q[a,NULL[a][j]]
        pairs={(x,y) for x,y in product(im[a],im[b]) if x==y}
        assert pairs=={(port,port)}
        # Equality of complete target sets is stronger than taking their union.
        sub=lambda X:{frozenset(s) for i in range(len(X)+1) for s in combinations(X,i)}
        assert sub(im[a]) & sub(im[b]) == {frozenset(), frozenset([port])}
    return len(edges)


def verify():
    q,im=carrier("AB", EDGES[:1])
    assert len(set(q.values()))==7
    assert seam_destinations(q,im,EDGES[:1])==1
    p=q['A','01']
    assert p==q['B','00']
    for site in ('01','10'):
        u=q['B',site]
        assert u in im['B'] and u not in im['A']
        # Counterexample if preserving the A image is dropped.
        f={x:(u if x==p else x) for x in set(q.values())}
        assert f[q['A','01']]==f[q['B','00']]==u
        assert {f[x] for x in im['B']}<=im['B']
        assert not {f[x] for x in im['A']}<=im['A']
        # Keeping occurrences apart permits distinct outputs; no descent to p.
        assert q['A','01']!=q['B',site]
    print('PASS one contact, 16 source-local target pairs, only the shared point descends.')
    print('PASS dropping A-image preservation permits either B target as a bare point map.')

    q,im=carrier(SEEDS, EDGES)
    Q=set(q.values())
    assert len(Q)==12
    assert seam_destinations(q,im,EDGES)==4
    # Under source containment, each image vertex must belong to every
    # source that contains its input. Add N/E label preservation separately.
    def isnull(x):
        return len(x)==2  # In this saturated four-seed chart only.
    allowed={x:set.intersection(*(V for V in im.values() if x in V)) for x in Q}
    assert all(allowed[x]=={x} for x in Q if isnull(x))
    assert prod(len(d) for d in allowed.values())==4**8
    choices={x:[y for y in allowed[x] if isnull(x)==isnull(y)] for x in Q}
    assert prod(len(d) for d in choices.values())==2**8
    total=perms=0
    for ys in product(*choices.values()):
        f=dict(zip(choices,ys))
        assert all(f[x]==x for x in Q if isnull(x))
        assert all({f[x] for x in V}<=V for V in im.values())
        total+=1
        perms+=len(set(ys))==len(Q)
    assert (total,perms)==(256,16)
    print('PASS 4 shared points fixed under source containment. 65536 maps before label restriction.')
    print('PASS 256 also preserve N/E labels, 16 bijective. These are static maps only.')

if __name__=='__main__':
    verify()
