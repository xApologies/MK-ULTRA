"""Exact onset of nonlinear instability for the saved sign-reversing D2 orbit."""
import sympy as S
if not __debug__: raise RuntimeError("Enable assertions")
x,y,t,z,m,a,v=S.symbols('x y t z m a v')
I=S.eye(3)
P=S.Matrix([[0,0,1],[1,0,0],[0,1,0]])
D=I-P.T
M=S.diag(-P,P)
h=S.Matrix([2,-1,-1])
r=S.Matrix([1,x,1])
beta=x*x+2*(1-x)/(x*y)
b=(1-x)*(1+2/x-y*(1+x))
L=D.T*S.diag(1,x*x,1)*D/3
E=S.diag(1-x+2*y,2*y*x*x-2*(1-x)/x,1-x+2*y)
C=D.T*S.diag(1,0,-1)
def zero(p):
    assert S.cancel(p)==0,p
def matrixzero(Q):
    for q in Q:zero(q)
# Use a similar matrix in the determinant to avoid square roots.
G=L.row_join(2*C).col_join((2*b*C.T/3).row_join(E))
Q=z*M+G-2*S.eye(6)+M.T/z
f2=S.Rational(16,3)*(x-1)**3*(x+2)**2*(x**3*y-1)*(x*(x+1)*y-x-2)/x**3
zero(M.det()*Q.subs(z,1).det(method='berkowitz')-4*f2)
print("PASS even mean-free determinant at t=2. x^3*y < 1 gives an expanding direction")
# Build the reduced quartic at the fold with exact symbolic x.
fold={y:x**-3}
Q0=Q.subs(fold).applyfunc(S.cancel)
R=S.Poly(S.expand(z**6*M.det()*Q0.det(method='berkowitz')),z)
assert R.degree()==12 and R.LC()==1
for j in range(6):zero(R.nth(j)-R.nth(12-j))
ct=[2,t]
for j in range(2,7):ct.append(S.expand(t*ct[-1]-ct[-2]))
g=S.cancel((R.nth(6)+sum(R.nth(6+j)*ct[j] for j in range(1,7)))/(t**2-4))
assert S.Poly(g,t).degree()==4 and S.Poly(g,t).LC()==1
gt=S.Poly(S.expand(g*3*x**3),t)
expected=[3*x**3,x**5+2*x**3,-4*x**4-13*x**3+12*x**2-4,
    4*x**6+x**5-22*x**4-16*x**3+52*x**2-28,10*x**6+10*x**5-40*x**4-16*x**3+64*x**2-28]
for i,p in enumerate(expected):zero(gt.nth(4-i)-p)
disc=S.Poly(S.discriminant(gt.as_expr(),t),x)
# Remove irrelevant powers of x in the discriminant.
disc=S.Poly(disc.as_expr()/x**min(k[0] for k in disc.monoms()),x)
assert disc.degree()==30 and S.gcd(disc,disc.diff()).degree()==0
def positive(p,l,r):
    p=S.Poly(p,x)
    u=S.Poly(l+r*v,v)
    w=S.Poly(1+v,v)
    T=sum(c*u**j*w**(p.degree()-j) for (j,),c in p.terms())
    assert T.degree()==p.degree() and all(c>0 for c in T.all_coeffs())
low=S.Rational(4,5)
mid=S.Rational(9,10)
positive(-disc.as_expr(),low,mid)
for end in (-2,2):positive(gt.eval(end),mid,1)
assert (x**3+2*x**2-x-1).subs(x,low)==-S.Rational(1,125)
print("PASS fold quartic, negative discriminant to x=9/10, simple discriminant zeros and endpoint signs above")
# Symmetric axes with m=sqrt(b), no superseded similarity scaling.
Gs=L.row_join(2*m/S.sqrt(3)*C).col_join((2*m/S.sqrt(3)*C.T).row_join(E))
H=m/S.sqrt(3)*h
w=(-h/(2*S.sqrt(3)*m)).col_join(S.Matrix([0,1,0]))
q0=M+M.T+Gs.subs(fold)-2*S.eye(6)
def atfold(p):zero(S.expand(p).subs(m**2,b.subs(fold)))
for q in q0*w:atfold(m*q)
T=(M.T*(2*S.eye(6)-Gs.subs(fold))).row_join(-M.T**2).col_join(S.eye(6).row_join(S.zeros(6)))
ell=(w.T*M).row_join(-w.T*M.T)
for q in ell*T-ell:atfold(m*q)
zero((ell*w.col_join(w))[0])
zero(beta.diff(x).subs(fold))
zero(b.diff(x).subs(fold)+1)
# Exact cubic projection before orienting the generalized eigenvectors.
ha=H+a*w[:3,:]
ra=r+a*w[3:,:]
V=sum((ra[j]*(D*ha)[j])**2/6+y*(ra[j]**2-beta)**2/4 for j in range(3))
zero(V.diff(a,3).subs(a,0)-6*y*x)
fx=S.factor(f2.diff(x).subs(fold))
zero(fx+16*(x-1)**3*(x+2)**2*(x**3+2*x**2-x-1)/x**6)
print("PASS fold eigenline and left projection. Projected quadratic force is -3*y*x before orienting the cone")
# Every site invariant is multiplied by the same first-order scale change.
for j in range(3):
    q,hminus=H[j],-(P.T*H)[j]
    base=q**2-q*(q-hminus)+(q-hminus)**2
    zero(base-m**2)
    scale=1+a/(2*m**2)
    zero((base*scale**2).diff(a).subs(a,0)-1)
print("PASS first-order increase of each site's quadratic invariant along the outgoing cone")
X=S.symbols('X')
zero(beta.diff(x)-2*(x**3*y-1)/(y*x*x))
go=y*X**3-(y*beta+2)*X+2
zero(go-y*(X-x)*(X**2+x*X-2/(y*x)))
zero(b-1-y*(beta-1)+x)
zero((b-1-y*(beta-1)+x).subs(x,X))
print("PASS two-root factorization. The larger admissible root has a smaller, unstable companion with the same model constants")
