"""ER164 exact offline controls. Synthetic witnesses exercise statements, never instantiate P1."""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from fractions import Fraction as F
from functools import lru_cache
from dataclasses import replace
import sys, json
base=Path(__file__).resolve().parent
sys.dont_write_bytecode=True

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def dist(a,b):return sum(abs(x-y) for x,y in zip(a,b))
def cube(a):return {plus(a,w) for w in product((0,1),repeat=3)}
def sides(V):return {frozenset((x,y)) for x,y in combinations(V,2) if dist(x,y)==1}
q=(0,0,0)
s=(0,-1,0)
t=(1,0,0)
u=(0,0,1)
b0=(0,1,0)
b1=(-1,0,0)
v=(0,0,-1)
def geometry():
    r=json.loads((base/'records/contact.json').read_text('utf-8'))
    A,B,X,Y,Z=map(cube,[s,plus(v,b1),plus(b1,s),q,b1])
    for i,j,k in product((0,1),repeat=3):
        a=(i,j-1,k)
        b=(-i,j,-k)
        assert a in A and b in B
        assert ((r['input_A']['matrix'][i][j]=='E')^bool(k))==bool(sum(a)%2)
        assert ((r['input_B']['matrix'][i][j]=='E')^bool(k))==bool(sum(b)%2)
    assert A&B=={q}
    m=plus(b0,u)
    h=plus(s,u)
    old=sides(A)|sides(B)
    def common(w,z,graph):
        def neighbors(a):
            return {j for e in graph if a in e for j in e if j!=a}
        return neighbors(w)&neighbors(z)
    assert common(b0,u,old)=={q} and common(u,s,old)=={q,h}
    assert m not in A|B
    assert {u,q,b0,m}==Y&Z and {u,q,s,h}==A&X
    assert (Y&Z)&(A&X)=={q,u}
    assert (dist(b0,u),dist(u,s))==(2,2)
    assert all(sum(p)%2 for p in [b0,u,s]) and not any(sum(p)%2 for p in [m,q,h])
    assert b0 not in A and u not in B
    for shift in product((1,2),repeat=3):
        charts=[cube(minus(o,shift)) for o in product(range(3),repeat=3)]
        assert len(charts)==27
        assert {frozenset(c) for c in charts if {b0,u}<=c}=={frozenset(Y),frozenset(Z)}
        assert {frozenset(c) for c in charts if {u,s}<=c}=={frozenset(A),frozenset(X)}
        assert not any({b0,s}<=c for c in charts)
        assert [c for c in charts if {s,t,u}<=c]==[A]
    a,c=minus(u,b0),minus(s,u)
    assert dot(a,c)==0 and dot(a,a)==dot(c,c)==2
    assert dot(a,u)==1 and dot(c,u)==-1
    for w in (minus(t,u),minus(b1,u)):
        assert dot(a,w)==-1 and dot(c,w)==1
    print('PASS R01 and complementary charts. One missing incoming null. Two diagonals, not sides. Eight placements of the two faces and the A triangle.')

