"""Exact spectral test for passive linked scalars, including all population scalings."""
from pathlib import Path
import runpy
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
helpers=runpy.run_path(str(Path(__file__).with_name('check_occurrences.py')))
replay=helpers['replay']
cycles=helpers['cycles']
t,z=s.symbols('t z')
def pencil(sign):
    P=s.Matrix([[0,0,sign],[1,0,0],[0,1,0]])
    D=s.eye(3)-P.T
    return z*P+P.T/z-2*s.eye(3)+D.T*s.diag(1,t,1)*D/3
A=pencil(1)
B=pencil(-1)
even=(z-1)**2*(z+1)**2*(3*z**2-(2+t)*z+3)/3
assert s.expand(z**3*A.det()-even)==0
for a,v in [(1,[1,1,1]),(-1,[2,-1,-1])]:
    M=A.subs(z,a)
    assert (M*s.Matrix(v)).applyfunc(s.expand)==s.zeros(3,1)
    assert s.Poly(M[:2,:2].det(),t).count_roots(0,1)==int(M[:2,:2].det().subs(t,1)==0)
p=s.expand(-27*z**3*B.det())
R=s.resultant(p,z**18-1,z)
f=361*t**3+8910*t**2+40149*t+50517
g=5329*t**3-9882*t**2-12339*t+22383
assert s.expand(R+1024*(t-3)*(t+3)*(t+39)**2*(25*t-3)**2*f**2*g**2)==0
assert s.gcd(p.subs(t,s.Rational(3,25)),z**18-1)==z**2+z+1
eta=(-1+s.I*s.sqrt(3))/2
M=B.subs({t:s.Rational(3,25),z:eta}).applyfunc(s.simplify)
h=s.Matrix([475-57*s.sqrt(3)*s.I,-299+75*s.sqrt(3)*s.I,326])
assert (M*h).applyfunc(s.expand)==s.zeros(3,1) and M.rank()==2
print('PASS even determinant and odd resultant. The only odd exception inside 0<t<1 is t=3/25 at the nontrivial cube roots.')
for c in range(1,8):
    F,initial,blocks=replay(c)
    # On relative positions j-n the next site is j-n-1-step.
    G={(j,hist,r):((j-1-int(out[1][-1]=='M'))%6,out[1],out[2])
        for j in range(6) for (i,hist,r),out in F.items() if i==j%3}
    assert len(G)==len(set(G.values()))==36
    assert set(G)=={(j,hist,r)for j,(_,hist,r)in initial}
    # Opposite even profiles of the 18-key quotient.
    for C in cycles(F):
        if len(C)%2==0:
            v=[sum((-1)**k for k,K in enumerate(C) if K[0]==i) for i in range(3)]
            assert v[1]*v[2]<0 and v[0]!=-2*v[2]
            if c==5: assert v==[-1,4,-3]
        counts=[sum(K[0]==i for K in C)for i in range(3)]
        assert counts in [[5,8,5],[3,4,2],[2,4,3]]
    # Opposite odd profiles for eta, discarding the overall 1/2 and cycle factor.
    cols=[]
    for C in cycles(G):
        assert len(C) in (9,18)
        col=[sum((int(j==i)-int(j==i+3))*eta**((-k)%3)
                   for k,(j,_,_)in enumerate(C)) for i in range(3)]
        cols.append(s.Matrix(col).applyfunc(s.expand))
    V=s.Matrix.hstack(*cols)
    basis=V.columnspace()
    assert len(basis)==(2 if c in (4,6) else 1)
    w=s.symbols('w',real=True)
    extended=s.Matrix.hstack(*basis,s.diag(1,w,1)*h)
    minor=s.expand(extended[:extended.cols,:].det())
    a,b=minor.as_real_imag()
    cert=s.simplify(a.diff(w)*b.subs(w,0)-b.diff(w)*a.subs(w,0))
    assert cert.is_zero==False
    print('PASS route',c,'odd profile rank',len(basis),'real incompatibility determinant',cert)
print('PASS all nonzero real population rescalings exclude nonuniform, unforced waves on the repeated 18-step record.')
