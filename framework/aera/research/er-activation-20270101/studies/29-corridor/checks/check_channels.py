"""Two-input tests. Crossed values are algebraic probes, not admitted histories."""
from fractions import Fraction as F
from pathlib import Path
import runpy, contextlib, io, sys
import sympy as s
assert __debug__
base=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(base/'signature/check_signatures.py'))
p,u,m,v,l,b=[g[k] for k in ('p','u','m','v','l','b')]
D=l*m
L=l*v
h,K,t=s.symbols('h K t')
def proposal(o,c,r):return s.expand(h+(1-h)*o-h*c+r)
same=[(D+b*K,1-L-D-b*K,0),(D,1-L-D,b*K),(D+b,1-L-D-b,b*(K-1))]
for o,c,r in same:
    assert s.expand(proposal(o,c,r)-L*h-D-b*K)==0
    assert s.expand(proposal(o+t,c-t,r-t)-proposal(o,c,r))==0
assert D>0 and 1-L-D-b==F(1,10)
assert s.expand(proposal(p*m,1-p,L*h+D+b*K-p*(m+v*h))-(L*h+D+b*K))==0
print('PASS distinct exact rate and forcing decompositions for the same survivor update.')
assert s.expand(proposal(t,0,0)-h)==(t-h*t)
# A pair of admissible trials fixes two effective parameters only.
o,c,r=s.symbols('o c r')
assert s.Matrix([proposal(o,c,r).subs(h,x) for x in [0,1]]).jacobian([o,c,r]).nullspace()==[s.Matrix([-1,1,1])]
def branch(seq):
    r=list(g['intervals'](g['trace'](seq)))
    prev,end=r[-2:]
    lo,hi=prev[1]
    J=end[3]
    e=[max(J[i]+m+v*q[i] for i in range(5)) for q in [lo,hi]]
    return (lo[5],hi[5]),e,J[5],end,J[2],prev
def coeff(M,j,top):
    # endpoints for the linear expression extended outside the input interval
    if top:return D+b,L
    return D+b/2*(1+(j+m)/M),L+b*v/(2*M)
for label,x,y,_ in g['pairs'][:2]:
    X,M,j,f,j2,r=branch(x)
    Y,N,k,q,k2,w=branch(y)
    assert j==k and X[1]<Y[0] and M[1]<N[0]
    first_top=(label=='X/Y')
    if not first_top:
        assert j2==k2
        assert f[4]==q[4]==2
        assert j+m+v*Y[1]<M[0]
        assert 0<M[0]-j-m<N[1]-j-m<v
    else:
        assert M[1]<j+m+v*X[0] and j+m+v*Y[1]<N[0]
        assert N[1]<j+m+v
    assert f[0][0][5]>q[0][1][5]
    assert f[1][0][5]-p*(m+v*X[1])>q[1][1][5]-p*(m+v*Y[0])
    assert (f[1][0][5]>q[1][1][5])==first_top
    assert (q[1][0][5]>f[1][1][5])!=first_top
    # Each coefficient is affine in 1/M. The determinant is bilinear
    # across the two contexts, so testing all four corners suffices.
    for z1 in M:
        for z2 in N:
            A,B=coeff(z1,j,first_top)
            G,T=coeff(z2,j,False)
            assert 0<A<A+B<1 and 0<G<G+T<1
            assert A>G and (A+B<G+T)==first_top
            assert A+B!=G+T and B!=T and A*T!=G*B
            assert (B>T)!=first_top
            for h0 in (X[0],Y[1]):
                assert A+B*h0>G+T*h0
    print('PASS',label,'two crossed inputs. Single opening, closing, additive forcing and base scaling fail under the conditional fixed-coefficient test.')
# Replay the crossing by changing only one array entry in a copy of a pre-R12
# environment. This verifies an operator identity, not the admission of a swap.
if len(sys.argv)>1:
    np,ns,mask,one,off,col=[g[k] for k in ('np','ns','mask','one','off','col')]
    def follow(seq):
        env=ns['new_env']()
        out=[]
        for stocks,_,_ in g['trace'](seq):
            state=[dict(P=off,C=col(e+(0,)),shell=mask,closure=mask,chi=one)
                   for e in (stocks,stocks[1:]+stocks[:1])]
            old=env['corridor_memory'].copy().ravel()[:6]
            _,env,log,ok,snap=ns['run_R'](state,env,cycles=1)
            assert ok
            J=env['adj_memory'].ravel()[:6]/float(l+b)
            H=env['corridor_memory'].ravel()[:6]
            D0=H+float(l)*J
            M0=(max(D0)-float(b))/float(l)
            Z=M0*(D0-float(b/2))/(max(D0)-float(b/2))
            restored=(Z-J-float(m))/float(v)
            assert max(abs(restored-old))<128*sys.float_info.epsilon
            out.append({k:v.copy() for k,v in env.items()})
        return out
    for label,x,y,_ in g['pairs'][:2]:
        presets=[follow(t) for t in (x,y)]
        stocks=g['trace'](x)[-1][0]
        for colid,seq in enumerate((x,y)):
            for rowid,hist in enumerate(presets):
                env={k:v.copy() for k,v in presets[colid][-2].items()}
                inp=hist[-2]['corridor_memory'].ravel()[5]
                env['corridor_memory'][5,0,0]=inp
                state=[dict(P=off,C=col(e+(0,)),shell=mask,closure=mask,chi=one)
                       for e in (stocks,stocks[1:]+stocks[:1])]
                st,env,log,ok,snap=ns['run_R'](state,env,cycles=1)
                assert ok
                _,Ms,j,*_=branch(seq)
                A,B=coeff(Ms[0],j,colid==0 and label=='X/Y')
                assert abs(env['corridor_memory'][5,0,0]-float(A)-float(B)*inp)<128*sys.float_info.epsilon
                assert abs((st[0]['C'][5,0,0]-5)/36-float(F(1,100)))<64*sys.float_info.epsilon
        print('PASS',label,'archived H2 replay of all crossed outputs, net transfer and R7 inverse.')

