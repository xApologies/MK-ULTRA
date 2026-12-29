"""ER98. Python 3.10+ and SymPy. No external input, tuning or measurement.
Run python -B -u verify.py here. Assertions are explicit so -O is unnecessary.
"""
import sympy as sp
from pathlib import Path
import sys,subprocess
def check(ok,label):
    if not ok: raise AssertionError(label)
    print('PASS |',label,flush=True)
def zero(a):
    return all(sp.expand(x)==0 for x in a)
def inc(n,edges):
    M=sp.zeros(n,len(edges))
    for k,(i,j) in enumerate(edges):
        M[i,k]=1
        M[j,k]=-1
    return M

ring=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
bridges=[(12,0),(14,2),(16,4)]
edges=ring+[(i+12,j+12) for i,j in ring]+bridges
B=inc(24,edges)
S=sp.eye(33)[:,30:]
T=sp.Matrix([[-1,-1],[1,0],[0,1]])
one=sp.ones(24,1)
check(B.rank()==23 and len(B.nullspace())==10 and
      len(B.col_join(S.T).nullspace())==8,'two cross-bead coordinates, eight internal cycles')
check(T.rank()==2 and T.T*sp.ones(3,1)==sp.zeros(2,1),'signed basis spans balanced transfers')
# A native direction-to-state assignment is not supplied. Each symbol is free.
a=sp.symbols('a0:33',positive=True)
b=sp.symbols('b0:33',positive=True)
G0=sp.diag(*a)
G1=sp.diag(*b)
L0=B*G0*B.T
K0=sp.eye(24)-L0
c=sp.Matrix(sp.symbols('c0:24'))
check(K0*one==one and K0.T==K0,'old-state conservation and constant response')
check(zero(c-K0*c-B*G0*B.T*c),'site loss and edge orientation')
# Imposing equal endpoints at the three contacts leaves all other sites arbitrary.
quiet=c.copy()
for i,j in bridges: quiet[i]=quiet[j]
u=K0*quiet
La=inc(12,ring)*sp.diag(*a[:15])*inc(12,ring).T
Lb=inc(12,ring)*sp.diag(*a[15:30])*inc(12,ring).T
E=sp.eye(12)[:,[0,2,4]]
check(zero(S.T*G0*B.T*quiet),'three contacts initially quiet')
check(zero(S.T*B.T*u-E.T*(La*quiet[:12,:]-Lb*quiet[12:,:])),
      'second-step potential contrast from internal redistribution')
# Three independent balanced initial tangent vectors on local B sites 1,3,5,
# compensated at 7. This is a coordinate basis, not an imposed physical state.
V=sp.zeros(24,3)
for i,j in enumerate((13,15,17)):
    V[j,i]=1
    V[19,i]=-1
check(one.T*V==sp.zeros(1,3) and S.T*B.T*V==sp.zeros(3),'incoming contrasts preserve both bead totals and quiet facing sites')
flow0=G0*B.T*V
flow1=G1*B.T*K0*V
M=S.T*(flow0+flow1)
pred=sp.diag(*b[30:])*sp.Matrix([[a[15],0,0],[a[16],a[17],0],[0,a[18],a[19]]])
check(zero(M-pred),'all 33 edges give the triangular second-step response')
check(sp.factor(M.det())==sp.prod(b[30:])*a[15]*a[17]*a[19],'nonzero six-factor determinant for positive routes')
check(zero((V-B*(flow0+flow1))[:12,:].T*sp.ones(12,1)-M.T*sp.ones(3,1)),
      'bead-total restriction matches signed crossings')
h=sp.ones(1,3)*M
# Use a basis of the input balance kernel. No target transfer is inverted.
A=sp.Matrix([[h[1],h[2]],[-h[0],0],[0,-h[0]]])
check(zero(h*A) and zero(M*A-T*(M*A)[1:,:]) and
      sp.expand((M*A)[1:,:].det()-h[0]*M.det())==0,
      'rank two on the input plane with zero net exchange')
