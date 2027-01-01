"""Exact local identities for the round S3 comparison in chirality.md."""
import sympy as sp
I = sp.eye(3)
def skew(z):
    x,y,w=z
    return sp.Matrix([[0,-w,y],[w,0,-x],[-y,x,0]])
def norm_sq(X):
    return sum(x*x for x in X)
def zero(X):
    assert all(sp.cancel(x)==0 for x in X),X

# General frame and spinor normalization and the pointwise energy split
z = sp.Matrix(sp.symbols('z:3',real=True))
assert sp.expand(norm_sq(skew(z))-2*norm_sq(z)) == 0
x,y,q=z
B = -sp.I*sp.Matrix([[q,x-sp.I*y],[x+sp.I*y,-q]])/2
zero(B.H*B-norm_sq(z)*sp.eye(2)/4)
Y = sp.Matrix(3,3,sp.symbols('Y:9'))
y0 = sp.trace(Y)/3
S = (Y+Y.T)/2-y0*I
W = (Y-Y.T)/2
assert sp.expand(2*(norm_sq(Y)-sp.trace(Y.cofactor_matrix()))-3*norm_sq(S)-norm_sq(W))==0
p,K,a,b,M,t=sp.symbols('p K a b M t',positive=True)
assert sp.expand(3*a*((-K+t*t)**2-K**2)+3*b*M*t*t-3*t*t*(a*t*t+b*M-2*a*K))==0
print('PASS frame and fundamental Gram, exact energy split, scalar threshold')

# Recover identities from the two original flat curvature requirements.
f,d,lap=sp.symbols('f d lap',real=True)
w=sp.Matrix(sp.symbols('w:3'))
g=sp.Matrix(sp.symbols('g:3'))
lam=(1+f)/2
v=lam*(1-lam)
D=d*I+skew(w)
C=D.cofactor_matrix()
zero(C-d*d*I-d*skew(w)-w*w.T)
Z=sp.Matrix(3,3,sp.symbols('Z:9'))  # covariant curl of D, not yet restricted
F1=-K*I+(1-lam)*Z+D*skew(g/2)+(1-lam)**2*C
F2=-K*I-lam*Z+D*skew(g/2)+lam**2*C
zero(F1-F2-(Z-f*C))
zero(lam*F1+(1-lam)*F2-(-K*I+D*skew(g/2)+v*C))
zero(D*skew(g/2)+v*C-((v*d*d-w.dot(g)/2)*I+(g/2+v*w)*w.T+d*skew(g/2+v*w)))
# Trace equation before imposing the first harmonic.
h=1-f*f
w=-2*g/h
div=-2*lap/h-4*f*g.dot(g)/h**2
d2=K/v-w.dot(w)
assert sp.cancel(2*div-f*(3*d2+w.dot(w))+4*(lap+3*K*f)/h)==0
print('PASS two original flatness equations and first-harmonic necessity')

# Independent check of sufficiency in normal coordinates, all gradient components.
# d is the local scalar value with d^2 determined. The sign is free.
D=d*I+skew(w)
grad_d=2*f*d*g/h
grad_w=2*K*f*I/h-4*f*g*g.T/h**2
E=sp.LeviCivita
curl=sp.zeros(3)
for j in range(3):
    deriv=grad_d[j]*I+skew(grad_w.row(j))
    for i in range(3):
        for k in range(3):
            curl[:,i]+=E(i,j,k)*deriv[:,k]
zero(curl+skew(grad_d)-sp.trace(grad_w)*I+grad_w)
for coeff in [1-lam,-lam]:
    # Direct dual curvature of A*+coeff D, including d(coeff).
    test=-K*I+coeff*curl+D*skew(g/2)+coeff**2*D.cofactor_matrix()
    for term in test:
        reduced=sp.cancel(sp.expand(term).subs(d**2,d2))
        assert reduced==0,reduced
