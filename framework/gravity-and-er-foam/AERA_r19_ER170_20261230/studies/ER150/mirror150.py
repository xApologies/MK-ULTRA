"""ER150. Structural comparisons using the actual R07, R10 and T458 chart.
Run python -I -B mirror150.py [directory with contact127.py and records].
Chart automorphisms, directed seam tests and ordered role maps are separate
conditional tests. The scripts assign no actual R34 relation to a chart edge.
"""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import permutations, product
from pathlib import Path
import json, runpy, sys

root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    R7,R10=(runpy.run_path(str(root/'records'/('R%s_verifier.py.txt'%j))) for j in ['07','10'])
    contact=json.loads((root/'records/contact.json').read_text(encoding='utf8'))
    charts=list(runpy.run_path(str(root/'contact127.py'))['build'](contact,R7,R10))

def extensions(T):
    # Every occupancy-preserving graph automorphism on the quotient points
    # agreeing with the two supplied lower-face maps, with no assumed
    # decomposition into cubes and no assumption of involutivity.
    f={T.pi[h,r,c,0]:T.pi[R7['M_raw']((h,r,c))+(0,)]
       for h in 'AB' for r,c in product(range(2),repeat=2)}
    assert len(f)==len(set(f.values()))==7 and f[T.q]==T.q
    assert all((j in T.G[i])==(f[j] in T.G[f[i]]) for i,j in product(f,repeat=2))
    def feasible(v,t):
        return (v in T.F)==(t in T.F) and len(T.G[v])==len(T.G[t]) and all(
            (u in T.G[v])==(s in T.G[t]) for u,s in f.items())
    def rec():
        if len(f)==len(T.Q):
            yield f.copy()
            return
        left=T.Q-set(f)
        right=T.Q-set(f.values())
        candidates={v:[t for t in right if feasible(v,t)] for v in left}
        v=min(left,key=lambda j:len(candidates[j]))
        for t in candidates[v]:
            f[v]=t
            yield from rec()
            del f[v]
    yield from rec()

def verify_chart(T):
    H=T.hosts
    host=dict(zip('ABCD','BADC'))
    def mirror(p):
        h,r,c,z=p
        return host[h],r,1-c,z
    def a4(p):
        # Chart-only alternative on either less-constrained C or D cube.
        h,r,c,z=p
        return (host[h],1-c,r,z) if h=='C' else (host[h],c,1-r,z)
    def induced(f):
        ret={}
        for v in T.Q:
            imgs={T.pi[f(p)] for p in v}
            assert len(imgs)==1
            ret[v]=imgs.pop()
        return ret
    F=induced(mirror)
    assert all(mirror(mirror(i))==i and mirror(i)!=i for i in T.pi)
    candidates=list(extensions(T))
    # On C,D either fix the ordered row or exchange the two filled rows.
    predicted=[induced(lambda p: a4(p) if p[0] in swap else mirror(p))
               for swap in ([''] if H=='AB' else ['','C','D','CD'])]
    assert len(candidates)==len(predicted)==(1 if H=='AB' else 4)
    assert all(g in candidates for g in predicted)
    assert len(set(tuple(g[v] for v in T.Q) for g in predicted))==len(candidates)
    rows=lambda v:{r for h,r,c,z in v}
    layers=lambda v:{z for h,r,c,z in v}
    assert [g for g in candidates if all(rows(g[v])==rows(v) for v in T.Q)]==[F]
    assert all(layers(g[v])==layers(v) for v in T.Q for g in candidates)
    inv=[g for g in candidates if all(g[g[v]]==v for v in T.Q)]
    assert len(inv)==(1 if H=='AB' else 2)
    fixed={T.q} if H=='AB' else {T.q,T.pi['D',0,0,0]}
    assert fixed<=T.S and not fixed&T.F
    assert all({v for v in T.Q if v==g[v]}==fixed and g[T.u]==T.v for g in candidates)
    # In R34's occupied-vertex reading, q is outside the carrier.
    assert all(T.G[v].isdisjoint(T.F) for v in T.F)
    assert all(T.q not in {v,w} for v,w in product(T.F,repeat=2))
    print('PASS',H,'quotient automorphisms extending R07:',len(candidates),
          'involutions:',len(inv),'outer-role preserving: 1. Fixed quotient points:',
          len(fixed),'fixed filled or tagged points: 0.')
    # Check a role-preserving argumentwise extension on ordered byte positions.
    def mix(i,j):
        h,r,c,z=i
        return h,r,j[2],1
    def lowers(h):
        return sorted(p for p in T.pi if p[0]==h and p[3]==0 and T.pi[p] in T.F)
    for h in H:
        l=lowers(h)
        assert [mirror(p) for p in l]==lowers(host[h])
        for i,j in permutations(l):
            assert mirror(mix(i,j))==mix(mirror(i),mirror(j))
            assert T.pi[mix(i,j)] in T.F
    for x,y in product(range(2),repeat=2):
        # x=0 places forward directed profile at row 0, x=1 at row 1.
        def slots(h,k):
            s=lowers(h)
            return {mix(s[r],s[1-r]):(s[r^k],s[1-(r^k)]) for r in (0,1)}
        s,t=slots('A',x),slots('B',y)
        assert all(tuple(map(mirror,v))==t[mirror(k)] for k,v in s.items())==(x==y)
    print('PASS',H,'ordered byte. Mirror commutes with address mixing. Tagged profiles commute exactly for agreeing slot conventions.')
    if H!='ABCD':return
    names={'q11':'A','q12':'B','q22':'C','q21':'D'}
    seams={i:(names[h],names[g]) for i,h,r,g,c in R10['ep']}
    assert seams=={'p1':('A','B'),'p2':('D','C'),'p3':('A','D'),'p4':('B','C')}
    def act(e):return tuple(map(host.__getitem__,e))
    E=set(seams.values())
    seam_image={i:next(j for j,e in seams.items() if set(act(v))==set(e)) for i,v in seams.items()}
    assert seam_image=={'p1':'p1','p2':'p2','p3':'p4','p4':'p3'}
    ports={frozenset(k[0] for k in v):v for v in T.S}
    for i,e in seams.items():
        assert F[ports[frozenset(e)]]==ports[frozenset(act(e))]
    # Fusion registrations are not automatically oriented dependency arrows.
    assert {act(e) for e in E}-E=={('B','A'),('C','D')}
    choices=Counter()
    for states in product((1,2,3),repeat=4):
        arrows={v for e,s in zip(seams.values(),states) for i,v in enumerate((e,e[::-1])) if s&(1<<i)}
        if set(map(act,arrows))==arrows: choices[len(arrows),E<=arrows]+=1
    assert choices=={(6,False):1,(6,True):1,(8,True):1}
    print('PASS ABCD. Directed seam comparison. 3 of 81 nonempty-per-seam supports invariant. Minimal invariant superset of printed orientations adds BA and CD.')
    # Exact chronological order is preserved after relabeling but the labels change.
    prefix=Counter()
    for n in range(5):
        for word in permutations(seams,n):
            relabeled=tuple(map(seam_image.__getitem__,word))
            assert tuple(map(seam_image.__getitem__,relabeled))==word
            prefix[n]+=int(relabeled==word)
            ordered=tuple(seams[k] for k in word)
            assert (tuple(map(act,ordered))==ordered)==(n==0)
    assert prefix=={0:1,1:2,2:2,3:0,4:0}
    print('PASS ABCD. Fixed seam-name words by length 0 to 4:',*[prefix[i] for i in range(5)],'. No nonempty directed-source word is literally fixed.')

for chart in charts:verify_chart(chart)
