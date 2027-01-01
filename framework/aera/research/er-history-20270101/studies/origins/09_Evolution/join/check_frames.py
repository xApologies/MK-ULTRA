"""Exact arithmetic tests of the continuous calculation. No input scale is assigned."""
import sympy as s
from itertools import product
I=s.eye(3)
E=I.columnspace()
def J(x):
 a,b,c=x
 return s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
def tf(x):return x-I*s.trace(x)/3
def flat(x):return x.reshape(9,1)
def unvec(x):return x.reshape(3,3)
def norm(x):return s.trace(x.T*x)
def check(x):
 assert all(s.simplify(v)==0 for v in x) if isinstance(x,s.MatrixBase) else s.simplify(x)==0,x
# Pointwise constant-curvature contraction and orthogonal splitting
Y=unvec(s.Matrix(s.symbols('y:9')))
A=Y.T-I*s.trace(Y)
k=s.KroneckerDelta
R0=s.Matrix(3,3,lambda a,i: sum(k(j,a)*Y[i,j]-k(i,a)*Y[j,j]+Y[a,i]-k(i,j)*Y[a,j] for j in range(3)))
check(R0-2*Y-A)
check(-2*s.trace(Y.cofactor_matrix())-s.trace(Y.T*A))
S=tf((Y+Y.T)/2)
W=(Y-Y.T)/2
check(2*norm(Y)-2*s.trace(Y.cofactor_matrix())-3*norm(S)-norm(W))
# For constant left-frame components, direct expansion yields same gauge-fixed form.
t=s.symbols('t',real=True)
D=I+t*Y # geometry measured in units with 1/R=1, coframe s=2
B=D.cofactor_matrix()-2*D
hess=norm(B).expand().coeff(t,2)
der=[J(e)*Y-Y*J(e) for e in E]
div=sum((der[i][:,i] for i in range(3)),s.zeros(3,1))
check(hess+norm(div)-sum(map(norm,der))-2*s.trace(Y.T*(Y+A)))
print('Full curvature Hessian, gauge correction and cofactor bound verified')
V=[s.Matrix(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
rot=[(I+v*v.T+s.sqrt(5)*J(v))/4 for v in V]
for R in rot:
 check(R.T*R-I)
 check(R.det()-1)
 check(R.cofactor_matrix()-R)
check(sum(rot,s.zeros(3))-2*I)
Q=s.Matrix.hstack(*[s.Matrix([s.sqrt(5),*v])/s.sqrt(8) for v in V])
check(Q*Q.T/4-s.diag(5,1,1,1)/8)
C=s.Matrix.hstack(*[flat(J(e)*(R-rot[3])/4) for R in rot[:3] for e in E])
det=C.det(method='domain-ge')
check(det+s.sqrt(5)/16384)
print('Four flat factors average to the midpoint. Relative determinant =',det)
# Unrestricted gauge shift produces zero load. Compare with two independent axis perturbations.
p,q=s.symbols('p q',real=True)
n=V[0]/s.sqrt(3)
dn=s.Matrix([p,q,-p-q])
x=(3*(n*dn.T+dn*n.T)+s.sqrt(15)*J(dn))/16
check((x+x.T)/2-s.Rational(3,16)*(n*dn.T+dn*n.T))
# Direct Hessian and moment differentiation in all 9 left-invariant variables, K=1.
B0=(D.cofactor_matrix()-2*D)
moment=-8*s.pi*tf(B0.T*B0)/15
result=moment.diff(t).subs(t,0)
check(result+16*s.pi*tf((Y+Y.T)/2)/5)
# The skew tangent cancels here, and the symmetric trace-free part has factor m/(m+10a).
a,m=s.symbols('a m',positive=True)
XX=m/(m+10*a)*(x+x.T)/2+(x-x.T)/2
equations=unvec(s.Matrix([s.diff(a*hess+m*norm(Y-2*x),y) for y in Y]))
check(equations.subs(dict(zip(Y,2*XX))))
out=result.subs(dict(zip(Y,2*XX)))[:2,:2]
obs=s.Matrix([(out[0,0]-out[1,1])/2,out[0,1]])
check(obs.jacobian([p,q]).det()-s.Rational(24,25)*s.pi**2*m**2/(m+10*a)**2)
print('Two relative tilts, direct minimization and two independent screen responses verified')
# Integrated fourth moments by isotropic contraction for arbitrary traceless load
T=tf(Y+Y.T)
G=s.Matrix(3,3,lambda i,j:sum(T[k1,k2]*(int(i==j)*int(k1==k2)+int(i==k1)*int(j==k2)+int(i==k2)*int(j==k1)) for k1,k2 in product(range(3),repeat=2)))
check(G/15-2*T/15)
u=s.symbols('u',positive=True)
on,off,up,down=s.symbols('on off up down',positive=True)
f=(on+t*up)/(on+off+t*(up-down))
p0=on/(on+off)
F=f+(p0-f)*s.exp(-(on+off+t*(up-down))*u)
check(F.diff(t).subs(t,0)-(1-s.exp(-(on+off)*u))*(off*up+on*down)/(on+off)**2)
check(F.diff(u)-(on+t*up)*(1-F)+(off-t*down)*F)
print('Spherical contraction and finite-time ER response verified')