c=sp.symbols('c')
assert sp.cancel((K/v-4*K*(c*c-f*f)/h**2)-4*K*(1-c*c)/h**2)==0
print('PASS both flat frames for all allowed first harmonics and either sign')

# Independent conformal check. The scale of a round boost is
# (cosh t + u sinh t)^(-1) with u a coordinate on the unit S3.
# The inner product of each coordinate with itself averages to 1/4.
u=sp.symbols('u')
scale=1/(sp.cosh(t)+u*sp.sinh(t))
def variation(expr):
    return sp.expand(sp.diff(expr,t,2).subs(t,0)).subs(u**2,sp.Rational(1,4))
assert sp.simplify(variation(scale**p)-p*(p-3)/4)==0
assert sp.expand(variation(3*a*K**2*scale**4+3*b*M*K*scale**2)-6*K*(2*a*K-b*M)/4)==0
# F has components -K epsilon_ija. The mixed derivative cannot vanish.
contraction=sp.Matrix(3,3,lambda a,i:sum(-K*E(j,i,a)*g[j] for j in range(3)))
assert sp.expand(norm_sq(contraction)-2*K*K*g.dot(g))==0
print('PASS conformal sign change and nonzero mixed coefficient at equality')

# Two frame projection cancellation, with v*w=-grad(lambda).
psi=sp.Matrix(sp.symbols('psi:3'))
u=sp.Matrix(sp.symbols('u:3'))
D=d*I-skew(u)/v
total=psi*u.T+v*skew(psi)*D
zero(total+total.T-2*sp.trace(total)*I/3)
print('PASS two-frame local tensor cancellation')

# Determine four constant orientation weights independently. Verify every
# algebraic component and the cancellation needed for nonconstant rotations.
axes=[I.col(i) for i in range(3)]
R=[I]+[2*e*e.T-I for e in axes]
lam=sp.symbols('l:4')
S=sum((l*r for l,r in zip(lam,R)),sp.zeros(3))
sol=sp.solve([sum(lam)-1,*list(S-I/2)],lam,dict=True)
assert len(sol)==1
L=[sol[0][l] for l in lam]
assert L==[sp.Rational(k,8) for k in [5,1,1,1]]
z1,z2,z3,z4,z5=sp.symbols('z1:6')
Z=sp.Matrix([[z1,z3,z4],[z3,z2,z5],[z4,z5,-z1-z2]])
dl=[0]+[Z[i,i]/2 for i in range(3)]
phi=[e.cross(Z*e)/(2*L[i+1]) for i,e in enumerate(axes)]
phi.insert(0,-sum((l*p for l,p in zip(L[1:],phi)),sp.zeros(3,1))/L[0])
assert sum(dl)==0
zero(sum((l*p for l,p in zip(L,phi)),sp.zeros(3,1)))
zero(sum(((dl[j]*I+L[j]*skew(phi[j]))*R[j] for j in range(4)),sp.zeros(3))-Z)
print('PASS unique normalized 5:1:1:1 weights and all five traceless directions')

# Fixed signed permutations, exact finite center recovery with only weights.
from itertools import permutations,product
rot=[]
for perm in permutations(range(3)):
    for signs in product([-1,1],repeat=3):
        Q=sp.diag(*signs)*I[list(perm),:]
        if Q.det()==1:
            rot.append(Q)
assert len(rot)==24
vectors=sp.Matrix([list(Q) for Q in rot])
assert vectors.T*vectors==8*sp.eye(9)
assert sum(rot,sp.zeros(3))==sp.zeros(3)
weights=[sp.Rational(int(Q==I),2)+sp.Rational(1,48)+sp.trace(Y.T*Q)/8 for Q in rot]
assert sp.expand(sum(weights))==1
zero(sum((l*Q for l,Q in zip(weights,rot)),sp.zeros(3))-I/2-Y)
print('PASS fixed 24-frame exposure, exact center recovery in all nine directions')
