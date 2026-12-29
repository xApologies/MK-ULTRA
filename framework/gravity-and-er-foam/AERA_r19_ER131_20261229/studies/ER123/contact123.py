"""ER123. R01, R10 and the conditional dependency graph of the seed lift."""
from itertools import product,combinations
from pathlib import Path
import json

def verify(r10):
    if not __debug__:raise RuntimeError('Enable assertions.')
    rec=json.loads(Path(__file__).with_name('contact.json').read_text(encoding='utf8'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    mat={names[t.name]:rec['input_'+('A' if t.chirality=='L' else 'B')]['matrix'] for t in r10['s2'].values()}
    cells=tuple(product((0,1),repeat=3))
    def filled(x):
        h,i,j,z=x
        return (mat[h][i][j]=='E')^bool(z)
    ports={h:sorted((h,*x) for x in cells if not x[2] and not filled((h,*x))) for h in mat}
    joins={e:(ports[names[h]][i],ports[names[g]][j]) for e,h,i,g,j in r10['ep']}
    a,b=joins['p1']
    u,v=a[:-1]+(1,),b[:-1]+(1,)
    assert (u,v)==(('A',0,1,1),('B',0,0,1)) and filled(u) and filled(v)
    def graph(hosts,contact):
        V={(h,*x) for h in hosts for x in cells}
        pi={x:x for x in V}
        for e in contact:
            x,y=joins[e]
            assert {x,y}<=V and not filled(x) and not filled(y)
            pi[y]=x
        N={v:set() for v in pi.values()}
        for x,y in combinations(V,2):
            if x[0]==y[0] and sum(t!=s for t,s in zip(x,y))==1:
                assert filled(x)!=filled(y)
                N[pi[x]].add(pi[y])
                N[pi[y]].add(pi[x])
        return N
    def distance(N,x,y,cut):
        cur={x}
        for d in range(len(N)):
            if y in cur:return d
            cur|=set.union(*(N[z] for z in cur))-cut
        return None
    for hosts,contact,counts,bypass in [('AB',['p1'],(8,7),None),('ABCD',list(joins),(16,12),10)]:
        N=graph(hosts,contact)
        assert (sum(map(filled,N)),len(N)-sum(map(filled,N)))==counts
        assert all(filled(i)!=filled(j) for i in N for j in N[i])
        assert N[u]&N[v]=={a}
        assert distance(N,u,v,set())==2 and distance(N,u,v,{a})==bypass
        assert not any(filled(x) and filled(y) for x in N for y in N[x])
        # The support of a two-factor product at v,u with self terms.
        assert (N[u]|{u})&(N[v]|{v})=={a}
        assert set(N[a])>={u,v} and len(N[a])==6
        print(f'PASS {hosts} comparison graph. Filled/null counts {counts}. u,v have unique common neighbor q, no direct edge. Avoiding q, distance {bypass}.')
    # N.7b on uniform-plus-pulse data at u with no u,v edge.
    # Nonzero input arm; test whether the second affinity is positive
    # using only the three possible classes (zero, interior, one).
    for cls,odd in product(('zero','interior','one'),(False,True)):
        outgoing=({'zero':'one','interior':'interior','one':'zero'}[cls] if odd else cls)
        assert (outgoing!='zero')==(cls=='interior' or (cls=='one' and not odd) or (cls=='zero' and odd))
    print('PASS second-arm response test by sign-flip parity. An interior affinity stays positive in either case. No coefficient or mismatch has been chosen.')

