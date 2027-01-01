"""Exact tests for current, graph coefficients, maximum transport and quotient lift."""
import sympy as S
def zero(expr):
    if isinstance(expr,S.MatrixBase):
        for z in expr:zero(z)
    else:
        test=S.factor(expr)
        assert test==0,test
n=6
I=S.eye(n)
P=S.Matrix(n,n,lambda i,j:int((i-j)%n==1))
D=I-P.T
H=S.Matrix(S.symbols('x:6'))
past=S.Matrix(S.symbols('p:6'))
k=S.Matrix(S.symbols('k:6'))
L=D.T*S.diag(*k)*D
v=H-past-L*H/2
future=2*H-past-L*H
def sq(V):return V.multiply_elementwise(V)
def energy(a,b,k):
    cross=S.diag(*k)*S.diag(*(D*a))*D*b
    return sq(a-b)/2+(I+P)*cross/4
J=S.diag(*k)*S.diag(*(D*H))*(I+P.T)*v/2
zero(energy(H,future,k)-energy(past,H,k)+D.T*J)
zero(sum(energy(past,H,k))-((H-past).dot(H-past)+past.dot(L*H))/2)
u=S.Matrix([2,-1,-1]*2)
eq=S.Matrix.vstack(*[L*(P**j*u)-P**j*u for j in (0,1,2)])
assert S.linsolve(eq,tuple(k))==S.FiniteSet((S.Rational(1,3),)*6)
print('PASS incoming current and invariant at arbitrary fixed weights, unique simultaneous strength on labeled ring')
a,b,c,d=S.symbols('a b c d')
X=S.Matrix([a,b,-a-b])
V=S.Matrix([c,d,-c-d])
O=a*d-b*c
prev=X/2-V
Y=X/2+V
V1=V/2-3*X/4
def det(S1,S2):return S1[0]*S2[1]-S1[1]*S2[0]
Q=S.eye(3).col_join(S.eye(3))
def flux(Z,W):return S.diag(*(D*Q*Z))*(I+P.T)*Q*W/6
E=(V.dot(V)+3*X.dot(X)/4)/2
R=O/2
zero(det(prev,X)-O)
zero(det(Y,V1)-O)
zero((V1.dot(V1)+3*Y.dot(Y)/4)/2-E)
zero(sum(flux(X,V))-2*R)
zero(sum(energy(Q*prev,Q*X,S.ones(6,1)/3))-2*E)
zero(3*O**2-X.dot(X)*V.dot(V)+X.dot(V)**2)
zero(4*(E**2-9*R**2)-(V.dot(V)-3*X.dot(X)/4)**2-3*X.dot(V)**2)
for sign in (-1,1):
    U=sign*S.Matrix([X[2]-X[1],X[0]-X[2],X[1]-X[0]])/2
    zero(U.dot(X))
    zero(U.dot(U)-3*X.dot(X)/4)
    zero(det(X,U)-sign*X.dot(X)/2)
    zero(flux(X,U)-sign*sq(D*Q*X)/12)
print('PASS exact signed transport deficit, two directions of equality, six-step return')
M=S.Matrix([[S.Rational(1,2),1],[-S.Rational(3,4),S.Rational(1,2)]])
zero(M**3+S.eye(2))
mu=S.symbols('mu',positive=True)
z0,z1,z2=S.symbols('z0 z1 z2')
for i in range(3):
    eq=mu*(X[i]-S.Matrix([z0,z1,z2]).dot(X))-X[i]
    roots=S.solve([eq.diff(a),eq.diff(b),z0+z1+z2-1],[z0,z1,z2])
    for j,z in enumerate((z0,z1,z2)):
        zero(roots[z]-(1-2/(3*mu) if i==j else 1/(3*mu)))
print('PASS exact modal neighbor and within-residue masses from two incident probes')
