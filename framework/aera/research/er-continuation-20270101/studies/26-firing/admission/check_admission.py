"""Finite support, exact parity and differential checks on D2. No physical settings."""
from itertools import product
import sympy as s
from sympy.polys.matrices import DomainMatrix
if not __debug__: raise RuntimeError('Enable assertions')
# A common field-pair label can only merge j and j+3.
X=(2,-1,-1,2,-1,-1)
for t in range(6):
    u=[tuple((-1 if (t+k)%2 else 1)*X[(j-t-k)%6] for k in (-1,0)) for j in range(6)]
    assert len(set(u))==3 and u[:3]==u[3:]
# Equitability requires equality of all positive target supports.
for strong,loops in product((False,True),repeat=2):
    patterns=[]
    for merge in product((0,1),repeat=3):
        def label(j):
            j%=6
            return j%3 if merge[j%3] else j
        def destinations(j):
            return {label(j+h) for h in (1,-1) if not strong or (j+min(h,0))%3!=1} | ({label(j)} if loops else set())
        if all(not merge[j] or destinations(j)==destinations(j+3) for j in range(3)):
            patterns.append(merge)
    assert patterns==[(0,0,0),(1,1,1)]
print('PASS two support partitions for the full ring and for the four strong contacts, with or without common loops')
# Exact product-ratio test. An odd log-weight vector cannot have constant ratios.
I=s.eye(6)
P=I.extract([5,0,1,2,3,4],range(6));D=I-P.T;H=P**3
assert ((I-P)*(I-H)).rank()==(I-H).rank()==3
assert (D.T*(I-H)).rank()==3
w=s.symbols('w0:6',positive=True)
assert s.factor((w[0]/w[5]-w[3]/w[2])*w[5]*w[2])==w[0]*w[2]-w[3]*w[5]
print('PASS positive ratio rigidity, strong-center comparison and odd divergence rank')
# Five matched strength observations. v spans the remaining odd field at a center.
v=s.Matrix([1,1,-1,-1,-1,1])
assert H*v==-v
assert (D*v)==s.Matrix([0,2,0,0,-2,0])
q=s.symbols('q',positive=True)
Lq=D.T*s.diag(w[0],q,w[2],w[0],q,w[2])*D/3
T=((2*I-Lq)*v)
assert T[:3,:]==s.Matrix([2,2-2*q/3,-2+2*q/3])
assert ((P*v).row_join(P.T*v)).rank()==2
assert (P*v)[1]==(P*v)[2] and (P.T*v)[1]==(P.T*v)[2]
# Four-cut counterexamples use a single odd vector at one time or a single unequal weak amplitude.
assert all((D*v)[j]==0 for j in (0,2,3,5))
x,Y,G,A,r,m=s.symbols('x Y G A r m')
def Q(z):return (A-Y*z*z-G)*z
assert s.expand(Q(r)-Q(m)-(r-m)*(A-G-Y*(r*r+r*m+m*m)))==0
assert s.cancel(2/x+Y*x*x-3*Y*x*x-2*(1-x**3*Y)/x)==0
eps=s.symbols('epsilon',positive=True)
assert s.expand((Q(r+eps)+Q(r-eps))/2-Q(r)+3*Y*r*eps**2)==0
print('PASS five-cut field and weight parity identities, four-cut freedom, nonlinear averaging residual')
# Strong-center ratio determinant. The section is a witness from the earlier proof.
x=s.Rational(49,50)
y=s.symbols('y')
c=(2/x+y*x*x-y-1-x)/9
P=s.Matrix([[0,0,-1],[1,0,0],[0,1,0]])
D=s.eye(3)-P.T
g=s.diag(3,0,-3)
R=s.diag(1,x,1)
m=s.diag(-P,P)
J=(2*s.eye(3)-D.T*R**2*D/3).row_join(-2*D.T*g*R/3).col_join((-2*c*R*g*D).row_join(s.diag(1+x-2*y,2/x-2*y*x**2,1+x-2*y)))
L=(m.T*J).row_join(-m.T**2).col_join(s.eye(6).row_join(s.zeros(6)))
N=s.eye(12)[3,:]+s.eye(12)[5,:]
# Rank after shifting the time origin by two steps.
W=L.inv()
assert W*L==s.eye(12) or (W*L-s.eye(12)).applyfunc(s.expand)==s.zeros(12)
A=(N*W**2).col_join(N*W).col_join(N)
M=N
for i in range(9):
    M=(M*L).applyfunc(s.expand)
    A=A.col_join(M)
U=DomainMatrix.from_Matrix(A.applyfunc(s.expand)).to_dense()
d=U.domain.to_sympy(U.det())
center=s.Rational(1170429537620,10**12)
radius=s.Rational(1,10**12)
p=s.Poly(d.subs(y,y+center),y)
margin=abs(p.nth(0))-sum(abs(p.nth(j))*radius**j for j in range(1,p.degree()+1))
assert p.degree()==24 and margin>s.Rational(9,10**11)
print('PASS twelve moving strong-center ratios see the entire odd state throughout the resonance bracket')
a,b,q,r=s.symbols('a b q r',real=True)
J=s.Matrix([[a,-b],[q*a-r*b,-q*b-r*a]])
assert s.expand(J.det()+r*(a*a+b*b))==0
print('PASS two consecutive strong-center ratios detect a nonreal resonant odd plane')