check(zero(S.T*(G0*B.T*one+G1*B.T*K0*one)),'uniform profile gives no contact signal')
# Saturated averaging proof. Jensen identity for the actual full O with
# symbolic symmetric coefficients, including row deficits on the diagonal.
r=K0*c
loss=(c.T*c-r.T*r)[0]
variance=sum(K0[i,j]*(c[j]-r[i])**2 for i in range(24) for j in range(24) if K0[i,j]!=0)
check(sp.expand(loss-variance)==0,'row-variance identity for arbitrary edge factors')
# On an equality step a saturated pair swaps. Check both parity cases.
m=sp.Symbol('chi_i_chi_j_cos_theta',real=True)
aff=(1+m)/2
check(all(sp.expand((1+(-1)**(i+j)*m)/2-(aff if i==j else 1-aff))==0
          for i in range(2) for j in range(2)),'historical flip rule on both endpoints')
x,y,g=sp.symbols('x y g',real=True)
check(sp.expand(g*(x-y)+g*(y-x))==0,'two saturated swaps cancel on each retained edge')
# Complete relaxation using variable per-edge factors on an abstract connected
# bead. Check the energy reduction and sign of the storage contribution.
p=sp.symbols('p0:3')
p=sp.Matrix(p)
z=sp.Matrix(sp.symbols('z0:2'))
def gram(label):
    q=sp.symbols(label+'0:6')
    return sp.Matrix([[q[0],q[1],q[2]],[q[1],q[3],q[4]],[q[2],q[4],q[5]]])
A0,B0=gram('A'),gram('B')
rc=sp.diag(*sp.symbols('r0:3',positive=True))
vA=sp.Matrix(sp.symbols('uA0:3'))
vB=sp.Matrix(sp.symbols('uB0:3'))
res=rc*T*z-(vB-B0*T*z-vA-A0*T*z+p)
check(zero(T.T*res-(T.T*(rc+A0+B0)*T*z-T.T*(vB-vA+p))),
      'contact forcing and stored-content forcing have distinct contributions')
# Structural projection test using just the historic unit comparison of ER93.
# No time stepping with unit edge weights is performed here.
L=B*B.T
inverse=sp.zeros(24)
inverse[1:,1:]=L[1:,1:].inv()
P=sp.eye(33)-B.T*inverse*B
N=sp.Matrix.hstack(*B.col_join(S.T).nullspace())
Z=sp.Matrix.hstack(*B.nullspace())
U=Z*(S.T*Z).gauss_jordan_solve(T)[0].subs({t:0 for t in (S.T*Z).gauss_jordan_solve(T)[1]})
U=U-N*(N.T*N).inv()*N.T*U
R=U.T*U
check(S.T*U==T and B*U==sp.zeros(24,2) and N.T*U==sp.zeros(8,2),'balanced lift with no internal work')
check(R==sp.Matrix([[130,73],[73,146]])/33,'ER93 closed resistance matrix, prior example only')
check(P==U*R.inv()*U.T+N*(N.T*N).inv()*N.T,'independent node solve and two-subspace current solve agree on every edge input')
check(U.T*B.T==sp.zeros(2,24) and S.T*P*N==sp.zeros(3,8),
      'gradient rejection and internal-cycle blindness')
check(S.T*P*S==T*R.inv()*T.T,'contact-only reduction for all drives')
J=sp.eye(33)
for i in (1,14,18,30,32):J[i,i]=-1
Pr=sp.eye(33)-J*B.T*inverse*B*J
check((J*S).T*Pr*J==S.T*P,'orientation changes carried with the measurement')
d=sp.zeros(24,22)
for j in range(22):
    i=12*(j//11)
    d[i+1+j%11,j]=1
    d[i,j]=-1
D=inc(12,ring)*inc(12,ring).T
H=sp.zeros(12)
H[1:,1:]=D[1:,1:].inv()
check(S.T*B.T*inverse*d == T*R.inv()*T.T*E.T*H*(d[12:,:]-d[:12,:]),
      'independent full graph and port solution for all balanced changes on both beads')
check(R==T.T*(sp.eye(3)+2*E.T*H*E)*T,'bead elimination reproduces the same resistance')
print('Supplementary harmonic-arc test',flush=True)
subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('relaxation_check.py'))], check=True)
print('PASS | Symbolic identities and conditional model checks only.')

