"""Exact modal comparisons, gap counterexample and full-step derivative identities."""
from csv import DictReader
from pathlib import Path
import sympy as S

if not __debug__:
    raise RuntimeError("Enable assertions")
path=Path(__file__).resolve().parents[1]/"input"/"joint_history.csv"
with path.open(newline="") as f:
    data={(int(r["j"]),int(r["n"])):r for r in DictReader(f)}
assert len(data)==108
x,h=S.symbols('x h', positive=True)
d=S.symbols('delta',real=True)
I=S.eye(6)
D=I-I[[1,2,3,4,5,0],:]
def field(n):
    return h*S.Matrix([int(data[j,n%18]['H_over_h']) for j in range(6)])
def weight(n,perturb=S.S.Zero):
    return S.diag(*(S.Rational(1,3)+perturb if data[j,n%18]['bond_to_jplus1']=='high' else x*x/3 for j in range(6)))
def L(n,perturb=S.S.Zero):
    return D.T*weight(n,perturb)*D
def q2(v):return v.dot(v)
def J(H,P):return q2(H)-H.dot(P)+q2(P)
def modal(A,B,K):return (q2(B-A)+B.dot(K*A))/2
def zero(a):assert S.expand(a)==0,a
for n in range(18):
    H=field(n); G=field(n-1); P=H-G; U=field(n+1)
    assert (L(n)*H-H).applyfunc(S.expand)==S.zeros(6,1)
    assert (H+P-L(n)*H-U).applyfunc(S.expand)==S.zeros(6,1)
    for a,b in zip(H,P):
        zero(a*a-a*b+b*b-3*h*h)
    assert J(H,P)==18*h*h
    zero(modal(G,H,L(n-1))-J(H,P)/2)
    zero(modal(H,U,L(n))-9*h*h)
    assert H==field(n+6) and H==-field(n+3)
print("PASS 18 cuts. J/2 = incoming StepInv = outgoing StepInv = 9h^2 on the saved orbit")

# Check each identity in univariate matrix entries and on the exact high-edge family.
a,b,k,old=S.symbols('a b k old',real=True)
def local(s,p):return s*s-s*p+p*p
Pnew=b-k*a
R=(1-k)*a
zero(local(a+Pnew,Pnew)-local(a,b)-(2*b-a)*R-R**2)
zero(local(a,b)-b**2-a*old*(a-b)-a*(1-old)*(a-b))
for n in range(18):
    H=field(n); G=field(n-1); P=H-G
    K=L(n,d)
    F=P-K*H
    U=H+F
    assert (K*H-(1+3*d)*H).applyfunc(S.expand)==S.zeros(6,1)
    zero(J(U,F)-J(H,P)-108*h*h*d*d)
    zero(modal(H,U,K)-modal(G,H,L(n-1))-9*h*h*d)
    zero(J(U,F)/2-modal(H,U,K)-U.dot((I-K)*H)/2)
print("PASS simultaneous high-link perturbation at every phase. Delta J=108h^2 delta^2, Delta StepInv=9h^2 delta")

# A site attaining the peak at the next step overshoots on one sign of delta.
# The other sign also produces an increase in J, independently of the StepInv sign.
H=field(0); P=H-field(-1); U=H+P-L(0,d)*H
zero(U[1]+2*h-3*h*d)
assert S.expand(U[1].subs(d,-x)+2*h)==-3*h*x
print("PASS arbitrarily small negative high-link changes exceed the previous fixed 2h cutoff on the next field step")

# The one-step map on (present, previous) has determinant one for any force derivative.
# Blocks factor as a shear and an orientation-preserving exchange.
a,b,c,d=S.symbols('a b c d')
B=S.Matrix([[a,b],[c,d]])
I2=S.eye(2); O=S.zeros(2)
M=B.row_join(-I2).col_join(I2.row_join(O))
assert M==I2.row_join(B).col_join(O.row_join(I2))*O.row_join(-I2).col_join(I2.row_join(O))
assert M.det()==1
print("PASS two-slice volume-preserving factorization. The gap and Lyapunov results in persistence.md are conditional analytic arguments")
# Directional second derivatives of the five-factor Persistence product.
w=S.symbols('w')
factors=[S.Function('f'+str(i))(w) for i in range(5)]
p=S.prod(factors)
g=sum(z.diff(w)/z for z in factors)
assert S.cancel(p.diff(w,2)-p*(g.diff(w)+g*g))==0
for count in (1,2):
    inactive={z:0 for z in factors[:count]}
    inactive.update({z.diff(w):0 for z in factors[:count]})
    inactive.update({z.diff(w,2):z.diff(w,2) for z in factors[:count]})
    target=S.prod(factors[1:])*factors[0].diff(w,2) if count==1 else 0
    zero(p.diff(w,2).xreplace(inactive)-target)
print("PASS directional Hessian of five-factor Persistence with active, one-zero and two-zero depths")
