"""Region requirements on fixed, and separately on induced, comparison graphs."""
from contact127 import subsets,distances
from collections import Counter

def induced(G,U):return {p:G[p]&U for p in U}
def connected(G):return bool(G) and len(distances(G,next(iter(G))))==len(G)

def check(t):
    Q,S,F,pi,G,q,v,x,y=t.Q,t.S,t.F,t.pi,t.G,t.q,t.v,t.x,t.y
    z=pi['B',1,1,1]
    P={h:{pi[a] for a in pi if a[0]==h} for h in t.hosts}
    C=lambda p:G[p]|{p}
    L=lambda U:{i for i in U if G[i]<=U}
    expand=lambda T:set().union(*(C(i) for i in T))
    assert all(any({i,j}<=U for U in P.values()) for i in Q for j in G[i])
    assert Q-set().union(*(L(U) for U in P.values()))==S
    K=C(q);D=expand({v,x,y});T=K|D
    assert K&P['B']==K&D=={q,v,pi['B',0,1,0],pi['B',1,0,0]}
    assert D==P['B']-{pi['B',1,1,0]}
    assert (len(K),len(D),len(K&D),len(T))==(7,7,4,10)
    assert L(K)=={q} and L(D)=={v,x,y} and D-K=={x,y,z}
    assert T==expand(C(v))
    for U in subsets(T):
        assert (q in L(U))==(K<=U)
        assert ({v,x,y}<=L(U))==(D<=U)
        assert (v in L(L(U)))==(U==T)
    print(f'PASS {t.hosts}. Host cover sees every cube edge and misses only the complete rows at seams. All 1024 subsets tested. K,D have sizes 7,7. Overlap 4. Union 10.')
    cases=Counter();connected_cases=Counter()
    for J in subsets({x,y,z}):
        U=K|J
        H=induced(G,U)
        assert H[q]==G[q] and H[v]=={q}|(J&{x,y})
        assert connected(H)==(J!={z})
        key=frozenset(H[v]);cases[key]+=1
        if connected(H):connected_cases[key]+=1
        assert (v in L(U))==({x,y}<=J)
        assert (v in L(L(U)))==(U==T)
    assert len(cases)==4 and set(cases.values())=={2}
    assert len(connected_cases)==4 and sum(connected_cases.values())==7
    print(f'PASS {t.hosts}. Eight regions preserve all of K. Seven are connected. All four induced v neighborhoods occur among connected regions.')
    # Requiring complete columns for *every* representative generates
    # disjoint blocks. This is a separate comparison, never a postulate.
    mates={p:{pi[a[:3]+(1-a[3],)] for a in p} for p in Q}
    blocks={frozenset({p}|mates[p]) for p in Q-F}
    assert set().union(*blocks)==Q and sum(map(len,blocks))==len(Q)
    assert len(blocks)==(7 if t.hosts=='AB' else 12)
    def close(U):return set().union(*(b for b in blocks if U&b))
    assert close(F)==Q and len(close(K))==11
    assert len(close(T))==(13 if t.hosts=='AB' else 14)
    total=at_q=has_K=two=0
    for group in subsets(blocks):
        U=set().union(*group)
        total+=1
        assert all(mates[i]<=U for i in U)
        if q not in U:continue
        at_q+=1
        Nq=G[q]&U;Nv=G[v]&U
        assert {t.u,v}<=Nq and q in Nv
        assert (x in Nv)==(pi['B',0,1,0] in Nq)
        assert (y in Nv)==(pi['B',1,0,0] in Nq)
        if K<=U:
            assert Nv=={q,x,y}
            has_K+=1
        two+=int(T<=U)
    assert (total,at_q,has_K,two)==((128,64,4,2) if t.hosts=='AB' else (4096,2048,128,64))
    print(f'PASS {t.hosts}. Of {total} unions of complete column blocks, {at_q} contain q, {has_K} contain K and {two} contain T. All containing K retain q,x,y at v.')

