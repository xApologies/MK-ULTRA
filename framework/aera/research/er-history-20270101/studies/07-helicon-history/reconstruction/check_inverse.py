"""Exact classification at fixed observed signed bridge profile."""
import sympy as S
from itertools import product
x,y,u,h,a,U,g=S.symbols('x y u h beta U g',positive=True)
P=S.Matrix([[0,0,1],[1,0,0],[0,1,0]])
D=S.eye(3)-P.T
unit=S.ones(3,1)
def zero(e):
    if isinstance(e,S.MatrixBase):
        for q in e:zero(q)
    else:assert S.factor(e)==0,e
G=1-x-y*(1-a)
R=-2*(1-x)/x-y*(x*x-a)
A=x*x+2*(1-x)/(x*y)
zero(R.subs(a,A))
zero(G.subs(a,A)-(1-x)*(1+2/x-y*(1+x)))
L=D.T*S.diag(U,U*x*x,U)*D
for i,k in product((1,-1),repeat=2):
    v=S.Matrix([2,-1,-1])*i*g/3 if i!=k else S.Matrix([0,-1,1])*g*i
    zero(D*v-g*S.Matrix([i,-(i+k),k]))
    zero(sum(v))
    zero(L*v-(3*U if i!=k else (1+2*x*x)*U)*v)
    assert (P*v).row_join(P.T*v).rank()==2
    for old,now,nxt in product((1,-1),repeat=3):
        rhs=nxt*P*v+old*P.T*v
        if old==nxt:zero(rhs-(2-(2+nxt*now))*now*v)
        else:assert rhs.row_join(v).rank()==2
zero(1-(1+2*x*x)/3-2*(1-x*x)/3)
def H(n):return (-1)**(n%2)*P**(n%3)*S.Matrix([2,-1,-1])*h
def amp(n):return P**(n%3)*S.Matrix([1,x,1])*u
def diag(v):return S.diag(*v)
def sq(v):return diag(v)*v
def Q(n):return (sq(amp(n))/u**2-x*x*unit)/(1-x*x)
def K(n):return sq(amp(n))/(3*u**2)
def E(n):
    T=diag(K(n))*diag(D*H(n))*D*H(n+1)
    return sq(H(n+1)-H(n))/2+(T+P*T)/4
def C(n):return E(n-1)/(9*h*h)
for n in range(6):
    gap=D*H(n)
    zero(H(n+1)+H(n-1)-2*H(n)+D.T*diag(K(n))*gap)
    zero(amp(n+1)+amp(n-1)-2*amp(n)+diag(amp(n))*(G.subs(a,A)*sq(gap)/(9*h*h)+y*(sq(amp(n))/u**2-A*unit)))
    vel=(H(n+1)-H(n-1))/2
    F=diag(K(n))*diag(gap)*(vel+P.T*vel)/(18*h*h)
    zero(Q(n)-sq(gap)/(9*h*h))
    zero(Q(n)+12*F)
    zero(Q(n)+12*C(n)-S.Rational(8,3)*unit)
    zero(F-C(n)+S.Rational(8,36)*unit)
    zero(sq(amp(n+1))-sq(amp(n))+12*u*u*(1-x*x)*(C(n+1)-C(n)))
print('PASS complete gap and sign alternatives, D2 residuals, pointwise joint record and force-free bond')
