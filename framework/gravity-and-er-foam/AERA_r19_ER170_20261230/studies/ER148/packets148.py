"""ER148 width-four conditional packet graph. Net support counts, not an execution rule."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from itertools import permutations, product
import runpy, sys, json
from collections import Counter
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    r7,r10=[runpy.run_path(str(base/'records'/f'R{j}_verifier.py.txt')) for j in ['07','10']]
    data=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    build=runpy.run_path(str(base/'contact127.py'))['build']
    charts=list(build(data,r7,r10))
for T in charts:
    q,u,v=T.q,T.u,T.v
    pairs={(h,k):tuple(T.pi[h,i,j,k] for i,j in product((0,1),repeat=2) if T.pi[h,i,j,k] in T.F)
           for h in T.hosts for k in (0,1)}
    assert all(len(P)==2 for P in pairs.values())
    N={A:set() for A in pairs}
    options={}
    for i,j in permutations(pairs,2):
        a,b=pairs[i]
        reads=[]
        for c,d in permutations(pairs[j]):
            for x,y in product(T.G[a]&T.G[c],T.G[b]&T.G[d]):
                supp=frozenset(((a,x),(x,c),(b,y),(y,d)))
                assert len(supp)==4
                reads.append((supp,{a:c,b:d}))
        if not reads:continue
        N[i].add(j)
        options[i,j]=reads
        nn=Counter(s for s,m in reads)
        if i[0]==j[0]:
            assert i[1]!=j[1] and len(nn)==8 and set(nn.values())=={1}
        else:
            assert i[1]==j[1]==0 and len(nn)==1 and set(nn.values())=={2}
    for h in T.hosts:
        assert N[h,1]=={(h,0)}
        near={('ABCD'[(k+'ABCD'.index(h))%4],0) for k in (-1,1)}
        assert N[h,0]=={(h,1)}|(near&set(pairs))
    U,A,B,V=('A',1),('A',0),('B',0),('B',1)
    assert list((a,b) for a in N[U] for b in N[a] if V in N[b])==[(A,B)]
    assert V not in N[U] and not N[U]&N[V]
    words=Counter()
    for (f,X),(g,Y),(h,Z) in product(options[U,A],options[A,B],options[B,V]):
        words[f,g,h,Z[Y[X[u]]]==v]+=1
    assert len(words)==128 and set(words.values())=={1}
    assert {(*k[:-1],not k[-1]) for k in words}==set(words)
    print('PASS',T.hosts,'width-four conditional classes',len(N),'oriented packet links',len(options),'unique shortest class path, 64 support sequences each with both marked matchings.')
    # Optional R07 mirror + reversal tests. No physical symmetry is assumed.
    def mirrored(s):
        def lift(p):
            h,r,c,z=p
            if h in "AB":
                return T.pi[(*r7['M_raw']((h,r,c)),z)]
            return T.pi[("C" if h=="D" else "D",r,1-c,z)]
        images={lift(p) for p in s}
        assert len(images)==1
        return images.pop()
    assert all(mirrored(mirrored(j))==j for j in T.Q)
    assert all({mirrored(j) for j in T.G[k]}==T.G[mirrored(k)] for k in T.Q)
    assert mirrored(u)==v
    for g,Y in options[A,B]:
        assert all(Y[mirrored(b)]==mirrored(a) for a,b in Y.items())
    counts=Counter()
    for (f,X),(g,Y),(h,Z) in product(options[U,A],options[A,B],options[B,V]):
        directed=all(Y[a]==mirrored(a) for a in Y)
        reflected=h==frozenset((mirrored(b),mirrored(a)) for a,b in f)
        goes=Z[Y[X[u]]]==v
        counts[directed,reflected,goes]+=1
    assert all(counts[d,False,g]==(24 if d==g else 32) for d,g in product((True,False),repeat=2))
    assert all(counts[d,True,d]==8 and counts[d,True,not d]==0 for d in (True,False))
    print('PASS both seam bijections respect mirror-reversal. 8 reflected outside support pairs, 4 per local bijection. Direct middle mirror gives 32/64 marked outcomes overall, 8/8 on reflected support pairs.')
