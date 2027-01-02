"""Exact verification of identities used for a moving, nonstationary covariance."""
import sympy as s
def zero(M):
    for a in M if isinstance(M,s.MatrixBase) else [M]:
        assert s.simplify(s.expand(a))==0,a
def proof(z,alpha):
    z=s.Matrix(z)
    D=s.diag(*[s.sqrt(a) for a in alpha])
    v=D*z
    zero(v.dot(v))
    zero((v.H*v)[0]-1)
    P=s.kronecker_product(v*v.H,s.eye(2))
    zero(P*P-P);zero(P*P.conjugate());zero(s.trace(P)-2)
    # Exact nonnegative excess in the trace formula with a real rank-one addition.
    r=s.Matrix(s.symbols("r:"+str(len(alpha)*2),real=True))
    A=P+r*r.T
    zero(A-A.conjugate()-P+P.conjugate())
    zero(s.trace(P*A)-s.trace(P.conjugate()*A)-2)
    zero(P*A*P-P-P*A.conjugate()*P)
proof([1,-s.I],[s.S.Half]*2)
z=(1-s.sqrt(3)*s.I)/2
proof([1,z,z**2],[s.Rational(1,3)]*3)
proof([1,(1-s.I)/s.sqrt(2),-s.I],[s.S.Half,0,s.S.Half])
t=s.symbols('t',nonzero=True)
B=(t**2+t**-2)/2
zero(1-2*B*t**2+t**4)
zero((1-2*B+1)/(2*(1-B))-1)
print('PASS  Two, three and boundary anchors, normalized projections and positive trace identity')
c,d,a,b=s.symbols('c d a b',real=True)
q=s.symbols('q',positive=True)
u=s.sqrt(q)*c+s.I*d/s.sqrt(q);v=s.sqrt(q)*a+s.I*b/s.sqrt(q)
delta=u*s.conjugate(v)-(c+s.I*d)*(a-s.I*b)
zero(s.im(delta));zero(s.re(delta)-(1-q)*(d*b/q-c*a))
zero(c*c+d*d-u*u.conjugate()-(1-q)*(c*c-d*d/q))
zero(s.Matrix([[c,-d],[a,-b]]).det()-(a*d-b*c))
print('PASS  Outside-coverage counterexample, preserved commutator, two-anchor recovery')
for n in range(1,19):
    u=s.symbols('u')
    coef=s.Matrix(n,n,lambda i,j:s.chebyshevt(j,u).expand().coeff(u,i))
    zero(coef.det()-2**((n-1)*(n-2)//2))
# Exact check of equal-spacing hull criterion for rational multiples of pi, using cyclic gaps.
for m in (2,17):
    for den in range(1,129):
        for num in range(den):
            vals=sorted(set((num*j)%den for j in range(m+1)))
            gaps=[b-a for a,b in zip(vals,vals[1:]+[den+vals[0]])]
            assert (2*max(gaps)<=den)==(2*m*min(num,den-num)>=den)
print('PASS  Discrete cosine input factors through 18 cuts, cyclic gaps for 3 and 18 cuts on rational grids')
