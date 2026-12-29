"""ER111 optional support diagnostic for r19 (32.483).

Do NOT assume the physical state space, kernel, or weights for B.  Ask if
a partition of the 16 tagged chart positions with all 4 R10 null classes
retained *could* support a quotient Markov operator, conditionally on
normalized rows supported positively on all one-digit neighbors and only
there. Also test the weaker requirement of nonempty subsets of those
supports. Equal outgoing weight into a class requires equal support of those
classes. No numerical weights are assigned.
"""
from collections import Counter
from itertools import product
from descent import SITES, PORTS, SEAMS

def partitions(n):
    # Restricted growth strings. Number classes by first appearance.
    def extend(p):
        if len(p)==n:
            yield p
            return
        for i in range(2+max(p,default=-1)):
            yield from extend(p+(i,))
    yield from extend(())

def verify():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    X=tuple(product(PORTS,SITES))
    N={(a,s) for a,s in X if s in PORTS[a]}
    E=tuple(x for x in X if x not in N)
    pairs=[((a,PORTS[a][j]),(b,PORTS[b][j])) for a,b,j in SEAMS]
    nullclass={x:i for i,p in enumerate(pairs,1) for x in p}
    assert set(nullclass)==N
    neighbors={x:{y for y in X if y[0]==x[0] and sum(i!=j for i,j in zip(x[1],y[1]))==1} for x in X}
    assert all(len(S)==2 for S in neighbors.values())
    count=0
    compatible=Counter()
    independent=0
    two_way=0
    reduced=0
    b_visits=Counter()
    for parts in partitions(len(E)):
        count+=1
        occclass=dict(zip(E,parts))
        # For a normalized row supported on any subset of chart edges,
        # every member of a source class must reach a common nonempty
        # set of target classes. Intersect all available target sets.
        coarse={x:('N',i) for x,i in nullclass.items()}
        coarse.update({x:('E',i) for x,i in occclass.items()})
        common={}
        for x in X:
            available={coarse[y] for y in neighbors[x]}
            key=coarse[x]
            common[key] = common.get(key,available)&available
        if all(common.values()):
            reduced+=1
            assert all(len(K)==1 for K in common.values())
            assert Counter(coarse.values())=={k:2 for k in common}
            next_site={}
            for x in X:
                possible=[y for y in neighbors[x] if coarse[y] in common[coarse[x]]]
                assert len(possible)==1
                next_site[x]=possible[0]
            # Unique successors entail normalized one-target rows.
            assert all(next_site[next_site[x]]==x for x in X)
            b_visits[next_site[('B','00')]]+=1
        # Every class with positive total must meet both row supports.
        target={x:frozenset(occclass[y] for y in neighbors[x]) for x in N}
        if not all(target[a]==target[b] for a,b in pairs):continue
        assert len(set(target.values()))==1
        compatible[len(set(parts))]+=1
        # Automatically equal for all independent positive normalized rows
        # when and only when that common support is a singleton.
        independent+=all(len(K)==1 for K in target.values())
        # Reverse directions: distinct seam images remain distinguishable.
        back={x:frozenset(nullclass[y] for y in neighbors[x]) for x in E}
        if all(back[x]==back[y] for x,y in product(E,E) if occclass[x]==occclass[y]):
            two_way+=1
    assert count==4140
    assert compatible=={1:1,2:8} and independent==1
    assert two_way==0
    assert reduced==16 and b_visits=={('B','01'):8,('B','10'):8}
    print('PASS optional support test. 4,140 occupied partitions. Only 1 coarse and 8 split partitions match outgoing seam-class supports. Only coarse works for every independent row.')
    print('PASS if four distinct seams are retained and all reverse links are positive, 0 of 4,140 partitions satisfy the necessary two-way condition.')
    print('PASS permitting deleted links but keeping normalized rows. Exactly 16 partitions permit a common nonempty target at every class. Every site has one possible successor and returns in two moves. B0 visits u in 8 and v in 8.')
    print('Scope: conditional kernel on the tagged chart, with the displayed neighbor supports or their nonempty subsets. No physical state or numerical weight is inferred.')

if __name__=='__main__':verify()
