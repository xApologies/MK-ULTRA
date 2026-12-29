"""ER118 structural address recovery. Uses only the R10 four-seed fixture.
No assignment of T7 states, realized surfaces, or transferred quantities.
"""
from itertools import permutations,combinations

def verify(r):
    if not __debug__:raise RuntimeError('Enable assertions.')
    vertices=('q11','q12','q22','q21') # A, B, C, D
    hands={q.name:q.chirality for q in r['s2'].values()}
    assert tuple(map(hands.get,vertices))==('L','R','L','R')
    pairs=tuple(((i,p),(j,q)) for _,i,p,j,q in r['ep'])
    all_edges=frozenset(range(4))
    def maps(S,ordered=False,anchor=None):
        form=tuple if ordered else frozenset
        target={form(pairs[i]) for i in S}
        for images in permutations(vertices):
            f=dict(zip(vertices,images))
            if anchor is not None and f[anchor]!=anchor:continue
            if any(hands[v]!=hands[f[v]] for v in vertices):continue
            if {form((f[v],p) for v,p in pairs[i]) for i in S}==target:
                yield images

    ids=tuple(maps(all_edges))
    assert set(ids)=={vertices,vertices[2:]+vertices[:2]}
    assert tuple(maps(all_edges,ordered=True))==(vertices,)
    assert all(tuple(maps(all_edges,anchor=v))==(vertices,) for v in vertices)
    flip=dict(zip(vertices,vertices[2:]+vertices[:2]))
    assert all(tuple((flip[v],p) for v,p in pairs[i])==pairs[i^1][::-1] for i in all_edges)
    print('PASS full square, anonymous hand- and port-preserving maps. 2 undirected, 1 with order or a named host. Flip interchanges P1/P2 and P3/P4, reversing recorded roles.')
    # For a FIXED known S with P1 already present, count which
    # automorphisms of the corresponding incomplete diagram can move P1.
    ambiguous=set()
    for n in range(4):
        for T in combinations((1,2,3),n):
            S=frozenset(T)|{0}
            if any(v!=vertices for v in maps(S)):
                ambiguous.add(tuple(i+1 for i in sorted(S)))
    assert ambiguous=={(1,2),(1,2,3,4)}
    print('PASS 8 fixed diagrams containing P1. Only {1,2} and {1,2,3,4} admit anonymous port-preserving permutations moving P1.')
    # Conditional application of the diagonal branch to a literal cube model.
    # A fixed bit is not being interpreted as physical organization here.
    from itertools import product
    sites=tuple(product(range(2),repeat=3))
    edges={frozenset((x,y)) for x,y in combinations(sites,2) if sum(a!=b for a,b in zip(x,y))==1}
    assert len(edges)==12
    for hand in (0,1):
        filled={x for x in sites if sum(x)%2==hand}
        assert len(filled)==4 and all(len(edge&filled)==1 for edge in edges)
        assert sum(1 for x,y in combinations(filled,2) if frozenset((x,y)) in edges)==0
        def connected(S):
            seen={min(S)}
            while True:
                more=seen|{v for v in S for u in seen if frozenset((u,v)) in edges}
                if seen==more:return seen==set(S)
                seen=more
        assert [sum(connected(t) for t in combinations(filled,n)) for n in (1,2,3,4)]==[4,0,0,0]
        extra=set(sites)-filled
        assert [sum(connected(filled|set(t)) for t in combinations(extra,n))
                for n in range(5)]==[0,0,6,4,1]
        bottom={v for v in extra if v[2]==0}
        assert len(bottom)==2
        for k in range(3):
            for held in combinations(bottom,k):
                count=sum(connected(filled|set(t)) for t in combinations(extra-set(held),2))
                assert count==(6,3,1)[k]
    print('PASS both diagonal-complement cubes. Four occupied vertices, no occupied edge. Only singleton nonempty supports are connected inside the filled set.')
    print('PASS connected supersets on the same cube need two more vertices. 6, 3 or 1 minimum choices when 0, 1 or 2 lower nulls are kept outside.')
