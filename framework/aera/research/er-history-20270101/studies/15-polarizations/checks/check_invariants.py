"""Polynomial checks in a left-invariant test family, plus activation constraints."""
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
k,u,v,w,a,b,d,e,t,r=s.symbols('k u v w a b d e t r',real=True)
I=s.eye(3)
P=s.diag(1,1,0)
T=s.Matrix([[u,v,0],[v,-u,0],[0,0,0]])
m=k*I+T
R=u**2+v**2
B=m.cofactor_matrix()-m
beta=k*(k-1)
def eq(M):
    entries=list(M) if isinstance(M,s.MatrixBase) else [M]
    assert all(s.cancel(x)==0 for x in entries)
def tt(Q):return P*Q*P-(P*Q).trace()*P/2
def cs(A):return 2*A.det()-(A.T*A).trace()
eq(B-beta*I+(k+1)*T+R*(I-P))
eq(tt(B.T*B)+2*beta*(k+1)*T)
eq(cs(m)-cs(k*I)+2*(k+1)*R)
eq((B.T*B).trace()-3*beta**2-2*(3*k+1)*R-R**2)
print('PASS exact homogeneous connection, trace-free response, invariant and scalar load.')
# Diagonal eigenvalues cover every symmetric perturbation by simultaneous rotation.
X=s.diag(u,v,-u-v)
m=(k+t**2*w)*I+t*X
L=m.cofactor_matrix()-m
C=(X*X).trace()
dc=s.expand(cs(m)).coeff(t,2)
dq=s.expand((L.T*L).trace()).coeff(t,2)
eq(dc-6*beta*w+(k+1)*C)
eq(dq-6*beta*(2*k-1)*w-(3*k+1)*C)
eq(dq.subs(w,(k+1)*C/(6*beta))-2*k*(k+2)*C)
print('PASS fixed CS second variation. Strict load rise for 0<k<1 and nonzero traceless perturbation.')
# Two-state equilibrium probabilities and angular rank.
on,off=s.symbols('on off',positive=True)
pon,poff=s.symbols('pon poff')
p=on/(on+off)
eq(s.diff(p,on)*pon+s.diff(p,off)*poff-(off*pon-on*poff)/(on+off)**2)
def angular(x,y):return s.Matrix([[x*x-y*y,2*x*y]])
A=angular(a,b).col_join(angular(d,e))
eq(A.det()-2*(a*d+b*e)*(a*e-b*d))
rows=s.Matrix([[1,0],[-s.Rational(1,2),s.sqrt(3)/2],[-s.Rational(1,2),-s.sqrt(3)/2]])
eq(rows.T*rows-3*s.eye(2)/2)
print('PASS conditional activation derivative, two-direction determinant and three-angle Gram matrix.')
