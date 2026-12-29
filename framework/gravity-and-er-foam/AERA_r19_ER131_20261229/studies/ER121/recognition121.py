"""ER121. Recover partners with or without the two original ports.
All graphs here are comparison graphs on the two-layer lift.
"""
from pathlib import Path
from itertools import product,permutations,combinations
from collections import Counter
import json

def verify(r10):
    if not __debug__: raise RuntimeError("Enable assertions")
    mats=json.loads((Path(__file__).resolve().parent/'contact.json').read_text())
    names=dict(q11='A',q12='B',q22='C',q21='D')
    V=set(product('ABCD',range(2),range(2),range(2)))
    hosts={h:{x for x in V if x[0]==h} for h in names.values()}
    mat={names[s.name]:mats['input_'+dict(L='A',R='B')[s.chirality]]['matrix'] for s in r10['s2'].values()}
    F={(h,i,j,z) for h,i,j,z in V if (mat[h][i][j]=='E')!=bool(z)}
    P={h:sorted(x for x in X-F if not x[3]) for h,X in hosts.items()}
    def m(x):return x[:3]+(1-x[3],)
    def near(x,y):return x[0]==y[0] and sum(a!=b for a,b in zip(x,y))==1
    nb={x:{y for y in hosts[x[0]] if near(x,y)} for x in V}
    for h,(x,y) in P.items():
        assert nb[x]-nb[y]=={m(x)} and nb[y]-nb[x]=={m(y)}
    contacts={e:(P[names[a]][i],P[names[b]][j]) for e,a,i,b,j in r10['ep']}
    a,b=contacts['p1'];u,v=m(a),m(b)
    assert (u,v)==(('A',0,1,1),('B',0,0,1))
    masks=Counter()
    for flags in product((False,True),repeat=4):
        reg={e:contacts[e] for e,beta in zip(contacts,flags) if beta}
        pi={x:x for x in V}
        swap={}
        for x,y in reg.values():
            pi[y]=x
            swap[x]=y
            swap[y]=x
        match={m(x):m(y) for x,y in swap.items()}
        assert set(match)<=F and all(x!=y and match[y]==x for x,y in match.items())
        assert { (x,y) for x,y in product(F,repeat=2) if x!=y and pi[m(x)]==pi[m(y)] }==set(match.items())
        adj={z:set() for z in pi.values()}
        for x in V:adj[pi[x]].update(pi[y] for y in nb[x])
        seam={z for z,ys in adj.items() if len(ys)==6}
        assert seam=={x for x,y in reg.values()}
        # Only adjacency of the quotient is used in the extraction rule below.
        D={q:{x for x in adj[q] if adj[x]&seam=={q}} for q in seam}
        # Two exact set-cover constructions on the same vertex set.
        columns={x:{pi[x],pi[m(x)]} for x in F}
        stars={x:{pi[x]}|adj[pi[x]] for x in F}
        assert all(set().union(*cover.values())==set(pi.values()) for cover in (columns,stars))
        edges=lambda cover:{(x,y) for x,y in product(F,repeat=2) if x!=y and cover[x]&cover[y]}
        assert edges(columns)==set(match.items())
        assert all(sum(z in C for C in columns.values())<=2 for z in pi.values())
        assert len(edges(stars))==2*(24+9*len(reg))
        assert edges(columns)<=edges(stars)
        for x,y in reg.values():
            assert columns[m(x)]&columns[m(y)]=={pi[x]}
            assert {p for p in F if pi[x] in stars[p]}==adj[pi[x]]
            assert len(adj[pi[x]])==6
        # Product of the tagged contact graph with the height factor
        # before gluing. Each lower contact becomes a loop. An additional
        # upper edge survives. Product after gluing merges the two mates.
        tagged={(x,y) for x,y in swap.items()}
        raised={(m(x),m(y)) for x,y in tagged}
        assert {(pi[x],pi[y]) for x,y in tagged}=={(z,z) for z in seam}
        assert raised==set(match.items())
        assert all(y not in adj[x] and pi[m(x)]==pi[m(y)] for x,y in raised)
        assert 2*len({pi[t] for t in V if t[-1]==0})==len(adj)-len(reg)
        if len(reg)==4:
            for x,y in reg.values():
                assert D[pi[x]]=={m(x),m(y)}
        if 'p1' not in reg:continue
        q=pi[a]
        # In the unlabelled graph, count possible images under independent
        # axis permutations about a,b fixing all used ports on each host.
        orbits=[]
        for x in (a,b):
            h=x[0]
            orbit=set()
            for p in permutations(range(3)):
                def rot(y):
                    return (h,)+tuple(x[i+1]^y[j+1]^x[j+1] for i,j in enumerate(p))
                if any(rot(t)!=t for t in set(swap)&hosts[h]):continue
                assert {rot(t) for t in hosts[h]&F}==hosts[h]&F
                assert all({rot(w) for w in nb[t]}==nb[rot(t)] for t in hosts[h])
                orbit.add(rot(m(x)))
            assert orbit==D[q]&hosts[h]
            orbits.append(orbit)
        options=set(product(*orbits))
        assert (u,v) in options
        assert len(options)==(1 if 'p3' in reg else 3)*(1 if 'p4' in reg else 3)
        masks[len(options)]+=1
    assert masks=={9:2,3:4,1:2}
    print('PASS tagged partner involution, 16 registers. The other lower port fixes the unique column neighbor in each cube.')
    print('PASS column intersections and filled-star intersections. Tagged product before joining retains each matched edge. Product after joining merges its endpoints.')
    print('PASS graph-only recognition. For P1 present, 2 registers isolate both partners, 4 leave 3 possible pairs, 2 leave 9. P3 and P4 are necessary and sufficient for a unique unordered pair in this comparison.')

def diagnostics():
    # Cross multiplying the static diagnostic uses numerators in the
    # polynomial ring in the six spoke weights, d and the common sum S.
    def mon(*x):return tuple(sorted(x))
    def times(poly1,poly2):
        return Counter(mon(*a,*b) for a in poly1 for b in poly2)
    for i,j in product('abc','xyz'):
        for x,y in product(set('abc')-{i},set('xyz')-{j}):
            uv=[mon(i,j),mon('d','S')]
            lhs=times(uv,[mon(x,y)])
            rhs=times([mon(i,y)],[mon(x,j)])+Counter([mon('d','S',x,y)])
            assert lhs==rhs
    print('PASS stationary residual identity on all 9 marked choices and all 4 off-row, off-column controls per choice. No measured inputs or fitted weights.')
