"""Moving comparison. Symbolic identities only. No root fit or tolerance."""
import sympy as s
import csv
from pathlib import Path
if not __debug__:raise RuntimeError('Use assertions')
def eq(a,b=0):
    w=a-b
    if isinstance(w,s.MatrixBase):
        for v in w:eq(v)
    else:assert s.simplify(s.expand(w))==0,s.factor(w)
x,y,t,z=s.symbols('x y t z', nonzero=True, real=True)
P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
e=s.Matrix([2,-1,-1]);f=s.Matrix([0,1,-1])
D=s.eye(3)-P.T
L=D.T*s.diag(1,x**2,1)*D/3
d=(1+2*x**2)/3
eq(L*e,e);eq(L*f,d*f)
B=(e/s.sqrt(6)).row_join(f/s.sqrt(2))
M=s.Matrix([[1,s.sqrt(3)],[-s.sqrt(3),1]])/2
eq(B.T*(-P)*B,M)
eq(B.T*L*B,s.diag(1,d))
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open(newline='') as fp:
    rows={(int(r['n']),int(r['j'])):r for r in csv.DictReader(fp)}
assert len(rows)==108
for n in range(18):
    v=(-P)**n*e
    for j in range(6):
        r=rows[n,j]
        assert int(r['H_over_h'])==v[j%3]
        assert int(r['Q'])==int((j-n)%3!=1)
    eq(P**n*L*P**(-n)*v,v)
    eq((-P)**(n+1)*e+(-P)**(n-1)*e,v)
# Fundamental phase in the two-dimensional mean-free plane.
a=s.symbols('d',real=True)
Q=z*M+M.T/z+s.diag(1,a)-2*s.eye(2)
eq(Q.det(),((t-2)*(a+2*t+1)/2).subs(t,z+1/z))
eq(Q.subs(z,1),s.diag(0,a-1))
v=-(1+a)/2
eq(3*(4-v*v)/(2-v)**2,3*(3-a)/(5+a))
eq(3*(3-a)/(5+a)-1,4*(1-a)/(5+a))
print('PASS recorded orbit and moving-plane determinant. Mean-square row excess 4(1-d)/(5+d) is strictly positive for 0<x<1.')
# Coupled D2 tangent. Scale edge coordinates by sqrt(I). Verify the Hessian
# substitutions directly from the orbital equations in dimensionless units.
b=(1-x)*(1+2/x-y*(1+x))
beta=x*x+2*(1-x)/(x*y)
A=1-x+2*y;C=2*y*x*x-2*(1-x)/x
eq(b+y*(3-beta),A);eq(y*(3*x*x-beta),C)
g,m=s.symbols('g m',real=True,nonzero=True)
r=2*(1+2/x-y*(1+x))/(1+x)
eq((4*b/3)/(1-d),r)
K=g*D.T*s.diag(1,0,-1)
eq(K*s.Matrix([-m,0,m]),g*m*f)
eq(K.T*e,s.Matrix([3*g,0,3*g]));eq(K.T*f,s.Matrix([-g,0,g]))
# Ratio r=g/m with m=(1-d)/g. Constant Fourier component.
eq(3-A-r,(x-1)*(x+2)**2/(x*(x+1)))
eq(C-2,2*(x**3*y-1)/x)
# Nonconstant cube root. Set coefficient of f to one by linearity.
w=(-1+s.I*s.sqrt(3))/2
delta=w-w**2
v=delta*e/3+f
eq(P*v,w*v)
eq((w*P+w**2*P.T)*v,-v)
l=(m+2*g)*delta
h=s.Matrix([-m,l,m])
R=(w*P+w**2*P.T+s.diag(A-2,C-2,A-2))*h+K.T*v
eq(R[0],(3-A)*m+2*g);eq(R[2],-R[0])
eq(R[1],delta*((C-2)*(m+2*g)-m))
Y=(x+2)*(x**2+x+4)/(6*x*(x+1))
eq(3-A+2*r,6*(Y-y))
H=2*x**6+7*x**5+15*x**4+16*x**3-7*x**2-45*x-24
eq(((C-2)*(1+2*r)-1).subs(y,Y),(1-x)*(x+2)*H/(9*x*x*(1+x)**2))
assert sum(s.Poly(H,x).all_coeffs()[:4])==40
print('PASS coupled tangent. For 0<x<1 and nonzero wave, no nonconstant rotating harmonic qualifies. Constant component requires x^3*y=1 and is at most one real direction.')
