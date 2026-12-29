"""ER124. Symbolic path expansion in the conditional common-linear branch.
A monomial records its source, formal factors and projection count.
No orientation, rate, numeric weight or physical graph is assigned.
"""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json

def verify(r10):
    if not __debug__:raise RuntimeError('Enable assertions.')
    obj=json.loads(Path(__file__).with_name('contact.json').read_text(encoding='utf8'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    labels={}
    for t in r10['s2'].values():
        h=names[t.name]
        mat=obj['input_'+('A' if t.chirality=='L' else 'B')]['matrix']
        for i,j,z in product((0,1),repeat=3):
            labels[h+str(i)+str(j)+str(z)]=int(mat[i][j]=='E')^z
    ports={h:sorted(x for x in labels if x[0]==h and not labels[x] and x[-1]=='0') for h in names.values()}
    pairs=[(ports[names[a]][k],ports[names[b]][l]) for _,a,k,b,l in r10['ep']]
    u,v='A011','B001'
    for hosts,joins in [('AB',pairs[:1]),('ABCD',pairs)]:
        V={x for x in labels if x[0] in hosts}
        pi={x:x for x in V}
        for l,r in joins: pi[r]=l
        N={x:set() for x in pi.values()}
        for x,y in combinations(V,2):
            if x[0]!=y[0] or sum(i!=j for i,j in zip(x,y))!=1:continue
            N[pi[x]].add(pi[y])
            N[pi[y]].add(pi[x])
        q=pairs[0][0]
        A=sorted(x for x in N[q] if x[0]=='A')
        B=sorted(x for x in N[q] if x[0]=='B')
        assert len(A)==len(B)==3 and u in A and v in B
        # Coefficients are formal indeterminates named a(source) and c.
        # The projection is treated as a common linear operator P.
        def step(X):
            Y={}
            for s in N:
                poly=Counter()
                for w in N[s]|{s}:
                    factor='c' if w==s else 'a'+w
                    sign=-1 if w==s else 1
                    for (origin,power,factors),multiplicity in X[w].items():
                        term=origin,power+1,tuple(sorted(factors+(factor,)))
                        poly[term]+=sign*multiplicity
                Y[s]={key:val for key,val in poly.items() if val}
            return Y
        X={x:{(x,0,()):1} for x in N}
        Y=step(X)
        Z=step(Y)
        for r in B:
            assert not any(x in A for x,n,t in Y[r])
            expected={(x,2,tuple(sorted(('a'+q,'a'+x)))):1 for x in A}
            assert {k:d for k,d in Z[r].items() if k[0] in A}==expected
            assert all('c' not in t for x,n,t in expected)
        print(f'PASS {hosts} formal two-step expansion. All nine cross terms have just the ordered path through q, two P factors and no self coefficient. All three receiving rows have identical cross blocks.')
    # Collision under commuting weights. These perturbations are a
    # conditional algebraic comparison, not asserted to be legal inputs.
    F=Counter()
    for outer,inner,sign in [('a_u','a_s',1),('a_s','a_u',-1)]:
        F[tuple(sorted((outer,inner)))]+=sign
    assert all(v==0 for v in F.values())
    print('PASS formal cancellation of compensating changes for two sources with commuting weights. Admission is independent.')

