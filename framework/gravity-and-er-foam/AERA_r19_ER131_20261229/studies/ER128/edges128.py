"""Edge information and the optional symmetric connectivity comparison.
All candidate subsets are tests of logical sufficiency, never probabilities.
"""
from itertools import product
from collections import Counter
from contact127 import subsets
from regions128 import connected,induced

def check(t):
    G,F,S,v,q,u,x,y=t.G,t.F,t.S,t.v,t.q,t.u,t.x,t.y
    # For each possible set of jointly observed pairs, group all eight
    # potential receiver rows by their exact observations.
    for seen in subsets(G[v]):
        fibers=Counter(frozenset(row&seen) for row in subsets(G[v]))
        assert set(fibers.values())=={2**(3-len(seen))}
        assert len(fibers)==2**len(seen)
    assert G[v]=={q,x,y}
    print(f'PASS {t.hosts}. All 64 combinations of observed pairs and candidate v rows. Each report with k seen pairs admits 2^(3-k) unrestricted row completions.')
    H=induced(G,F|S)
    assert H[v]==H[u]=={q}
    degrees=Counter(len(H[p]) for p in F)
    if t.hosts=='AB':
        assert degrees=={1:6,0:2} and not connected(H)
        print('PASS AB. Retaining fills and the P1 seam leaves two isolated fills. No spanning connected subgraph.')
        return
    assert degrees=={1:8,2:8} and connected(H)
    # Every edge meets one fill and one seam. Enumerating nonempty subsets
    # independently at each fill covers every possible connected graph once.
    fills=tuple(F)
    choices=[list(A for A in subsets(H[i]) if A) for i in fills]
    seen=Counter();n=total=0
    for chosen in product(*choices):
        graph={p:set() for p in H}
        for i,adj in zip(fills,chosen):
            graph[i].update(adj)
            for p in adj:graph[p].add(i)
        total+=1
        assert graph[v]==graph[u]=={q}
        assert all(graph.values())
        if connected(graph):
            n+=1
            seen[frozenset(graph[q])]+=1
    assert total==3**8==6561 and n==5**4+4*4*5**3==2625
    middle=H[q]-{u,v}
    assert len(middle)==4
    assert set(seen)=={frozenset({u,v}|R) for R in subsets(middle) if R}
    assert len(seen)==15
    assert connected(induced(H,set(H)-{u,v,q}))
    counts={d:sum(n for row,n in seen.items() if len(row)==d) for d in (3,4,5,6)}
    assert counts=={3:100,4:610,5:1180,6:735}
    print(f'PASS ABCD. {total} spanning subgraphs without isolates, {n} connected. All force the sole v neighbor q. The 15 q rows have connected graph counts by degree {counts}.')

