"""Check the exact time-one normalization and induced inertia of the ER shell."""
import sympy as s
def zero(a):
    for z in a if isinstance(a,s.MatrixBase) else [a]:
        assert s.trigsimp(s.factor(z))==0,z
m,t,w,G=s.symbols('m tau omega GN',positive=True)
a,b=s.symbols('a b',real=True)
th=w*t
cs,sn=s.cos(th),s.sin(th)
J=s.Matrix([[0,1],[-1,0]])
L=s.Matrix([[cs,1/m],[-m*sn**2,cs]])
K=s.diag(m*sn**2,1/m)
zero(L.T*J*L-J)
zero(L.T*K*L-K)
zero((t*J*K*th/(sn*t))**2+th**2*s.eye(2))
zero(cs*s.eye(2)+J*K-L)
zero(m*((b-a)**2+2*(1-cs)*a*b)/2-(m*(b-a*cs)**2/2+m*sn**2*a**2/2))
act=w*((a*a+b*b)*cs-2*a*b)/(64*s.pi*G*sn)
zero(-1/s.diff(act,a,b)-32*s.pi*G*t*sn/th)
print('PASS  Canonical step and invariant, principal logarithm, endpoint-action normalization')
# Direct projector identity for a symbolic two-port matrix with two interior entries.
z,v1,v2=s.symbols('z v1 v2')
b1,b2,b3,b4=s.symbols('b1 b2 b3 b4')
B=s.Matrix([[b1,b2],[b3,b4]])
A=s.diag(v1,v2)
R=(A-z*s.eye(2)).inv()
lift=s.eye(2).col_join(-R*B.T)
D=-z*s.eye(2)-B*R*B.T
zero(lift.T*lift+D.diff(z))
zero((z*s.eye(2)+B*R*B.T-z*s.eye(2)).row_join(B)*lift)
# Exact spectrally nontrivial graph control. Uniform three-node complete graph.
L3=3*s.eye(3)-s.ones(3)
Z=s.Matrix([[1,0],[0,1],[-1,-1]])
zero((L3-3*s.eye(3))*Z)
zero(Z*(Z.T*Z).inv()*Z.T-L3/3)
# z-series of theta/sin(theta), using the integral u(1-u).
u=s.symbols('u')
for index in range(6):
    zero(s.integrate((u*(1-u))**index,(u,0,1))-s.factorial(index)**2/s.factorial(2*index+1))
A0=s.Symbol('a0')
zero(3/(A0-z)-3/(4-z)-3*(4-A0)/((A0-z)*(4-z)))
zero(2/(4-z)-2*u*(1-u)/(1-z*u*(1-u))-2*(1-2*u)**2/((4-z)*(1-z*u*(1-u))))
print('PASS  Shell derivative Gram matrix, projector example, series and convexity gap algebra')

