"""Finite incidence and quotient checks, using the original R10 operations.
No History ordering or ER activity assigned to a registration order."""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import json

def verify(r):
    charts=list(r['s2'].values())
    ep=r['ep']
    assert [e[1:] for e in ep]==[('q11',0,'q12',0),('q21',0,'q22',0),
                                  ('q11',1,'q21',1),('q12',1,'q22',1)]
    cells=json.loads(Path(__file__).with_name('contact.json').read_text())
    for p in 'AB':
        mat=cells['input_'+p]['matrix']
        assert all(sorted(row)==['E','N'] for row in mat)
        assert all(sorted(col)==['E','N'] for col in zip(*mat))
    # The bottom square has all four possible N to E edges. Indices within
    # each label are unordered here, except for the registered port names.
    edges=[((s.name,i),(s.name,j)) for s in charts for i in (0,1) for j in (2,3)]
    def state(subset):
        _,cls,labs=r['quotient'](charts,ep,subset)
        fib={v:frozenset(c) for c in cls for v in c}
        m={v:len(fib[v]) for v in fib}
        k=len(subset)
        assert len(cls)==16-k and Counter(m.values())==+Counter({1:16-2*k,2:2*k})
        assert len({(fib[i],fib[j]) for i,j in edges})==16
        assert Counter(m[j]-m[i] for i,j in edges)==+Counter({-1:4*k,0:16-4*k})
        # Two-step incidence through a tagged null compared with its image.
        tagged={(v,w) for i,v in edges for j,w in edges if i==j}
        projected={(v,w) for i,v in edges for j,w in edges if fib[i]==fib[j]}
        assert len(tagged)==16 and tagged<=projected
        added=projected-tagged
        assert len(added)==8*k and all(v[0]!=w[0] for v,w in added)
        for idx in subset:
            _,a,i,b,j=ep[idx]
            side1=[w for v,w in edges if v==(a,i)]
            side2=[w for v,w in edges if v==(b,j)]
            assert len(side1)==len(side2)==2
            assert set(product(side1,side2))|set(product(side2,side1))<=added
            assert len(set(product(side1,repeat=2))|set(product(side2,repeat=2)))==8
        if k==4:
            assert all(m[v]==2-int(labs[v]=='E') for v in fib)
        return m,cls,labs
    for order in permutations(range(4)):
        u=state([])[0]
        for k,idx in enumerate(order):
            w=state(order[:k+1])[0]
            _,a,i,b,j=ep[idx]
            assert {v for v in u if w[v]!=u[v]}=={(a,i),(b,j)}
            assert sum(w[j]-u[j]!=w[i]-u[i] for i,j in edges)==4
            u=w
    print('PASS 24 orders, each step changes incidence on exactly 4 of 16 bottom edges. All full bottom masks satisfy m = 2 - o.')
    print("PASS the quotient adds exactly 8 ordered cross-host two-edge pairs per registered null. This gives no admissibility.")
    cases=0
    for selected in product((0,1,2),repeat=4):
        # 0 no seam, 1 bottom only, 2 both layers identified.
        sub=[i for i,s in enumerate(selected) if s]
        k=len(sub)
        t=selected.count(2)
        _,base,lab=state(sub)
        _,upper,_=r['quotient'](charts,ep,[i for i,s in enumerate(selected) if s==2])
        # The union-find only models the partition on the BASE. Complement
        # upper labels afterwards. It is not authorization of an E-E fusion.
        q={(v,z):(frozenset(c),z) for z,layer in enumerate([base,upper]) for c in layer for v in c}
        o={(v,z):int(lab[v]=='E')^z for v,z in q}
        assert len(set(q.values()))==32-k-t
        assert len({(q[v],o[v]) for v in q})==len(set(q.values()))
        assert len({q[v] for v in q if o[v]})==16-t
        assert len({q[v] for v in q if not o[v]})==16-k
        assert all(q[v,0][0]==q[v,1][0] for v in lab)==(k==t)
        if k==t:assert set(q.values())==set(product(map(frozenset,base),(0,1)))
        cases+=1
    assert cases==81
    print('PASS 81 combinations of base and upper contacts. The flip descends exactly when all registered pairs have their upper copies identified.')

