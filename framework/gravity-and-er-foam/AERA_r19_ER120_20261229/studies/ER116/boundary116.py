"""ER116 proofs with finite checks. The symbols below mark distinctions only.
No numerical Bandwidth, effects, permitted couplings or contexts are assumed.
"""
from itertools import product,permutations
from collections import Counter

def prefix(u,v):return v[:len(u)]==u

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    labels=(1,2,3,4)
    words=[w for k in range(5) for w in permutations(labels,k)]
    sets={frozenset(w) for w in words}
    C=lambda s:s|{1}
    def move(w):return (1,)+tuple(i for i in w if i!=1)
    for s,t in product(sets,repeat=2):
        assert (C(s)==s)==(1 in s) and C(C(s))==C(s)
        if s<=t: assert C(s)<=C(t)
        if s<t and len(t-s)==1:
            assert C(t)==C(s)|(t-s) and ((C(s)==C(t))==(1 in t-s))
        # Every suffix without repetition is allowed exactly off the used set.
        assert (s==t)==all(s.isdisjoint(w)==t.isdisjoint(w) for w in words)
    for w,v in product(words,repeat=2):
        assert frozenset(move(w))==C(frozenset(w))
        assert move(move(w))==move(w) and ((move(w)==w)==(w[:1]==(1,)))
        if prefix(w,v):assert prefix(move(w),move(v))
    sizes=Counter(map(move,words))
    assert len(sizes)==16 and max(sizes.values())==5
    for image,n in sizes.items():
        w=image[1:]
        fiber={v for v in words if move(v)==image}
        assert fiber=={w}|{w[:i]+(1,)+w[i:] for i in range(len(w)+1)}
        assert n==len(w)+2
    assert not any(1 in w and prefix(w,(1,)) and prefix(w,(3,1)) for w in words)
    assert prefix((),(3,)) and not prefix((1,),(3,1))
    print('PASS all 16 registers and 65 histories. No P1-containing common prefix of 1 and 31. P1-first fibers:',sorted(Counter(sizes.values()).items()))

    # Every graph on two E and two P vertices, including the empty support.
    # Edge labels represent distinguishable next-B values. Both factorizations
    # must reproduce each edge. Isolated vertices impose no requirements.
    edges=tuple(product(('e0','e1'),('p0','p1')))
    checks=agreed=0
    for mask in product((False,True),repeat=4):
        support=tuple(e for e,m in zip(edges,mask) if m)
        reach={e:{e} for e in support}
        for e,f in product(support,repeat=2):
            if set(e)&set(f):reach[e].add(f)
        for mid in support:
            for e in support:
                if mid in reach[e]:reach[e]|=reach[mid]
        components={frozenset(v) for v in reach.values()}
        valid=0
        for values in product(('same','other'),repeat=len(support)):
            z=dict(zip(support,values))
            constant=all(len({z[e] for e in c})==1 for c in components)
            def factors(side):
                vertices=sorted({e[side] for e in support})
                return any(all(m[e[side]]==z[e] for e in support)
                           for m in (dict(zip(vertices,w)) for w in product(('same','other'), repeat=len(vertices))))
            assert constant==(factors(0) and factors(1))
            checks+=1;valid+=constant
        assert valid==2**len(components)
        agreed+=valid
    assert checks==81
    print('PASS 16 small joint supports,',checks,'binary edge labelings including empty support,',agreed,'admit both factorizations.')

    # Possibility of input differences in r19 (34.375), no assumed response.
    # If all arguments agree, the corresponding single-valued outputs agree.
    def outputs(*inputs):return (0,1) if any(inputs) else (0,)
    count=0
    for g,r,b,chi,e,o,c,adj in product((0,1),repeat=8):
        for G in outputs(g,r,b,chi,e):
            for R in outputs(r,G,chi):
                for B in outputs(b,o,c,e):
                    for X in outputs(chi,G,R,B,adj):
                        for E in outputs(e,G,X):
                            if not (b or o or c or e):assert not B
                            if not (r or G or chi):assert not R
                            if not (g or r or b or chi or e or o or c):assert not (G or R or B)
                            if not (b or o or c or e or E):
                                assert outputs(B,0,0,E)==(0,) # equal new O and C
                            count+=1
    print('PASS',count,'one-step equality patterns under the listed dependencies. This is a necessity test only.')
    # The endpoint-only control compares L->R at P1 and P3, R->L at P2 and P4.
    hands={'A':'L','B':'R','C':'L','D':'R'}
    pairs=[tuple(hands[v] for v in edge) for edge in ('AB','DC','AD','BC')]
    assert pairs==[('L','R'),('R','L')]*2
    for u,v in product((False,True),repeat=2):
        predicate=dict(zip(pairs[:2],(u,v)))
        assert [predicate[t] for t in pairs]==[u,v,u,v]
    print('PASS endpoint-only control. All four yes/no readings have the form (u,v,u,v).')

