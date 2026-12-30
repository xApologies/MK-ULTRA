"""ER167. Exact, offline regression checks on explicitly delimited claims.
No synthetic data in this file assert that an event or a coefficient is realized.
"""
from pathlib import Path
from itertools import product, permutations, combinations
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
import runpy,io,contextlib,sys,json
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'qmo'))
import native_configuration_correspondence as replay
assert Path(replay.__file__).parent==base/'qmo'
def run_verified(k):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        result=runpy.run_path(str(base/'records'/('R'+k+'_verifier.py.txt')))
    assert out.getvalue().strip()
    return result

def seeds():
    old=(base/'qmo'/'PHASE_I_III_MASTER_FULL_TEXT.txt').read_text(encoding='utf-8').splitlines()
    assert 'C_0 = {chi_plus, chi_minus}' in old
    assert 's_i = (chi_i, rho_i, sigma_i, A_i)' in old
    def diagonal(pat):
        k=old.index(pat+':')
        d={line[2:4]:int(line[-1]) for line in old[k+1:k+5]}
        return tuple(tuple(d[a+b] for b in 'LR') for a in 'TB')
    L,R=map(diagonal,('chi_plus','chi_minus'))
    cr=json.loads((base/'records/contact.json').read_text())
    m=run_verified('07');h=run_verified('10')
    assert (L,R)==(m['L'],m['R'])
    for k,d in zip('AB',[L,R]):
        assert cr['input_'+k]['matrix']==[['E' if x else 'N' for x in row] for row in d]
    assert {a for a in (L,R) if a[0][1]}=={R}
    assert all(a[1][0]==a[0][1] for a in (L,R))
    assert h['ep'][0]==('p1','q11',0,'q12',0)
    assert len(h['cp'])==12
    charts={'A':L,'B':R,'C':L,'D':R}
    assert [h['s2'][i].chirality for i in [(0,0),(0,1),(1,1),(1,0)]]==list('LRLR')
    V=list(product('ABCD',range(2),range(2),range(2)))
    def value(x):
        H,r,c,z=x
        return charts[H][r][c]^z
    def swap(x):
        H,r,c,z=x
        return (H,c,r,z) if charts[H]==R else (H,1-c,1-r,z)
    def side(x,y):
        return x[0]==y[0] and sum(a!=b for a,b in zip(x,y))==1
    for x in V:
        assert swap(swap(x))==x and value(x)==value(swap(x))
        if not x[3] and not value(x):assert swap(x)==x
        if x[0] in 'AB':
            def mirror(t):return m['M_raw'](t[:3])+(t[3],)
            assert swap(mirror(x))==mirror(swap(x))
    assert all(side(a,b)==side(swap(a),swap(b)) for a,b in combinations(V,2))
    s,t,u,b0,b1,v=('A',0,0,0),('A',1,1,0),('A',0,1,1),('B',0,1,0),('B',1,0,0),('B',0,0,1)
    assert all(map(value,(s,t,u,b0,b1,v)))
    assert tuple(map(swap,(s,t,u,b0,b1,v)))==(t,s,u,b1,b0,v)
    def port(x):
        if x[0] not in 'AB':return x
        return (m['qrep'](x[:3]),0) if x[3]==0 else x
    def nbr(y):return {port(x) for x in V if side(x,y)}
    assert nbr(b0)&nbr(u)==nbr(b1)&nbr(u)=={(m['q'],0)}
    assert [replay.determinant((v[1:],b[1:],(1,1,0))) for b in [b0,b1]]==[-1,1]
    print('PASS Phase III occupancy decoded from source. R01, R07 and R10, both layers of all four hosts. Both B arms share only q with u. Ordered determinants -1 and +1.')
    # Evaluate every truth table restricted to the attained argument keys.
    def tie(pi):
        triples=[(pi(b),pi(u),(pi(b),pi(u))) for b in (b0,b1)]
        keys=tuple(dict.fromkeys(triples))
        return {tuple(dict(zip(keys,bits))[t] for t in triples) for bits in product((0,1),repeat=len(keys))}
    assert tie(lambda x:(x[0],x[3]))=={(0,0),(1,1)}
    assert tie(lambda x:x)==set(product((0,1),repeat=2))
    print('PASS Gate substitution. One seed-pair key permits only equal outputs. Separate input keys alone do not decide either bit.')

