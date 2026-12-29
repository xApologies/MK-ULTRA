"""ER116. A structural control on the static registry, not a physical law.

One global assignment of typed appends and 20^4 monotone stage-dependent
restrictions of it have exactly the same current structural options. The count
is for a particular diagnostic class, on subset contexts, deleting full
registration labels only. No inverse move or execution is inferred.
"""
from itertools import combinations, permutations, product
from collections import Counter

def verify(r):
    if not __debug__: raise RuntimeError('Enable assertions.')
    joins = r['ep']
    assert len(joins) == 4
    assert len({x for _,a,i,b,j in joins for x in ((a,i),(b,j))}) == 8
    seeds = list(r['s2'].values())
    U = frozenset(range(4))
    sets = [frozenset(s) for k in range(5) for s in combinations(sorted(U),k)]
    words = [w for k in range(5) for w in permutations(sorted(U),k)]
    def available(h):
        return U.difference(h)
    # Check that these structural additions really have disjoint R10 ports.
    carriers = {}
    for h in words:
        S = frozenset(h)
        _,cc,_ = r['quotient'](seeds,joins,list(h))
        canon = frozenset(map(frozenset, cc))
        assert len(canon)==16-len(h)
        assert carriers.setdefault(S,canon)==canon
        seen = {x for k in h for _,a,i,b,j in [joins[k]] for x in ((a,i),(b,j))}
        assert available(h)=={k for k,(_,a,i,b,j) in enumerate(joins)
                              if (a,i) not in seen and (b,j) not in seen}
        for k in available(h): assert h+(k,) in words
    assert len(carriers)==len(set(carriers.values()))==16
    assert len(words)==65 and sum(len(available(h)) for h in words)==64
    assert sum(len(available(S)) for S in sets)==32
    print('PASS structural R10 appends. 65 ordered prefixes, 64 arrows, 16 subset carriers, 32 one-addition pairs.')
    # The same partial arrows are available in a fixed global assignment.
    # At context S restrict the assignment by removing whole labels D(S).
    # To leave options at S unchanged, exactly D(S) subset S is required.
    for S,D in product(sets,repeat=2):
        assert (available(S)-D == available(S)) == (D<=S)
        if D<=S:
            assert all(available(T)-D==available(T) for T in sets if S<=T)
            assert (available(())-D==available(())) == (not D)
    # Monotonicity of D factorizes, one independent upper set for each label.
    families = {}
    for i in U:
        cube = [S for S in sets if i in S]
        assert len(cube)==8
        options = []
        for bits in product((0,1),repeat=8):
            removed = frozenset(S for S,b in zip(cube,bits) if b)
            if all(T in removed for S in removed for T in cube if S<=T):
                options.append(removed)
        assert len(options)==20
        assert {frozenset(),frozenset(cube)}<=set(options)
        families[i]=options
    n=sum(1 for _ in product(*(families[i] for i in sorted(U))))
    assert n==20**4==160000
    print('PASS 20 possible removal supports per label, hence 160,000 monotone restriction schedules with unchanged local options.')
    # Compare formal path availability against readable availability. A pure
    # restriction may remove just a word. Improved readability does not create it.
    valid=0
    for v0,v1,s0,s1,k in product((False,True),repeat=5):
        if v0>v1 or s1>s0:continue
        x=k and v0 and s0
        y=k and v1 and s1
        assert (y and not x)==(k and v1 and not v0 and s1)
        assert (x and not y)==(k and v0 and s0 and not s1)
        valid+=1
    assert valid==18
    # -1 unavailable, 0 available and rejected, 1 available and accepted.
    # No environmental predicate value is assigned off the available domain.
    for u,v in product((-1,0,1),repeat=2):
        assert (v==1 and u!=1)==((u==-1 and v==1) or (u==0 and v==1))
        assert (u==1 and v!=1)==((v==-1 and u==1) or (v==0 and u==1))
    print('PASS 18 monotone visibility/support cases and 9 matched generator statuses.')
