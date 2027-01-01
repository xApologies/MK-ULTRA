"""Exact inverse and reflection tests. No numerical input parameters."""
import sympy as s
def zero(expr):
    if isinstance(expr,s.MatrixBase):
        for val in expr:zero(val)
    else:assert s.factor(expr)==0,s.factor(expr)
p,k,a,b,d,e,U,K,V,L=s.symbols('p k a b d e U K V L')
q=1-p
A=1-3*k*p
B=1-k*(1+p)
rho=3*(B-A)/(1-A)
zero(rho-1+q/p)
zero(1/(2-rho)-p)
zero((1-A)/(3*p)-k)
P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
D=s.eye(3)-P.T
X=s.Matrix([a,b,-a-b])
Y=s.Matrix([d,e,-d-e])
lap=D.T*s.diag(K,V,V)*D
Z=2*X-lap*X-Y
def odd(v):return (v[0]-v[1])/2
def even(v):return 3*(v[0]+v[1])/2
def area(v,w):return v[0]*w[1]-v[1]*w[0]
v=(2-(even(Z)+even(Y))/even(X))/3
u=(2-v-(odd(Z)+odd(Y))/odd(X))/2
zero(v-V)
zero(u-K)
zero(area(X,Z)-area(Y,X)-(K-V)*(a*a-b*b))
zero(((area(X,Z)-area(Y,X))/(U*(a*a-b*b))).subs({K:U,V:U*q/p})-rho)
zero(1-(L*U/K)/(L*U/V)-rho.subs(p,K/(K+V)))
g=D*X
blind=D.T*s.diag(*g)
zero(blind*s.Matrix([1/x for x in g]))
zero(blind.extract([0,1],[0,1]).det()-g[0]*g[1])
a0,b0,c0=s.symbols('a0 b0 c0')
H=s.Matrix([a0,b0,c0])
lap0=D.T*s.diag(U,K,V)*D
zero((2*H-lap0*H).jacobian(H)-(2*s.eye(3)-lap0))
print('PASS continuity ratios, wave inversion, geometry, determinant and blind direction')
# Reflection maps sites j -> -j and oriented edges j -> -j-1 with reversed gap.
F=s.Matrix(6,6,lambda i,j:int((i+j)%6==0))
R=s.Matrix(6,6,lambda i,j:int((i+j+1)%6==0))
T=s.Matrix(6,6,lambda i,j:int((j-i-1)%6==0))
D6=s.eye(6)-T
zero(D6*F+R*D6)
zero(D6*T-T*D6)
Z0=s.Matrix([-2,1,1]*2)
zero(F*Z0-Z0)
zero(T**3*Z0-Z0)
fixed=(F-s.eye(6)).col_join(T**3-s.eye(6)).col_join(s.ones(1,6))
assert fixed.rank()==5
zero(fixed*Z0)
zero((R*s.Matrix([U,V,V]*2)-s.Matrix([U,V,V]*2))[0]-(V-U))
print('PASS six-site D2 reflection equivariance and invariant one-dimensional centered field')
