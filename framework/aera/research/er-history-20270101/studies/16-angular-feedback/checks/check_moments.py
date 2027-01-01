"""Integrate the r19 load exactly over the screen and the sphere."""
import sympy as S
from itertools import product
from math import prod
if not __debug__: raise RuntimeError('Enable assertions')
x,y,z=S.symbols('x y z',real=True)
def avg(expr,d):
    coords=(x,y,z)[:d]
    if d==2:expr=expr.subs(z,0)
    out=0
    for powers,coef in S.Poly(expr,*coords).terms():
        if any(n%2 for n in powers): continue
        out+=coef*prod(S.factorial2(n-1) for n in powers)/S.Integer(prod(range(d,d+sum(powers),2)))
    return S.expand(out)
def ok(v): assert S.expand(v)==0,v
v=S.Matrix([x,y,z])
a,b,c,d,e,h,mu=S.symbols('a b c d e h mu',real=True)
Q=S.Matrix([[a,c,d],[c,b,e],[d,e,h]])
L=Q.trace()-v.dot(Q*v)
ok(avg(L,3)-S.Rational(2,3)*Q.trace())
for i,j in product(range(3),repeat=2):
    ok(avg(L*(v[i]*v[j]-S.Integer(i==j)/3),3)+S.Rational(2,15)*(Q-S.eye(3)*Q.trace()/3)[i,j])
T=Q.subs(h,-a-b)
f=mu+v.dot(T*v)
screen=T[:2,:2]-S.eye(2)*(a+b)/2
ok(avg(f*f,3)-mu**2-S.Rational(2,15)*(T*T).trace())
ok(avg(f*f,2)-(mu+(a+b)/2)**2-(screen*screen).trace()/4)
p=f.subs({b:-a,d:0,e:0})
ok(avg(p*p,3)-mu**2-S.Rational(4,15)*(a*a+c*c))
ok(avg(p*p,2)-mu**2-(a*a+c*c)/2)
print('PASS inverse load moments, full-sphere and screen averages, including transverse 8/15 normalization')
C=S.Matrix([[2,0],[-1,S.sqrt(3)],[-1,-S.sqrt(3)]])/S.sqrt(2)
J=C.T*S.diag(a,b,c)*C/3
ok(J.det()-(a*b+b*c+c*a)/3)
X=S.ones(3,1).row_join(C)
ok((X.T*S.diag(a,b,c)*X/3).det()-a*b*c)
zeta=C*S.Matrix([a,b])
ok(sum(t**3 for t in zeta)/3-(a**3-3*a*b**2)/S.sqrt(2))
assert S.simplify(S.diff(x/(x+y),x,3)-6*y/(x+y)**4)==0
print('PASS slope determinant, scalar plus pair, and cubic angular bias after nonlinear activation')