@lru_cache(None)
def mul(g,h):return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*h)) for a in g)
def inv(g):return tuple(zip(*g))
def tr(g):return sum(g[i][i] for i in range(3))
def matrices():
    for perm,d in product(permutations(range(3)),product((-1,1),repeat=3)):
        yield tuple(tuple(d[i]*int(perm[i]==j) for j in range(3)) for i in range(3))
def algebra():
    G=[]
    for g in matrices():
        try:replay.orientation(g)
        except ValueError:
            assert replay.determinant(g)==-1
        else:G.append(g)
    assert len(set(G))==len(G)==24
    assert all(mul(g,h) in G for g,h in product(G,repeat=2))
    I=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
    norm=lambda a,b,p:mul(mul(inv(b),p),a)
    def act(x,f):
        a,b,p=x;g,h=f
        return (mul(g,a),mul(h,b),mul(mul(h,p),inv(g)))
    orbits=set()
    for x in product(G,repeat=3):
        a,b,p=x
        y=act(x,(inv(a),inv(b)))
        assert y==(I,I,norm(a,b,p))
        orbits.add(y)
    assert len(orbits)==len(G)
    for x in orbits:
        for f in product(G,repeat=2):assert norm(*act(x,f))==x[-1]
    print('PASS Original SO(3) validator. 24 proper signed permutations. All 13,824 frame triples normalize to 24 representatives.')
    n=0
    for H,J in product(G,repeat=2):
        T=mul(H,inv(J))
        for P0 in G:
            expected=mul(P0,T)
            for P1 in G:
                assert (mul(P0,H)==mul(P1,J))==(P1==expected)
                # Compute mismatch in the normalized frame with R = rho_u = I.
                assert mul(inv(norm(J,I,P1)),norm(H,I,P0))==mul(inv(mul(P1,J)),mul(P0,H))
                n+=1
    for K,T in product(G,repeat=2):
        V=inv(mul(K,T))
        assert (tr(V),tr(mul(V,T)))==(tr(mul(K,T)),tr(K))
    print('PASS',n,'closed-stage comparisons with all H,J,P0,P1 in that group. All 576 angle swaps verified by trace.')
    states={str(i):replay.Primitive(str(i),1,g,0,True) for i,g in enumerate(G)}
    for i in range(24):
        n={k:str((i+j)%24) for j,k in enumerate(('b1','b0','u','s'))}
        edges=(('b1','b0'),('u','s'))
        conn=tuple((a,b,mul(states[n[b]].rho,inv(states[n[a]].rho))) for a,b in edges)
        z=replay.Decorated('probe','probe',F(1),tuple(n.items()),edges,conn,'u')
        assert replay.validate_configuration(z,states)==n
        z2=replay.assemble(z,states,(n['u'],str((i+4)%24)),'diagnostic-only')
        assert z2.edges==edges and set(replay.connection_map(z2))==set(edges)
        assert all(dict(z2.nodes)[k]==n[k] for k in ('b0','b1','s'))
        assert z2.history[0].site=='u' and len(z2.history)==1 and z2.marked=='u'
    print('PASS Original fixed-frame replay on 24 synthetic inputs. Both missing mixed edges remain absent and only u changes primitive decoration.')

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

