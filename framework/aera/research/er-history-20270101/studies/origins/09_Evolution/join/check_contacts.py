"""Four-axis comparison and paired-contact directional tests."""
import sympy as s
from itertools import combinations
I=s.eye(3)
N=s.Matrix([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/s.sqrt(3)
Z=s.zeros(4)
e=s.ones(4,1)
def assert_zero(A):
 assert all(s.simplify(v)==0 for v in A) if isinstance(A,s.MatrixBase) else s.simplify(A)==0,A
def L(A):return s.diag(*(A*e))-A
assert_zero(N*N.T-4*I/3)
assert_zero(N*e)
A=(s.ones(4)+N.T*N)/2-s.eye(4)
assert_zero(A-(s.ones(4)-s.eye(4))/3)
assert_zero(L(A)-(4*s.eye(4)-s.ones(4))/3)
edges=list(combinations(range(4),2))
dH=[];dA=[]
for j in range(4):
 for ax in I.columnspace():
  dN=s.zeros(3,4)
  dN[:,j]=ax.cross(N[:,j])
  D=(N.T*dN+dN.T*N)/2
  M=3*(dN*N.T+N*dN.T)/16
  assert_zero(M-9*N*D*N.T/32)
  assert_zero(s.trace(M))
  assert_zero(sum(D))
  dA.append(s.Matrix([D[i,k] for i,k in edges]))
  dH.append(M.reshape(9,1))
T,U=[s.Matrix.hstack(*a) for a in (dA,dH)]
assert T.rank()==U.rank()==T.col_join(U).rank()==5
print('Every tested contact and tensor derivative agrees. Joint rank 5, including all tilts.')
d,k=s.symbols('Delta kappa',positive=True)
v=s.Matrix([d,0,0,0])
S=s.Matrix([sum(A[i,j]*abs(v[i]-v[j]) for j in range(4)) for i in range(4)])
assert_zero(S-s.Matrix([d,d/3,d/3,d/3]))
assert_zero(k*L(A)*v-k*s.Matrix([d,-d/3,-d/3,-d/3]))
F=s.diag(-1,1,1,1)
Ap=(s.ones(4)+F*N.T*N*F)/2-s.eye(4)
assert_zero(sum(Ap-A)-2)
print('Single sign event changes three contacts, with conserved continuity and nonzero sum of affinity changes.')
on,off,x,rate,der,u=s.symbols('on off x rate der u',positive=True)
p=on/(on+off)+(s.Rational(1,2)-on/(on+off))*s.exp(-(on+off)*u)
q=(on-off)/(on+off)*(1-s.exp(-(on+off)*u))
assert_zero(2*p-1-q)
assert_zero(q.diff(u)-on*(1-q)+off*(1+q))
assert_zero(q.subs({on:rate+der*x,off:rate-der*x}).diff(x).subs(x,0)-der*(1-s.exp(-2*rate*u))/rate)
psi=s.symbols('psi',real=True)
plus,cross=s.symbols('plus cross')
t=plus*s.cos(2*psi)+cross*s.sin(2*psi)
assert_zero(t+t.subs(psi,psi+s.pi/2))
assert_zero(t.subs(psi,0)-plus)
assert_zero(t.subs(psi,s.pi/4)-cross)
print('Orthogonal contact scores, screen recovery and finite-time exchange verified.')
