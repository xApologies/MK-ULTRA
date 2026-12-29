"""ER121. Conditional test of exact descent for disjoint host cubes.
Only support and class labels enter. No operator values or ER weights are
assigned. The chart comparison is a mathematical control, not extra Fusion.
"""
from itertools import combinations,product
from pathlib import Path
import json

def verify(r10):
    if not __debug__:raise RuntimeError("Enable assertions")
    host=dict(q11='A',q12='B',q22='C',q21='D')
    data=json.loads((Path(__file__).resolve().parent/'contact.json').read_text(encoding='utf-8'))
    H=set(host.values())
    V=set(product(H,(0,1),(0,1),(0,1)))
    lower={x for x in V if x[-1]==0}
    occupied=set()
    for seed in r10['s2'].values():
        h=host[seed.name]
        mat=data['input_'+dict(L='A',R='B')[seed.chirality]]['matrix']
        for i,j,z in product(range(2),repeat=3):
            if (mat[i][j]=='E')!=bool(z):occupied.add((h,i,j,z))
    ports={h:sorted(p for p in lower-occupied if p[0]==h) for h in H}
    pairs={e:(ports[host[g]][i],ports[host[h]][j]) for e,g,i,h,j in r10['ep']}
    a,b=pairs['p1']
    assert (a,b)==(('A',0,1,0),('B',0,0,0))
    assert len(set(sum(pairs.values(),())))==8
    u,v=a[:-1]+(1,),b[:-1]+(1,)
    assert {u,v}<=occupied
    nb={x:{y for y in V if x[0]==y[0] and sum(i!=j for i,j in zip(x,y))==1} for x in V}
    assert all(len(S)==3 for S in nb.values())
    assert u in nb[a] and u not in nb[b] and v in nb[b] and v not in nb[a]
    assert not nb[u]&nb[v] and v not in nb[u]
    def label(x):
        h,i,j,z=x
        return i,j^int(h in 'BD'),z
    assert all(label(s)==label(t) for s,t in pairs.values())
    assert label(u)==label(v)
    # Each projected neighbor is a distinct label, so matching edge
    # weights across copies give equal class totals for arbitrary values.
    # No assumption on the actual ER values is used.
    def projected(x,q):
        return {q[y] for y in nb[x]}
    def classes(q):
        d={}
        for x,c in q.items():d.setdefault(c,set()).add(x)
        return d
    def failures(q):
        return {c for c,B in classes(q).items() if len({frozenset(projected(x,q)-{c}) for x in B})>1}
    totals=[]
    for k in range(5):
        for words in combinations(sorted(pairs),k):
            q={x:x for x in V}
            together={h:{h} for h in H}
            for e in words:
                s,t=pairs[e];q[t]=s
                merge=together[s[0]]|together[t[0]]
                for h in merge:together[h]=merge
            assert len(classes(q))==32-k
            assert failures(q)=={pairs[e][0] for e in words}
            if 'p1' in words:
                assert q[a]==q[b] and q[u]!=q[v]
                assert projected(a,q).isdisjoint(projected(b,q))
                assert projected(u,q)&projected(v,q)=={q[a]}
                assert q[v] not in projected(u,q)
                if words==('p1',):
                    # Merging the upper mates alone does not repair
                    # the two horizontal discrepancies at that class.
                    r=q.copy();r[v]=u
                    assert failures(r)=={a,u}
                    assert len(classes({x:r[x] for x in V if x[0] in 'AB'}))==14
            # Control reaches the class-count bound per connected host
            # component by identifying all corresponding chart positions.
            chart={x:(min(together[x[0]]),label(x)) for x in V}
            assert all(chart[pairs[e][0]]==chart[pairs[e][1]] for e in words)
            assert not failures(chart)
            assert all(len(projected(x,chart))==3 for x in V)
            for B in classes(chart).values():
                rep=next(iter(B))
                assert len(B)==len(together[rep[0]])
                assert {x[0] for x in B}==together[rep[0]]
                assert len({x in occupied for x in B})==1
            c=len({min(together[h]) for h in H})
            assert len(classes(chart))==8*c
            if words==('p1',):assert len({chart[x] for x in V if x[0] in 'AB'})==8
            totals.append((k,c))
    assert len(totals)==16 and totals[-1]==(4,1)
    print('PASS conditional operator descent. Each joined class fails the external support test in all 15 nonempty R10 subregisters. The two extra horizontal differences persist after also identifying the upper partners.')
    print('PASS matched-chart control. All 16 subregisters admit a structural comparison with eight classes per connected host component, assuming matched edge data. No such extra gluing is asserted.')
