"""Rebuild the two ER126 comparison charts from the pinned contact and square.
Labels denote chart positions, never algebraic values for the occupancy equation.
"""
from itertools import product, combinations
from types import SimpleNamespace
from collections import deque

def subsets(X):
    for k in range(len(X)+1):
        for S in combinations(X,k):
            yield set(S)

def distances(G,s):
    d={s:0}
    q=deque([s])
    while q:
        x=q.popleft()
        for y in G[x]:
            if y not in d:
                d[y]=d[x]+1
                q.append(y)
    return d

def build(data,r7,r10):
    assert data['construction']['identifications']==['l_12 ~ r_11']
    assert data['construction']['shared_state_label']=='N'
    assert not data['construction']['empty_set_mutated']
    assert data['construction']['fusion_relation']=='eta_star=(q,(L,l_12),(R,r_11),rho_star,FUSE)'
    assert data['formal_result']['physical_realization']=='NOT_CLAIMED'
    names={'q11':'A','q12':'B','q22':'C','q21':'D'}
    sides={names[s.name]:s.chirality for s in r10['s2'].values()}
    assert sides==dict(A='L',B='R',C='L',D='R')
    charts={s:data['input_'+('A' if k=='L' else 'B')]['matrix'] for s,k in sides.items()}
    xy=list(product(range(2),repeat=2))
    for h in 'AB':
        for r,c in xy:
            assert (charts[h][r][c]=='E')==bool(r7['label_raw']((h,r,c)))
    ports={h:[(h,r,c,0) for r,c in xy if charts[h][r][c]=='N'] for h in sides}
    pairs={k:(ports[names[h]][i],ports[names[g]][j]) for k,h,i,g,j in r10['ep']}
    assert len(set(sum(pairs.values(),())))==8
    a,b=pairs['p1']
    assert (a,b)==(r7['a_star']+(0,),r7['b_star']+(0,))
    assert (a,b)==(('A',0,1,0),('B',0,0,0))
    for hosts in ('AB','ABCD'):
        D={(s,r,c,z) for s in hosts for r,c in xy for z in (0,1)}
        labels={p:('E' if (charts[s][r][c]=='E')^bool(z) else 'N')
                for p in D for s,r,c,z in (p,)}
        layers={(h,z):('+' if labels[h,0,0,z]=='E' else '-') for h in hosts for z in (0,1)}
        for (h,z),sign in layers.items():
            assert all((labels[h,r,c,z]=='E')==((r==c)==(sign=='+')) for r,c in xy)
        P={k:p for k,p in pairs.items() if set(p)<=D}
        pi={p:frozenset({p}) for p in D}
        for p,t in P.values():
            pi[p]=pi[t]=frozenset({p,t})
            assert labels[p]==labels[t]=='N'
            assert layers[p[0],0]!=layers[t[0],0]
        Q=set(pi.values())
        assert all(len({labels[i] for i in K})==1 for K in Q)
        F={pi[p] for p in D if labels[p]=='E'}
        S={pi[p] for p,t in P.values()}
        assert (len(Q),len(F),len(S))==((15,8,1) if hosts=='AB' else (28,16,4))
        G={p:set() for p in Q}
        g={p:set() for p in D}
        for p in D:
            for k in (1,2,3):
                t=p[:k]+(1-p[k],)+p[k+1:]
                g[p].add(t)
                G[pi[p]].add(pi[t])
                assert labels[p]!=labels[t]
        assert all(len(G[p])==(6 if p in S else 3) for p in Q)
        u0,v0=a[:3]+(1,),b[:3]+(1,)
        u,q,v=pi[u0],pi[b],pi[v0]
        x,y=pi['B',0,1,1],pi['B',1,0,1]
        assert G[v]=={q,x,y} and not G[v]&F and G[v]&S=={q}
        assert G[q]<=F and {u,v}<=G[q]
        assert G[v]&G[u]=={q}
        assert len({s[0] for s in q})==2
        assert layers['A',1]=='-' and layers['B',1]=='+'
        assert layers['A',0]=='+' and layers['B',0]=='-'
        # The vertical comparisons share the sign pattern of the lower R01 pair.
        # With all ordered pairs in scope, (B1,A1) is also (+,-).
        four=[('A',0),('A',1),('B',0),('B',1)]
        cross={(i,j) for i in four for j in four if (layers[i],layers[j])==('+','-')}
        assert cross=={(('A',0),('A',1)),(('A',0),('B',0)),(('B',1),('B',0)),(('B',1),('A',1))}
        # Compare collapsing q to one vertex vs retaining distinct incident seed layers.
        L={s:set() for s in layers}
        for h in hosts:
            L[h,0].add((h,1));L[h,1].add((h,0))
        for p,t in P.values():
            L[p[0],0].add((t[0],0));L[t[0],0].add((p[0],0))
        assert distances(L,('A',1))['B',1]==3
        assert distances(G,u)[v]==2
        print(f'PASS {hosts}. {len(Q)} positions. Lower signs disagree at every contact. Distances in point and layer comparison graphs are 2 and 3.')
        yield SimpleNamespace(hosts=hosts,Q=Q,F=F,S=S,pi=pi,G=G,g=g,
                              u=u,q=q,v=v,x=x,y=y,a=a,b=b,v0=v0,u0=u0)

