"""Direct symbolic and exact-arithmetic checks. Run with Python 3 + SymPy."""
from pathlib import Path
import sympy as s
import csv

def vec(A):
    return s.Matrix([A[i,j] for i in range(A.rows) for j in range(i,A.cols)])
def sym(n, prefix):
    q=s.symbols(prefix+"0:"+str(n*(n+1)//2))
    index={(i,j):k for k,(i,j) in enumerate((i,j) for i in range(n) for j in range(i,n))}
    return s.Matrix(n,n,lambda i,j:q[index[min(i,j),max(i,j)]])
def zero(x):
    for y in x if isinstance(x,s.MatrixBase) else [x]:
        assert s.factor(s.expand(y))==0, y
A=s.Symbol('A', nonzero=True, real=True)
X=sym(4,'w')
v=s.symbols('v:4',positive=True)
for B in [s.diag(*v),s.Matrix([[1,1,0,2],[3,0,1,0],[0,2,1,1],[1,0,-1,2]])]:
    assert B.det()!=0
    g=A*B*X*B.T
    D=vec(g).jacobian(vec(X))
    zero(D.det()-A**10*B.det()**5)
    zero(B.inv()*g*B.inv().T/A-X)
    # Paired observable invariance for a nondiagonal test on independent entries.
    if not B.is_diagonal():
        N=D.subs(A,-1)
        K=s.diag(*range(1,11))+s.ones(10)
        zero(N*(N.T*K*N).inv()*N.T-K.inv())
print("PASS  Sym4 determinant, inverse and paired inverse-Hessian transport")

l,alpha=s.symbols("l alpha",positive=True)
beta=s.Matrix(s.symbols("b:3"))
def pack(G):
    return s.Matrix([-l+(beta.T*G*beta)[0]]).col_join(G*beta).col_join(vec(G))
C=sym(3,"c")
# col order s, beta, C. Independent squared lapse l as intermediate.
b=s.Matrix([l,*beta,*vec(C)])
def at(B):
    return dict(zip(vec(C),vec(B)))
G=l*C.inv()
Dg=pack(G).jacobian(b)
# Chain rule d(l,beta,C)/d(s,beta,C) from log det C.
D0=s.eye(10)
D0[0,0]=-2*alpha*l/3
D0[0,4:]=l* s.Matrix([C.det()]).jacobian(vec(C))/(3*C.det())
for B in (s.diag(*v[:3]),s.Matrix([[4,1,2],[1,3,-1],[2,-1,5]])):
    assert B.is_positive_definite
    sub=at(B)
    J=Dg.subs(sub)*D0.subs(sub)
    zero(J.det(method="domain-ge")**2-(2*alpha*l**10/(3*B.det()**5))**2)
    H=G.subs(sub)
    zero(-pack(H)[0]+(H*beta).dot(H.inv()*H*beta)-l)
    zero(H.inv()*H*beta-beta)
    zero(l*H.inv()-B)
    zero(J.subs(alpha,0)[:,0])
print("PASS  Direct ten-component ER200 Jacobian including shift and density, two cone families")

x=s.symbols('x',positive=True)
N=(1-x)*s.eye(3)+x*s.ones(3)
D=((1+2*x)*s.eye(3)-x*s.ones(3))/((1-x)*(1+2*x))
zero(N*D-s.eye(3))
zero(D[0,0]-D[0,1]-D[0,2]-(1+3*x)/((1-x)*(1+2*x)))
u=s.symbols('q:6')
z=[s.sqrt(2)*A*u[j]*u[(j+1)%6] for j in range(6)]
zero(s.prod(z[::2])-s.prod(z[1::2]))
a,b=s.symbols('a b',positive=True)
zero((a**2+b**2-a*b)-(a+b)**2/4-3*(a-b)**2/4)
# Distinct source and observation times, including the actual phase samples.
with (Path(__file__).resolve().parent/'input'/'joint_history.csv').open(encoding='utf-8-sig') as f:
    rows=list(csv.DictReader(f))
r={(int(q["n"]),int(q["j"])):q for q in rows}
def R(n,j):return x if r[n,j]["bond_to_jplus1"]=='low' else s.Integer(1)
def angle(n,j):return s.pi*int(r[n,j]["Z_angle_mod6"])/3
def link(n,j):
    t=angle(n,j)+angle(n,(j+1)%6)
    return s.Matrix([s.cos(t),s.sin(t)])
def rot(q):
    return s.Matrix([[s.cos(q),-s.sin(q)],[s.sin(q),s.cos(q)]])
omega=-s.Rational(1,2)+s.I*s.sqrt(3)/2
def U(n,F):
    return sum(F(n,j)*omega**(int(r[n,j]["Z_angle_mod6"])%3) for j in range(6))
for n in range(18):
    harm=U(n,lambda n,j:R(n,j)**2)
    zero(harm+2*(1-x**2)*omega)
    zero(harm+12*(1-x**2)*U(n,lambda n,j:s.Integer(r[n,j]['C_in_units36'])/36))
    zero((1-x**2)*(7-x**2)/6+1-((3-x**2)/2)**2+harm*s.conjugate(harm)/48)
acc=s.zeros(2)
for n in range(17):
    J=s.zeros(2)
    for j in range(6):
        y=R(n,j)*R(n+1,j)
        zero(y-(1 if j%3==n%3 else x))
        J+=y*link(n+1,j)*link(n,j).T
    K=rot(2*(n+1)*s.pi/3)*J*rot(-2*n*s.pi/3)
    zero(K-K.T)
    zero(K.trace()-(2+4*x))
    zero(K.det()-(2+x)*3*x)
    zero((J.T*J).trace()-((2+x)**2+9*x**2))
    acc+=K
    if n%3==2:
        zero(acc-3*(1+2*x)*s.eye(2))
        acc=s.zeros(2)
print("PASS  Ring product, response mixing and bound algebra, 18 strength harmonics, 17 jumps and five complete averages")


# Unit tensor basis, one flat mode and the r19 normalization.
t,w,hbar,GN=s.symbols("t w hbar GN",positive=True)
basis=[s.diag(0,1,-1,0)/s.sqrt(2),s.zeros(4)]
basis[1][1,2]=basis[1][2,1]=1/s.sqrt(2)
for B in [s.eye(4),s.Matrix([[1,1,0,2],[3,0,1,0],[0,2,1,1],[1,0,-1,2]])]:
    patterns=[B.inv()*Z*B.inv().T/A for Z in basis]
    obs=s.Matrix(2,2,lambda i,j:(basis[i].T*(A*B*patterns[j]*B.T)).trace())
    zero(obs-s.eye(2))
    v=s.Matrix.hstack(*[vec(Y) for Y in patterns])
    assert v.rank()==2
    for E in basis:
        zero(E.trace())
        zero(E*s.Matrix([1,0,0,1]))
        zero(E[1:4,1:4]-(-(-E[1:4,1:4])+s.eye(3)*(-E[1:4,1:4]).trace()/3))
R=16*s.pi*GN*s.sin(w*t)/w
W=16*s.pi*GN*hbar*s.exp(-s.I*w*t)/w
zero(R.subs(t,0))
zero(R.diff(t).subs(t,0)-16*s.pi*GN)
zero(R.diff(t,2)+w*w*R)
zero(s.simplify((s.I*(W-W.conjugate())/(2*hbar)).expand(complex=True)-R))
print("PASS  TT orientation pair, bridge lift, oscillator normalization and retarded commutator")

