"""Conditional direct row support in (7.18). No numerical rule or dynamics."""
from itertools import combinations
from collections import Counter

def check(hosts,pi,occ,u0,v0,q,E):
    adj={x:set() for x in pi.values()}
    for i,j in combinations(pi,2):
        if i[0]==j[0] and sum(a!=b for a,b in zip(i,j))==1:
            x,y=pi[i],pi[j]
            adj[x].add(y); adj[y].add(x)
    # Include the self term. The comparison records potential uses, prior to any simplification.
    C={x:{x}|n for x,n in adj.items()}
    B={pi[x] for x in pi if x[0]=='B'}
    A={pi[x] for x in pi if x[0]=='A'}
    u,v=pi[u0],pi[v0]
    assert C[v]=={v,q,pi[('B',0,1,1)],pi[('B',1,0,1)]}
    assert q in C[v] and C[v]<=B and u not in C[v]
    outside={pi[('A',0,0,0)],pi[('A',1,1,0)],u}
    assert C[q]-B==outside and len(C[q])==7
    assert {z for z in C[v] if C[z]-B}=={q}
    assert A&B=={q}
    paths=[(i,z,v) for z in C[v] for i in C[z]]
    leaves={i for i,z,k in paths}
    assert leaves-B==outside and leaves&B==B-{pi[('B',1,1,0)]}
    assert len(paths)==19 and len(leaves)==10
    assert all(z==q for i,z,k in paths if i not in B)
    assert sum(i not in B for i,z,k in paths)==3
    assert Counter(z for i,z,k in paths)=={z:(7 if z==q else 4) for z in C[v]}
    # All subsets of the four first-stage records as possible complete supplied results.
    cuts=[]
    for n in range(5):
        for known in combinations(C[v],n):
            need=set().union(*(C[z] for z in C[v]-set(known)))
            if need<=B:cuts.append(frozenset(known))
            assert (need<=B)==(q in known)
    assert len(cuts)==8 and frozenset({q}) in cuts
    assert all({q}<=x for x in cuts)
    print(f'PASS {hosts}. Second update at v has 4 candidate inputs in B. Full two-step expansion has 19 paths to 10 old positions, 7 in B and 3 outside. All exterior paths use the first result at q.')
    print(f'PASS {hosts}. All 16 subsets of supplied first results checked. The 8 cutting every exterior path are exactly those including q. This tests potential operands, without authenticating the supplied result.')
    # Location-only support for the R10 history-reading example.
    distances={v:0}; todo=[v]
    for x in todo:
        for y in adj[x]:
            if y not in distances:
                distances[y]=distances[x]+1
                todo.append(y)
    e_dist={k:distances[pi[p]] for k,(p,_) in E.items()}
    if hosts=='ABCD':assert e_dist=={'p1':1,'p2':5,'p3':3,'p4':3}
    return e_dist

