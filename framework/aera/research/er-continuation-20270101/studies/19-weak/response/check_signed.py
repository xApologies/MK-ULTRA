"""Both signed time sequences, transfer products and the even-block multiplier test."""
import sympy as S
from itertools import product
if not __debug__:raise RuntimeError("Keep assertions enabled")
x,y,z=S.symbols("x y z",positive=True)
A=2/x+y*x**2
c=2/x-2*y*x*x
I=S.eye(6)
D=I-I[[1,2,3,4,5,0],:]
def eq(a,b=0):
    diff=a if b==0 else a-b
    for el in list(diff) if isinstance(diff,S.MatrixBase) else [diff]:
        assert S.cancel(el)==0,el
def F(n):return S.Matrix([(-1 if n%2 else 1)*[2,-1,-1][(j-n)%3] for j in range(6)])
def L(j):return sum((D[l%6,:].T*D[l%6,:] for l in [j,j+3]),S.zeros(6))
for tau in (1,-1):
    M=x+tau
    b=A-y-M
    for a,d in product((1,-1),repeat=2):
        if a*d==tau:
            eq(M*a-d,x*a)
            eq(M*d-a,x*d)
        else: eq(M*a-d,(x+2*tau)*a)
    def R(n):return S.Matrix([[x,1,tau,tau*x,tau,1][(n-j+1)%6] for j in range(6)])
    def T(n):return S.diag(*[g*r/3 for g,r in zip(D*F(n),R(n))])*D
    for n in range(6):
        f,r=F(n),R(n)
        eq(F(n-1)+F(n+1)-2*f+D.T*S.diag(*[k*k/3 for k in r])*D*f)
        eq(R(n-1)+R(n+1),S.Matrix([(A-y*t*t-b*g*g/9)*t for t,g in zip(r,D*f)]))
        mat=S.diag(*[A-3*y*t*t-b*g*g/9 for t,g in zip(r,D*f)])
        eq(T(n+1).T*T(n),tau*L(n%3))
        eq(T(n+1).T*mat*T(n-1),-c*L((n+1)%3))
        for j in range(6):
            sign=lambda h: 1 if h in (1,x,S.Integer(1)) else -1
            eq(sign(R(n)[j])*sign(R(n+1)[j]),tau if (j-n)%3==0 else 1)
    print('PASS six phases, real amplitudes, mixed terms and both memory products at tau =',tau)
    P=S.Matrix([[0,0,1],[1,0,0],[0,1,0]])
    d=S.eye(3)-P.T
    frame=S.diag(-P,S.diag(tau,1,1)*P)
    C=d.T*S.diag(1,0,-1)
    L0=d.T*S.diag(1,x*x,1)*d/3
    E=S.diag(2-M+2*y,2-c,2-M+2*y)
    G=L0.row_join(2*C).col_join((2*b*C.T/3).row_join(E))
    pencil=frame+frame.T+G-2*S.eye(6)
    f2=S.factor(frame.det()*pencil.det(method='berkowitz')/4)
    expected=S.Rational(16,3)*tau*b*(x+2*tau)**2*(x-tau)**2*(x**3*y-1)/x**2
    eq(f2,expected)
    print('PASS even determinant at +1 for tau =',tau)
    if tau==-1:
        # Remove the uniform factor exactly before evaluating the other endpoint.
        # t+2=(z+1)^2/z, so the half second derivative at z=-1 is -f(-2).
        poly=S.Poly(S.expand(frame.det()*(z*frame+frame.T/z+G-2*S.eye(6)).det(method='berkowitz')*z**6),z)
        assert poly.degree()==12 and poly.LC()==1
        for i in range(6):eq(poly.nth(i),poly.nth(12-i))
        eq(poly.eval(-1));eq(poly.diff().eval(-1))
        fm=-poly.diff().diff().eval(-1)/2
        s=x**3*y
        P1=x**4+2*(1-x)*(3*x+2)+6*x*y
        P2=2*s**2+(2+4*x-3*x**2)*s+2*x*x-4*x-4
        eq(fm,-8*P1*P2/(3*x**3))
        eq(P2,-x*x-(1-s)*(2*s+4+4*x-3*x*x))
        print('PASS signed reversal at -1. Negative real expanding multiplier on s <= 1')
B=3/x-1/x**3-1-x
eq(B-(2/x-x-1-y*(1-x*x)),(1-x*x)*(y-1/x**3))
eq(B.diff(x),(3-3*x*x-x**4)/x**4)
eq(B*x**3,(1-x)*(x**3+2*x*x-x-1))
X=(S.sqrt(21)-3)/2
eq(X*X+3*X-3)
assert 0<X<1
top=2*(x*(x+2)/(x+1)-1/x)
eq(top.diff(x),2*(1+1/(x+1)**2+1/x**2))
eq(top.subs(x,1),1)
print('PASS energy ceiling and necessary normalized memory ratio range')
