"""Local-edge QMO D2 as a comparison, not an adopted law. Exact symbolic checks."""
import sympy as s
x,y,a,b,c,I,h,u,r,nu,t=s.symbols('x y a b c I h u r nu t',positive=True)
def zero(f):
    if isinstance(f,s.MatrixBase):
        for v in f:zero(v)
    else:assert s.factor(f)==0,s.factor(f)
P=s.Matrix(6,6,lambda i,j:int((i-j)%6==1))
B=s.eye(6)-P.T
def sc(v,w):return v.multiply_elementwise(w)
def sq(v):return sc(v,v)
def L(K):return B.T*s.diag(*K)*B
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def tri(v,w,z):return s.Matrix([v,w,z,v,w,z])
gap=(1-x)*(1+2/x-y*(1+x))
beta=x*x+2*(1-x)/(x*y)
# D2 divided by I*u. Check ALL six equations with generic positive x, y.
R=tri(1,x,1)
pattern=tri(2,-1,-1)
one=s.ones(6,1)
zero((P+P.T-2*s.eye(6))*R+gap/9*sc(R,sq(B*pattern))+y*sc(R,sq(R)-beta*one))
zero(x*y*(beta-x*x)-2*(1-x))
zero(gap-(1-x)*(x+2-y*x*(x+1))/x)
for sign in (1,-1):
    U=s.Rational(2+sign,3)
    K=U*sq(R)
    H=pattern*h
    prev=sign*P.T*H
    nxt=sign*P*H
    zero(prev+nxt-2*H+L(K)*H)
    zero(det(H,nxt)-3*sign*h*h)
    vel=(nxt-prev)/2
    j=sc(sc(K,B*H),vel+P.T*vel)/2
    zero(j-tri(1,0,1)*s.Rational(9,4)*sign*U*h*h)
    zero(sum(j)/6-3*sign*U*h*h/2)
    zero(sc(K-P.T*K,sc(B*prev,B*H)))
    def storage(f,g,k):
        terms=sc(k,sc(B*f,B*g))/4
        return sq(g-f)/2+terms+P*terms
    E=storage(H,nxt,K)
    Em=storage(prev,H,P.T*K)
    zero(E-Em+B.T*j)
    zero(sum(E)-9*h*h)
    if sign==1:zero(4*E/h**2-tri(9,9,0))
    else:zero(4*E/h**2-tri(5,5,8))
    centered=(E+Em)/2
    zero(sq(B*centered)-sq(sc(K,sq(B*H))/8))
    # Edge action and the local squared-gap term are invariant as sums under the shift.
    zero((P*R-R).dot(P*R-R)-(R-P.T*R).dot(R-P.T*R))
    zero(sum(sc(K,sq(B*H)))-sum(sc(P*K,sq(B*nxt))))
    zero(P**3*H-H)
    print('PASS six-site recurrence, current, zero wave work, and centered area-independent energy test, sign',sign)
# Uniform edges initially at same two values, field centered with no incoming rotation.
A,G=s.symbols('A G')
H=tri(a,b,-a-b)
Z=A*one-G*sq(B*H)
H1=t*H
H2=2*H1-H-L(sq(Z))*H1
zero(det(H1,H2)-9*t**2*G**2*a*b*(a-b)*(a+b)*(a+2*b)*(2*a+b))
zero(det(H, L(sq(B*H))*H))
print('PASS local feedback start from standing data and exact cancellation of the first contrast term')
