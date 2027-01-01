"""Derive the signed delay from the complete tangent evolution on all six edges."""
from pathlib import Path
import csv
import sympy as m
if not __debug__: raise RuntimeError("Use Python with assertions enabled")
def eq(A,B):
    diff=A-B
    for u in (list(diff) if isinstance(diff,m.MatrixBase) else [diff]):
        assert m.cancel(u)==0,u
rows=Path(__file__).resolve().parents[1]/'input'/'joint_history.csv'
with rows.open() as f:
    data={(int(i['n']),int(i['j'])):i for i in csv.DictReader(f)}
x,y,b,z=m.symbols('x y b z',positive=True)
s=x**3*y
beta=x*x+2*(1-x)/(x*y)
bc=(1-x)*(1+2/x-y*(1+x))
a=1+x-2*y
c=2*(1-s)/x
D=m.eye(6)-m.eye(6)[[1,2,3,4,5,0],:]
E=m.eye(6)
def F(n):return m.Matrix([int(data[n%18,j]['H_over_h']) for j in range(6)])
def R(n):return m.Matrix([x if data[n%18,j]['bond_to_jplus1']=='low' else 1 for j in range(6)])
def T(n):return m.diag(*(D*F(n)/3))*D
def B(n):return 2*E-D.T*m.diag(*[u**2/3 for u in R(n)])*D
def A(n):return m.diag(*[c if u==x else a for u in R(n)])
def L(j):return D[j,:].T*D[j,:]+D[(j+3)%6,:].T*D[(j+3)%6,:]
for n in range(18):
    f,r=F(n),R(n)
    eq(F(n+1)+F(n-1),B(n)*f)
    for j,(g,u) in enumerate(zip(D*f,r)):
        eq(2+y*beta-3*y*u**2-bc*g*g/9,A(n)[j,j])
        eq(u*g,g)
    eq(T(n+1).T*T(n),L(n%3))
    eq(T(n+1).T*A(n)*T(n-1),-c*L((n+1)%3))
    eq((L(n%3)).trace(),4)
print('PASS orbit and bridge derivative at every phase, both delay matrices and trace')
# Fundamental matrices for the eliminated memory, checking independent two-slice starts.
for k in [-1,0,1]:
    I=E
    G={k:m.zeros(6), k+1:I}
    for n in range(k+1,k+4):
        G[n+1]=A(n)*G[n]-G[n-1]
    eq(G[k+2],A(k+1))
    eq(G[k+3],A(k+2)*A(k+1)-I)
    h={k-1:m.zeros(6),k:I}
    r={k-1:m.zeros(6),k:m.zeros(6)}
    for n in range(k,k+3):
        h[n+1]=B(n)*h[n]-h[n-1]-z*T(n).T*r[n]
        r[n+1]=A(n)*r[n]-r[n-1]-z*T(n)*h[n]
    eq(h[k+1],B(k))
    eq(h[k+2]-B(k+1)*h[k+1]+I,z**2*L(k%3))
    eq(h[k+3]-B(k+2)*h[k+2]+h[k+1],z**2*(L((k+1)%3)*B(k)-c*L((k+2)%3)))
    if k==-1:
        v=m.Matrix([0,1,-1]*2)
        f={n:h[n]*v for n in h}
        eq(1+3*f[0][0],x**2)
        Z=(f[1]-B(0)*f[0]+v)[2]
        Y=(f[2]-B(1)*f[1]+f[0])[2]
        eq(Z,-z**2)
        eq(Y,2*z**2*c)
        eq(1+x*Y/(4*Z),s)
        eq(-3*Z.subs(z**2,4*b/3)/4,b)
print('PASS full field impulse operators at three phases and single crossing-plane test')
# Independently differentiate dimensionless nonlinear D2 at the recorded states.
u=m.Matrix(m.symbols('u0:6'))
v=m.Matrix(m.symbols('v0:6'))
p=m.Matrix(m.symbols('p0:6'))
q=m.Matrix(m.symbols('q0:6'))
j=m.symbols('j',real=True)
for n in range(3):
    f=F(n)+j*u
    r=R(n)+j*z*v/2
    f_new=2*f-F(n-1)-j*p-D.T*m.diag(*[t*t/3 for t in r])*D*f
    r_new=2*r-R(n-1)-j*z*q/2-m.Matrix([t*(y*(t*t-beta)+b*g*g/9) for t,g in zip(r,D*f)])
    eq(f_new.diff(j).subs(j,0),B(n)*u-p-z*T(n).T*v)
    # b = 3 z^2/4 in the mixed derivative. Compare before specializing the diagonal.
    diag=m.diag(*[2+y*beta-3*y*t*t-b*g*g/9 for t,g in zip(R(n),D*F(n))])
    eq(((r_new.diff(j).subs(j,0)*2/z)-diag*v+q).subs(b,3*z*z/4),-z*T(n)*u)
    eq(diag.subs(b,bc),A(n))
print('PASS direct differentiation of the two coupled equations including normalization')

