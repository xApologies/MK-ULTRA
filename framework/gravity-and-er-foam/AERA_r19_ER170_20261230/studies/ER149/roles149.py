"""ER149 conditional ordered-address and portal comparisons, with no chosen route.

Run python -I -B roles149.py [ER148-or-ER149-data-directory]. Expects the
inherited contact127.py and the three registration files in records/.
"""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import permutations, product
import json
from pathlib import Path
import runpy
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    R7, R10 = (runpy.run_path(str(root/'records'/f'R{k}_verifier.py.txt'))
               for k in ('07', '10'))
    data = json.loads((root/'records/contact.json').read_text(encoding='utf8'))
    charts = list(runpy.run_path(str(root/'contact127.py'))['build'](data,R7,R10))

def explore(T):
    def point(h,r,c,z): return T.pi[h,r,c,z]
    def one(p):
        assert len(p)==1
        return next(iter(p))
    def coords(p,h):
        addresses=[(r,c,z) for s,r,c,z in p if s==h]
        assert len(addresses)==1
        return addresses[0]
    def r(p):
        rows={i for h,i,j,z in p}
        assert len(rows)==1
        return rows.pop()
    def c(p):
        # Compare inner roles in the same mirror convention. R07 reverses columns.
        cols={j ^ int(h in 'BD') for h,i,j,z in p}
        assert len(cols)==1
        return cols.pop()
    def slots(h,z):
        return tuple(sorted((p for p in T.F if one(p)[0]==h and one(p)[3]==z),key=r))
    U,L,K,V=slots('A',1),slots('A',0),slots('B',0),slots('B',1)
    assert U[0]==T.u and V[0]==T.v
    assert all([r(x) for x in group]==[0,1] for group in (U,L,K,V))
    assert (r(T.q),c(T.q))==(0,1)
    assert {(r(x),c(x)) for x in T.S}==({(0,1)} if T.hosts=='AB' else {(0,1),(1,0)})

    def mirror(p):
        def m(s,i,j,z):
            if s in 'AB':return point(*R7['M_raw']((s,i,j)),z)
            return point('D' if s=='C' else 'C',i,1-j,z)
        imgs={m(*y) for y in p}
        assert len(imgs)==1
        return imgs.pop()
    assert all(mirror(mirror(p))==p for p in T.Q)
    assert mirror(T.q)==T.q and tuple(map(mirror,U))==V
    # Enumerate all lower square isomorphisms preserving occupancy and P1 placement.
    # They are *comparisons*, not competing physical registrations.
    A0=[point('A',i,j,0) for i,j in product(range(2),repeat=2)]
    B0=[point('B',i,j,0) for i,j in product(range(2),repeat=2)]
    automaps=[]
    for P in permutations(B0):
        f=dict(zip(A0,P))
        if f[T.q]!=T.q: continue
        if any((p in T.F)!=(f[p] in T.F) for p in A0): continue
        if any((p in T.G[s])!=(f[p] in T.G[f[s]]) for p in A0 for s in A0): continue
        automaps.append(f)
    assert len(automaps)==2
    def turn(p):
        i,j,z=coords(p,'A')
        return point('B',1-j,i,z)
    assert {tuple(f[p] for p in A0) for f in automaps}=={tuple(map(op,A0)) for op in (mirror,turn)}
    for f in automaps:
        direct=f[L[0]]==K[0]
        assert all(f[x]==mirror(x) for x in L)==direct
        assert all(f[x]==turn(x) for x in L)==(not direct)
        assert all(r(x)==r(f[x]) for x in L)==direct
        assert all(c(x)==c(f[x]) for x in L)==direct
        assert all(coords(x,'A')[1]==coords(f[x],'B')[1] for x in L)==(not direct)
        for x in L:
            # Which boundary bit does the lower arm change?
            def edge_type(y,h):
                a,b,_=coords(y,h)
                i,j,_=coords(T.q,h)
                assert (a!=i)+(b!=j)==1
                return 'row' if a!=i else 'column'
            assert (edge_type(x,'A')==edge_type(f[x],'B'))==direct
    print('PASS',T.hosts,'P1 lower comparisons. 2 maps preserving graph, labels and port. Only R07 preserves outer roles and incident bit type.')

    def arms(source,target):
        # Independent ordered-path enumeration. Keep actual midpoint, not only its slot.
        for dest in permutations(target):
            choices=[T.G[a]&T.G[b] for a,b in zip(source,dest)]
            for mids in product(*choices):
                paths=tuple(zip(source,mids,dest))
                support=frozenset(e for p in paths for e in zip(p,p[1:]))
                assert len(support)==4
                yield paths,dict(zip(source,dest)),support
    left,middle,right=list(arms(U,L)),list(arms(L,K)),list(arms(K,V))
    assert [len(s) for s in (left,middle,right)]==[8,2,8]
    assert [len({p[2] for p in s}) for s in (left,middle,right)]==[8,1,8]
    def const(path,role):return len(set(map(role,path)))==1
    for s in (left,right):
        assert Counter(r(p[0][0][0])==r(p[0][0][2]) for p in s)=={True:4,False:4}
        for paths,_,_ in s:
            for a in paths:
                assert const(a,r)==(r(a[0])==r(a[2]))
                assert const(a,c)==(c(a[0])==c(a[2]))
                assert const(a,r)!=const(a,c)
    assert all(path[1]==T.q for P,_,_ in middle for path in P)
    counts=Counter()
    terms=Counter()
    for (P,X,f),(Q,Y,g),(R,Z,h) in product(left,middle,right):
        x,y,z=(int(r(m[src[0]])!=0) for m,src in [(X,U),(Y,L),(Z,K)])
        marked=Z[Y[X[T.u]]]==T.v
        assert marked==(x^y^z==0)
        direct=all(Y[p]==mirror(p) for p in L)
        assert direct==(y==0)
        # Map equality under reversed reflection versus equality of every edge.
        maps=all(Z[mirror(X[p])]==mirror(p) for p in U)
        assert maps==(x==z)
        supports=(frozenset((mirror(b),mirror(a)) for a,b in f)==h)
        assert not supports or maps
        # Strict preservation at every chart point, including the null itself.
        for role,name in ((r,'row'),(c,'inner')):
            strict=all(const(a,role) for a in P+Q+R)
            assert not strict
            at=next(a for a in P if a[0]==T.u)
            bt=next(a for a in Q if a[0]==at[-1])
            ct=next(a for a in R if a[0]==bt[-1])
            held=const(at+bt+ct,role)
            assert held==((x,y,z)==((0,0,0) if role==r else (1,0,1)))
            terms[name]+=int(held)
        if direct:
            terms['same maps']+=int(maps)
            terms['same supports']+=int(supports)
            terms['endpoints row']+=int(x==z==0)
            terms['endpoints inner']+=int(x==z==1)
        counts[x,y,z]+=1
    assert counts==Counter({tr:16 for tr in product((0,1),repeat=3)})
    assert terms=={'row':16,'inner':16,'same maps':32,'same supports':8,'endpoints row':16,'endpoints inner':16}
    print('PASS',T.hosts,'128 assignments. 16 per triple of role reversals. Marked endpoint exactly on even parity.')
    print('PASS',T.hosts,'R07 middle. 32/64 matching outer maps (16 outer, 16 inner), 8/64 matching whole supports.')
    print('PASS',T.hosts,'Strict armwise role for both parents impossible. On the marked path alone, 16 strict row, 16 strict mirror-adjusted inner.')

    # A conditional history that records directed edges incident at selected
    # lower nulls. No assumption that an R34 restriction realizes this readout.
    def prior_view(N):
        fibers={}
        for P,X,f in left:
            obs=frozenset((a,b) for a,b in f if a in N or b in N)
            fibers.setdefault(obs,[]).append(int(r(X[T.u])!=0))
        return Counter((len(v),len(set(v))) for v in fibers.values())
    assert prior_view({T.q})=={(2,1):2,(4,2):1}
    assert prior_view({T.q,point('A',1,0,0)})=={(1,1):6,(2,2):1}
    print('PASS',T.hosts,'Outer move history. q incident edges determine its matching on 4/8 supports. Both A lower ports determine it on 6/8.')

    if T.hosts=='ABCD':
        # Only test maps between lower filled pairs. No physical closed transport is supplied.
        hosts='ABCDA'
        tables=[]
        for a,b in zip(hosts,hosts[1:]):
            opts=list(arms(slots(a,0),slots(b,0)))
            assert len(opts)==2
            assert {len({p[1] for p in P}) for P,Y,g in opts}=={1}
            tables.append([Y for P,Y,g in opts])
        hol=Counter()
        for maps in product(*tables):
            p=L[0]
            for Y in maps:p=Y[p]
            hol[maps[0][L[0]]==K[0],p==L[0]]+=1
        assert hol=={(a,b):4 for a,b in product((True,False),repeat=2)}
        print('PASS ABCD. 16 seam assignments. 8 trivial returns including 4 for either P1 matching.')
for chart in charts: explore(chart)


def forced_y_test():
    # A row encodes the allowed future exit parities *after* one middle choice.
    # The empty row counts as no possible completion for that choice.
    for x in (0,1):
        distribution=Counter()
        for edges in product((0,1),repeat=4):
            exits=[{z for z in (0,1) if edges[2*y+z]} for y in (0,1)]
            safe={y for y in (0,1) if exits[y] and exits[y]<={x^y}}
            witnesses=[(y,z) for y in (0,1) for z in exits[y]]
            assert safe=={y for y in (0,1) if (y,x^y) in witnesses and (y,x^y^1) not in witnesses}
            distribution[len(safe)]+=1
        assert distribution=={0:9,1:6,2:1}
    print('PASS Both prior parities. 16 conditional exit masks each. 9 with no guaranteed middle choice, 6 with one, 1 with two.')
forced_y_test()