def scalar(n=7):
    # Integer numerators on the archived grid. d and e count units.
    order=Counter()
    restored=Counter()
    observations=defaultdict(set)
    forced=0
    n0=0
    for a,b,c in product(range(n+1),repeat=3):
        for d,e in product(range(1,n+1),repeat=2):
            if d>a or c+e>n or not 0<=b+d-e<=n:continue
            def legal(z):return min(z)>=0 and max(z)<=n
            f=legal((a-d,b+d,c))
            r=legal((a,b-e,c+e))
            assert f==(d<=n-b) and r==(e<=b)
            order[f,r]+=1
            if d==e:restored[f,r]+=1
            if not f:continue
            assert min(b+d,n-c)-min(b,n-c)==min(d,max(0,n-b-c))
            assert ((e>min(b,n-c)) and e<=min(b+d,n-c))==(not r)
            # Enumerate all integer source assignments for the departure.
            possible={w for w in range(e+1) if w<=d and e-w<=b}
            assert possible==set(range(max(0,e-b),min(e,d)+1))
            assert (min(possible)>0)==(not r)
            assert (possible=={e})==(b==0)
            forced+=not r
            n0+=1
            x,y=a+b,b+c
            pairs=lambda z:(z[0]+z[1],z[1]+z[2])
            z1=(a-d,b+d,c)
            z2=(a-d,b+d-e,c+e)
            assert pairs(z1)==(x,y+d) and pairs(z2)==(x-e,y+d)
            assert (sum(z1)==sum(z2)==a+b+c)
            assert x+y-sum(z1)==b
            observations[x,y,d,e].add(b)
    kinds=[(True,True),(True,False),(False,True),(False,False)]
    assert [order[k] for k in kinds]==[1820,1344,1344,252]
    assert [restored[k] for k in kinds]==[488,296,296,40]
    assert forced==1344 and n0==3164
    print('PASS R16 on the R17 grid. Both orders, arrival first only, departure first only, neither:',*[order[k] for k in kinds])
    print('PASS Of',n0,'forward cases,',forced,'force positive incoming contribution in the conditional origin split.')
    summary=Counter()
    for x,y in product(range(2*n+1),repeat=2):
        for d,e in product(range(1,n+1),repeat=2):
            lo=max(0,x-n,y+e-n,e-d)
            hi=min(n-d,x-d,y)
            bs=observations.get((x,y,d,e),set())
            assert bs==set(range(lo,hi+1))
            if not bs:continue
            assert min(max(0,e-b) for b in bs)==max(0,e-hi)
            summary['forced' if hi<e else 'optional' if lo>=e else 'ambiguous']+=1
    assert {1,3}<=observations[6,5,2,2]
    assert all(summary.values()) and len(summary)==3
    print('PASS All',len(observations),'feasible paired exact midpoint traces. Forced, optional, ambiguous:',*(summary[i] for i in ('forced','optional','ambiguous')))
    ntr=0
    for b,c,t0 in product(range(n+1),repeat=3):
        assert F((b+c)+(b+t0)-(c+t0),2)==b
        ntr+=1
    assert {((b+1)//2,(b+1)//2,(1+1)//2) for b in (1,2)}=={(1,1,1)}
    print('PASS',ntr,'A triangle reconstructions. Truncation counterexample on two triples of interior labels.')

def protected():
    # Site membership, a moving distinct occupant, and a marked occupant are different tests.
    initial=('P','Q','R')
    cases=[]
    for fi,fo in product((False,True),repeat=2):
        a,b,c=initial
        if fi:a,b=b,a
        middle=(a,b,c)
        if fo:b,c=c,b
        end=(a,b,c)
        if middle[1]=='P' and end[2]=='P':cases.append((middle,end))
    assert cases==[(('Q','P','R'),('Q','R','P'))]
    # Endpoint and incoming state at u are independently typed.
    domains=range(4)
    sets=[{x for x in domains if m>>x&1} for m in range(16)]
    fail=0
    checks=0
    for g in product(range(2),repeat=4):
        for arrivals,departures in product(sets,repeat=2):
            match=arrivals&departures
            joined={a for a in arrivals if g[a] in {g[d] for d in departures}}
            bad=any(a not in departures and any(g[a]==g[d] for d in departures) for a in arrivals)
            assert (match!=joined)==bad
            fail+=bad
            checks+=1
    print('PASS Fixed-site occupant control. Projected join checked on',checks,'finite inputs with',fail,'overinclusive joins.')
    # Exact characterization of the image of idempotent closures when
    # the fixed set and the protected classes are held constant.
    num=0
    for p in product(range(2),repeat=4):
        outputs=defaultdict(lambda:defaultdict(set))
        for k in product(domains,repeat=4):
            if any(k[k[i]]!=k[i] or p[k[i]]!=p[i] for i in domains):continue
            fixed=frozenset(i for i in domains if k[i]==i)
            for i in domains:outputs[fixed][i].add(k[i])
            num+=1
        for f in sets:
            possible=set(p)=={p[i] for i in f}
            assert (frozenset(f) in outputs)==possible
            if not possible:continue
            for i in domains:
                expected={i} if i in f else {j for j in f if p[j]==p[i]}
                assert outputs[frozenset(f)][i]==expected
    print('PASS Closure images against',num,'idempotent maps paired with preserved binary labels on a four-state carrier.')



def turns():
    R=[]
    for p in permutations(range(3)):
        parity=(-1)**sum(a>b for a,b in combinations(p,2))
        for d in product((-1,1),repeat=3):
            if parity*d[0]*d[1]*d[2]==1:
                R.append(tuple(tuple(d[i]*int(j==p[i]) for j in range(3)) for i in range(3)))
    assert len(R)==len(set(R))==24
    def apply(g,x):return tuple(dot(row,x) for row in g)
    a,c=minus(u,b0),minus(s,u)
    options=[g for g in R if apply(g,a)==c]
    assert len(options)==2
    assert all(apply(g,u)!=u for g in options)
    # Any affine symmetry f of this form with f(u)=u and f(b0)=s reverses c.
    for g in R:
        f=lambda p:plus(u,apply(g,minus(p,u)))
        if f(b0)==s:assert apply(g,a)==tuple(-i for i in c)
    print('PASS 24 proper chart rotations. Two carry the incoming to the outgoing tangent. Neither fixes the signed height axis.')
    sys.path.insert(0,str(base/'qmo'))
    import native_configuration_correspondence as r
    assert Path(r.__file__).resolve().parent==base/'qmo'
    mats={str(i):r.Primitive('probe',1,m,0,True) for i,m in enumerate(R)}
    number=ok=0
    for j in range(24):
        n={k:str((j+i)%24) for i,k in enumerate(('b0','u','s'))}
        links=(('b0','u'),('u','s'))
        co=tuple((i,k,r.multiply(mats[n[k]].rho,r.transpose(mats[n[i]].rho))) for i,k in links)
        z=r.Decorated('synthetic','synthetic',F(1),tuple(n.items()),links,co,'u')
        assert r.validate_configuration(z,mats)==n
        old=r.transport(z,('b0','u','s'))
        assert not z.history
        z1=r.assemble(z,mats,(n['u'],str((j+3)%24)),'ER164-test-only')
        assert z1.marked==z.marked=='u' and len(z1.history)==1 and z1.history[0].site=='u'
        assert all(dict(z1.nodes)[site]==n[site] for site in ('b0','s'))
        assert old==r.transport(z1,('b0','u','s'))
        h,=z1.history[0].frame_word
        inc=r.transport(z,('b0','u'))
        dep=r.transport(z1,('u','s'))
        assert r.multiply(dep,r.multiply(h,inc))==old
        for K in R:
            for d in (t,s,u):
                w=apply(inc,d)
                left=minus(apply(dep,apply(K,w)),apply(old,d))
                right=minus(apply(K,w),apply(h,w))
                assert dot(left,left)==dot(right,right)
                number+=1
                ok+=int(left==(0,0,0))
    assert 0<ok<number
    print('PASS Original GR QMO frame validator, assembly and path transport. 24 synthetic configurations.',number,'intermediate direction checks,',ok,'equalities.')

# Exact symbolic test using sparse integer polynomials. Symbols are never set to fitted values.
class Poly(dict):
    def __add__(self,o):
        result=Poly(self)
        for k,v in o.items():
            result[k]=result.get(k,0)+v
            if not result[k]:del result[k]
        return result
    def __neg__(self):return Poly({k:-v for k,v in self.items()})
    def __sub__(self,o):return self+(-o)
    def __mul__(self,o):
        ans=Poly()
        for i,a in self.items():
            for j,b in o.items():ans=ans+Poly({''.join(sorted(i+j)):a*b})
        return ans
def symbolic():
    one=Poly({'':1})
    zero=Poly()
    k,r,L,R,M,h,e=[Poly({x:1}) for x in 'krLRMhe']
    # Optional B host affinity h. The mixed horizontal weights are zero in
    # the ER161 matched family. Variables U, S, T are ordered address labels.
    edges=[('U','S',r),('U','T',r),('U','0',one-r),('U','1',one-r),('S','T',one),('0','1',h)]
    def step(z):
        out=dict(z)
        for i,j,w in edges:
            val=k*w*(z[j]-z[i])
            out[i]=out[i]+val
            out[j]=out[j]-val
        return out
    z={'U':M,'0':M,'1':M,'S':M-L,'T':M+R}
    z1=step(z)
    assert k*(one-r)*(z['0']-z['U'])==zero
    assert k*r*(z['U']-z['S'])==k*r*L
    assert z1['U']==M+k*r*(R-L)
    assert z1['0']==z1['1']==M
    assert k*(one-r)*(z1['0']-z1['U'])==k*k*r*(one-r)*(L-R)
    # The exact two-step finite difference on the fixed graph.
    displaced={**z,'0':M+e}
    assert step(displaced)['S']==z1['S']
    assert step(step(displaced))['S']-step(z1)['S']==k*k*r*(one-r)*e
    balanced={**displaced,'1':M-e}
    assert step(step(balanced))['S']==step(z1)['S']
    arbitrary={node:Poly({node:1}) for node in z}
    res=step(arbitrary)
    assert res['0']-res['1']==(one-k*(one-r+h+h))*(arbitrary['0']-arbitrary['1'])
    print('PASS Symbolic N.7b initial flux, next flux, B symmetry and two-step response in the frozen no-flip ER161 trial.')

if __name__=='__main__':
    geometry()
    scalar()
    protected()
    turns()
    symbolic()