def components():
    zero,one,two=Poly(),Poly({'':1}),Poly({'':2})
    k,h,C0,C1,a,M,p,q,r=map(lambda t:Poly({t:1}),'khijampqr')
    x=C0+k*h*(C1-C0)
    y=C1+k*h*(C0-C1)
    assert x+y==C0+C1 and x-y==(one-two*k*h)*(C0-C1)
    assert y-C0==(one-k*h)*(C1-C0)
    assert x-C1==(one-k*h)*(C0-C1)
    for f0,f1,fu in product(range(2),repeat=3):
        def out(f):return one-a if (fu+f)%2 else a
        diff=out(f0)-out(f1)
        assert diff*diff==((one-two*a)*(one-two*a) if f0!=f1 else zero)
        assert (out(f0)==out(f1))==(f0==f1)
        if f0!=f1:assert out(f0)+out(f1)==one
    # Comparisons depend only on weak ordering, including threshold ties.
    for L,D,E,F0 in product(range(4),repeat=4):
        assert ((D+E>L)!=(D+F0>L))==(min(E,F0)<=L-D<max(E,F0))
        assert ((E>L)!=(F0>L))==(min(E,F0)<=L<max(E,F0))
    print('PASS Exact symbolic simultaneous and successive flux identities, all eight endpoint parity patterns and threshold order tests including ties.')
    def step(z,edges):
        out=dict(z)
        for i,j,w in edges:
            d=k*w*(z[j]-z[i])
            out[i]=out[i]+d;out[j]=out[j]-d
        return out
    # ER164 no-flip trial. Preserve equal spokes and zero mixed affinities.
    edges=[('s','t',one),('0','1',h),('s','u',r),('t','u',r),('0','u',one-r),('1','u',one-r),
           ('0','t',zero),('1','s',zero)]
    z={'0':C0,'1':C1,'s':M-p,'t':M+q,'u':M}
    after=step(z,edges)
    assert after['0']-after['1']==(one-k*(one-r+two*h))*(C0-C1)
    # ER161 opening. Both A signs flip after the simultaneous evaluation.
    z.update({'0':M,'1':M})
    D=p+q
    X=lambda t:t-k*(D+r*t)
    closed=step(z,edges)
    assert closed=={'s':M-X(p),'t':M+X(q),'u':M+k*r*(q-p),'0':M,'1':M}
    flip={'s','t'}
    newedges=[(i,j,one-w if ((i in flip)!=(j in flip)) else w) for i,j,w in edges]
    def terms(site):
        return {j if i==site else i:w*(closed[j if i==site else i]-closed[site]) for i,j,w in newedges if site in (i,j)}
    common=(one-r)*k*r*(q-p)
    assert terms('0')=={'1':zero,'u':common,'t':X(q)}
    assert terms('1')=={'0':zero,'u':common,'s':-X(p)}
    assert X(q)*X(q)-X(p)*X(p)==(q-p)*D*(one-k*r)*(one-k*(two+r))
    # Check symbolic nonnegative slack decompositions under r in [0,1],
    # p,q>0, k>=0, k(1+r(1-r))<=1. No numerical coupling is used.
    Wcap=k*r*(one-r)*D
    assert Wcap-common==two*k*r*(one-r)*p
    assert Wcap+common==two*k*r*(one-r)*q
    for t,other in [(p,q),(q,p)]:
        assert X(t)+k*D==(one-k*r)*t
        assert (one-k)*D-X(t)==other+k*r*t
        assert D-Wcap+X(t)==D*(one-k*(one+r*(one-r)))+(one-k*r)*t
        assert D-Wcap-X(t)==k*((one-r)+r*r)*D+other+k*r*t
    print('PASS ER164 tied-spoke recurrence and ER161 opening. Recomputed both B stresses, factored difference and four signed bound certificates over integer polynomials.')

def serial():
    # Enumerate every one-successor transition function on a three-label set.
    # These are abstract support examples, with no physical probabilities.
    answers=set()
    for succ in product(range(3),repeat=3):
        b1,b0,u=range(3)
        if succ[b1]==b0 and succ[b0]==u:
            assert succ[succ[b1]]==u
            answers.add(succ[b1]==u)
    assert answers=={False}
    outcomes=set()
    for arm in (0,1):
        edges={(1,0),(0,2)}
        if arm:edges.add((1,2))
        assert any((1,j) in edges and (j,2) in edges for j in range(3))
        outcomes.add((1,2) in edges)
    assert outcomes=={True,False}
    # Equality of a carrier's current source is an extra condition.
    actual={}
    for bits in product((0,1),repeat=2):
        match=lambda end:tuple(i for i in range(2) if end==i and bits[i])
        actual[bits]=match(0)
        assert match(1)==((1,) if bits[1] else ())
    assert actual=={(0,0):(),(0,1):(),(1,0):(0,),(1,1):(0,)}
    print('PASS Two-step support is compatible with either direct-support case. Four source-matching rows and reverse-location controls.')
if __name__=='__main__':
    seeds()
    algebra()
    components()
    serial()

