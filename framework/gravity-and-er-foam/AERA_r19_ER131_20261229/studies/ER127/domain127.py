"""Operand coverage for the full and induced charts. No values of X are set."""
from contact127 import subsets,distances
from collections import Counter

def step(G,D):
    return {i for i in D if G[i]<=D}

def check(t):
    G,Q,F,S,u,q,v,x,y=t.G,t.Q,t.F,t.S,t.u,t.q,t.v,t.x,t.y
    d=distances(G,v)
    ball={i for i in d if d[i]<=2}
    assert len(ball)==10 and len(ball&F)==7 and ball-F=={q,x,y}
    for D in subsets(ball):
        assert (v in step(G,step(G,D)))==(D==ball)
    # Check the entire k-ball theorem with every subset of initial N positions.
    balls=[{i for i in Q if d[i]<=k} for k in range(max(d.values())+1)]
    sizes=[(len(C&F),len(C-F)) for C in balls]
    assert sizes==[(1,0),(1,3),(7,3),(7,7)]+([(8,7)] if t.hosts=='AB' else [(14,7),(14,12),(16,12)])
    n=0
    for added in subsets(Q-F):
        D=initial=F|added
        for C in balls:
            assert (v in D)==(C<=initial)
            D=step(G,D)
        n+=1
    print(f'PASS {t.hosts}. All 1024 subsets of the two-step inputs and {n} choices of initial N positions with all fills. Ball counts (E,N) = {sizes}.')
    assert all(any(e not in S|F and next(iter(e))[3]==1 for e in G[p]) for p in F)
    assert all(not (G[p]&F) for p in F)
    tested=0
    for R in subsets(S):
        D=F|R
        assert step(G,D)==R and step(G,R)==set()
        assert {x,y}.isdisjoint(D)
        # A separately defined induced graph.
        H={i:G[i]&D for i in D}
        assert step(H,D)==D
        assert H[v]==({q} if q in R else set())
        touched=set().union(*({i}|H[i] for i in H[v]|{v}))
        if q in R:
            assert H[q]==G[q] and touched=={q}|G[q] and len(touched)==7
            assert H[v]&H[u]=={q}
        else:
            assert touched=={v}
        tested+=1
    print(f'PASS {t.hosts}. All {tested} seam subsets. Full neighborhoods allow only seam rows initially, then none. Induced graph with q retained has 7 two-step addresses.')
    # All possible masks within the old six and three member stars. This is
    # an exhaustive support test; there is no probability or primitive scheduler.
    counts=Counter()
    for R in subsets(G[q]):
        for T in subsets(G[v]):
            C0=lambda i: {i}|(R if i==q else G[i])
            first={v}|T
            through={i for i in first if u in C0(i)}
            assert through==({q} if (u in R and q in T) else set())
            counts[u in R,q in T]+=1
    assert len(counts)==4 and set(counts.values())=={128}
    print(f'PASS {t.hosts}. Of {sum(counts.values())} two-row masks, {counts[True,True]} contain the u to q to v operand path.')

