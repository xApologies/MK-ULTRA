"""Test directed recovery on two supports and dependency on the closure rule.
All graph examples are structural comparisons. No data-dependent physics is supplied.
"""
from contact127 import distances,subsets
from collections import Counter
from itertools import product

def strong(G):
    # Reachability in both directions via one root.
    r=next(iter(G))
    if len(distances(G,r))!=len(G):return False
    H={i:set() for i in G}
    for i in G:
        for j in G[i]:H[j].add(i)
    return len(distances(H,r))==len(G)

def options(X):
    return {frozenset(S) for S in subsets(X) if S}

def count(t,restricted):
    # All possible first and second rows, asking only for directed paths.
    # Strong connectivity is monotone when more allowed edges are added.
    q,u,v=t.q,t.u,t.v
    V=t.S|t.F if restricted else t.Q
    H={i:t.G[i]&V for i in V}
    assert q in H[u] and v in H[q]
    X,Y=options(H[q]),options(H[v])
    fixed={(A,B) for A,B in product(X,Y) if v in A and strong(H|{q:A,v:B})}
    # Here q at step one needs only u to q, so the q row can omit v.
    # At step two the q to v edge belongs to a separate graph.
    first={A for A in X if strong(H|{q:A})}
    second={B for B in Y if strong(H|{v:B})}
    changing=set(product(first,second))
    assert fixed<=changing
    assert second=={b for a,b in fixed}
    def split(F):
        counts=Counter((u in a,q in b) for a,b in F)
        return tuple(counts[i] for i in [(True,True),(True,False),(False,True),(False,False)])
    if restricted:
        assert H[v]==H[u]=={q}
        if t.hosts=='AB':
            assert sum(not H[z] for z in H)==2
            assert len(fixed)==len(changing)==0
        else:
            assert len(fixed)==15 and fixed==changing
            assert fixed=={(frozenset({u,v})|a,frozenset({q})) for a in options(H[q]-{u,v})}
    else:
        assert len(second)==7
        Agroup={j for j in H[q] if next(iter(j))[0]=='A'}
        Bgroup=H[q]-Agroup
        assert len(Agroup)==len(Bgroup)==3
        # Independent component formula for each joint row.
        if t.hosts=='AB':
            assert first=={a for a in X if a&Agroup and a&Bgroup}
            expected={(a,b) for a,b in product(first,Y) if v in a and (a&(Bgroup-{v}) or b-{q})}
            assert (len(fixed),len(changing))==(189,343)
            assert split(fixed)==(60,48,45,36)
        else:
            assert first==X
            expected={(a,b) for a,b in product(first,Y) if v in a and (a-{v} or b-{q})}
            assert (len(fixed),len(changing))==(223,441)
            assert split(fixed)==(64,48,63,48)
        assert fixed==expected
        assert {b for a,b in fixed if u in a and q in b}=={b for b in Y if q in b}
    print(f"PASS {t.hosts} {'fills+seams' if restricted else 'full'}. Fixed graph {len(fixed)}, split {split(fixed)}. Independent stages {len(first)} x {len(second)} = {len(changing)}, split {split(changing)}. Order: both reads, first only, second only, neither.")

def closures(t):
    # One common raw graph D, seven distinct subgraphs with a common q row.
    q,u,v,x,y=t.q,t.u,t.v,t.x,t.y
    G=t.G
    I=t.pi['A',0,0,0]
    A=G[q]-{I}
    assert {u,v}<=A and len(A)==5
    # None indexes D, a set indexes the corresponding smaller graph.
    graphs={None:G}
    for S in options(G[v]):
        graphs[S]=G|{q:A,v:S}
    def tokens(G):return {(i,j) for i in G for j in G[i]}
    states=set(graphs)
    stable=states-{None}
    assert len(stable)==7
    assert all(strong(g) and q in g[u] and {u,v}<=g[q] for g in graphs.values())
    assert len({frozenset(graphs[s][q]) for s in stable})==1
    results=set()
    # A common raw operation that returns D. This is a logical control only.
    U={i:None for i in states}
    old=frozenset({q,x,y})
    monotone=[]
    for S in stable:
        C={s:s for s in stable}; C[None]=S
        assert set(C.values())==stable=={i for i in states if C[i]==i}
        assert all(C[C[i]]==C[i] for i in states)
        assert all(C[U[C[i]]]==C[U[i]] for i in states)
        assert all(tokens(graphs[C[i]])<=tokens(graphs[i]) for i in states)
        results.add(frozenset(graphs[C[U[old]]][v]))
        if all(tokens(graphs[C[i]])<=tokens(graphs[C[j]])
                for i,j in product(states,repeat=2) if tokens(graphs[i])<=tokens(graphs[j])):
            monotone.append(S)
    assert results==options({q,x,y})
    assert sum(q in S for S in results)==4
    assert monotone==[old]
    print(f'PASS {t.hosts}. Seven edge-deleting idempotents on one carrier, same fixed family and input. All seven nonempty v rows, four with q. Only the full v row is compatible with the additional monotonicity test.')
    # Direct face detours that avoid both immediate reversals.
    walk1=[u,q,t.pi['A',0,0,0],t.pi['A',0,0,1],u]
    walk2=[q,v,t.x,t.pi['B',0,1,0],q]
    D=G|{q:G[q]-{u},v:G[v]-{q}}
    assert all(j in D[i] for w in [walk1,walk2] for i,j in zip(w,w[1:]))
    assert strong(D)
    print(f'PASS {t.hosts}. Both directed face returns exist without either direct reverse edge.')

def check(t):
    count(t,False)
    count(t,True)
    closures(t)

