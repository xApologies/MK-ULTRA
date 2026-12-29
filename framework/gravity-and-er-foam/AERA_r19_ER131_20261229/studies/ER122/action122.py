"""ER122. Combinatorics of contact roles and independence of the lift choice.
The optional dependency and tracked mark are test objects, not physical inputs.
"""
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import json

def verify(r10):
    if not __debug__: raise RuntimeError('Enable assertions.')
    obj=json.loads(Path(__file__).with_name('contact.json').read_text(encoding='utf8'))
    names={'q11':'A','q12':'B','q22':'C','q21':'D'}
    mat={names[s.name]:obj['input_'+('A' if s.chirality=='L' else 'B')]['matrix'] for s in r10['s2'].values()}
    bit=(0,1)
    pts=set(product('ABCD',bit,bit,bit))
    fills={p for p in pts if (mat[p[0]][p[1]][p[2]]=='E')^bool(p[3])}
    def layer(h,z):
        ij={(i,j) for H,i,j,k in fills if H==h and z==k}
        assert ij in ({(0,0),(1,1)},{(0,1),(1,0)})
        return 1 if (0,0) in ij else -1
    assert [layer(h,1) for h in 'ABCD']==[-1,1,-1,1]
    def near(x,y):return x[0]==y[0] and sum(i!=j for i,j in zip(x,y))==1
    def port(h,k):
        return sorted(p for p in pts-fills if p[0]==names[h] and p[-1]==0)[k]
    pi={p:p for p in pts}
    roles=set()
    pairs=[]
    for e,H,k,K,l in r10['ep']:
        a,b=port(H,k),port(K,l)
        pi[b]=a
        assert layer(a[0],1)==-layer(b[0],1)
        assert all(layer(t[0],0)==-layer(t[0],1) for t in (a,b))
        for x in fills:
            if not near(a,x):continue
            _,i,j,z=x
            y=(b[0],i,1-j,z)
            assert near(b,y) and y in fills
            roles.add((e,x,y))
            roles.add((e,y,x))
            if z:pairs.append((x,y))
    match={(e,x):y for e,x,y in roles}
    assert len(match)==len(roles)==24 and all(match[e,y]==x for e,x,y in roles)
    nbr={x:{y for e,X,y in roles if x==X} for x in fills}
    assert all(len(nbr[x])==2-x[3] for x in fills)
    components=[]
    rest=set(fills)
    while rest:
        comp={rest.pop()}
        while True:
            add=set.union(*(nbr[x] for x in comp))-comp
            if not add:break
            comp.update(add)
            rest-=add
        assert len({x[3] for x in comp})==1 and len({x[1] for x in comp})==1
        components.append(comp)
    assert sorted(map(len,components))==[2,2,2,2,4,4]
    assert len(pairs)==4
    print('PASS opposite top-layer signs under the layer convention. 24 oriented incident roles in 12 matched pairs. Forgetting the contact gives two lower cycles and four upper pairs.')
    E={frozenset((pi[x],pi[y])) for x,y in combinations(pts,2) if near(x,y)}
    assert len(E)==48
    for bits in product(bit,repeat=4):
        m={x:x for x in pi.values()}
        for t,(x,y) in zip(bits,pairs):
            if t:m[x],m[y]=y,x
        E1={frozenset(map(m.get,e)) for e in E}
        assert len(E1-E)==len(E-E1)==4*sum(bits)
    print('PASS all 16 subsets of isolated upper swaps. Each swapped pair loses four cube incidences and gains four.')
    # Hypothetical f:U -> V, identities only besides f. Chart indices
    # are local encodings. A3 is tested for the two reciprocal transitions.
    xy=set(product(bit,repeat=2))
    def change(R):return {(1-x,1-y) for x,y in R}
    def compose(g,f):return {(x,z) for x,y in f for t,z in g if t==y}
    d={(0,0),(1,1)}
    ex=xy-d
    relations=[set(c) for k in range(5) for c in combinations(sorted(xy),k)]
    assert all(compose(R,d)==compose(d,R)==R and change(change(R))==R for R in relations)
    def single(R):return all(sum(t==x for t,y in R)==1 for x in bit)
    assert sum((0,1) in r for r,s in product(relations,repeat=2))==128
    compatible=[(r,s) for r,s in product(relations,repeat=2) if change(r)<=s and change(s)<=r]
    assert all(s==change(r) for r,s in compatible)
    assert len(compatible)==16 and sum((0,1) in r for r,s in compatible)==8
    sel=[(r,s) for r,s in compatible if single(r) and single(s)]
    rev=[(r,s) for r,s in sel if len({y for x,y in r})==2]
    assert len(sel)==4 and len(rev)==2 and (d,d) in rev and (ex,ex) in rev
    assert [sum((0,1) in r for r,s in options) for options in (sel,rev)]==[2,1]
    assert all(change(r)==r and compose(r,r)==d for r,s in rev)
    assert len([r for r in relations if single(r)])**2==16
    print('PASS 256 chart-table pairs tested. 16 reciprocal A3 pairs, 8 allowing u to v. Four deterministic totals, two reversible. Stay and exchange both pass even with identical chart tables. Of 16 total selector pairs on the full relation, four commute.')
    cases=0
    for steps in range(5):
        for loc in product(bit,repeat=steps+1):
            for chart in product(bit,repeat=steps+1):
                shown=[a^b for a,b in zip(loc,chart)]
                t=0
                for j in range(steps):
                    change_bit=shown[j]^shown[j+1]^chart[j]^chart[j+1]
                    assert change_bit==loc[j]^loc[j+1]
                    t^=change_bit
                assert t==loc[0]^loc[-1]
                cases+=1
    assert cases==1364
    print('PASS endpoint parity in 1364 hypothetical marked chart sequences of zero to four steps. Two swaps have the same net parity as zero swaps.')

