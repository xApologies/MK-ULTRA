"""Exact identities for field-only recovery after one unknown weak-edge reduction."""
import sympy as sp

if not __debug__:
    raise RuntimeError('Enable assertions')

x, y, a, q, v, w, p, d = sp.symbols('x y a q v w p d', real=True)
S = x**3*y
b = (1-x)*(1+2/x-y*(1+x))
beta = x*x+2*(1-x)/(x*y)
K = 2+y*beta
D = sp.eye(6)-sp.eye(6)[[1,2,3,4,5,0],:]
e = sp.eye(6)[:,1]
pair = sp.Matrix([0,1,-1,0,0,0])

def equal(lhs,rhs):
    diff = lhs-rhs
    for expr in list(diff) if isinstance(diff,sp.MatrixBase) else [diff]:
        assert sp.cancel(expr)==0,expr

def field(F,Fm,R):
    return 2*F-Fm-D.T*sp.diag(*(r**2 for r in R))*D*F/3

def bridge(F,R,Rm):
    return sp.Matrix([(K-b*g*g/9-y*r*r)*r-z for r,z,g in zip(R,Rm,D*F)])

equal(K*x,2+S)
equal(K-b,1+x+y)
Fm=sp.Matrix([1,1,-2]*2)
F0=sp.Matrix([2,-1,-1]*2)
Rm=sp.Matrix([x,1,1]*2)
R0=sp.Matrix([1,x,1]*2)
F1=sp.Matrix([1,-2,1]*2)
F2=sp.Matrix([-1,-1,2]*2)
F3=-F0
F4=-F1
R1=sp.Matrix([1,1,x]*2)
R2=Rm
R3=R0
for F,Fprev,R,Rprev,Fn,Rn in [(F0,Fm,R0,Rm,F1,R1),(F1,F0,R1,R0,F2,R2),(F2,F1,R2,R1,F3,R3),(F3,F2,R3,R2,F4,R1)]:
    equal(field(F,Fprev,R),Fn)
    equal(bridge(F,R,Rprev),Rn)

# Keep intermediate values as separate symbols to avoid a very large expansion.
R0a=R0+x*(a-1)*e
q0=2*a-1+S*a*(1-a*a)
R1a=R1+(q-1)*e
equal(field(F0,Fm,R0a),F1)
equal(bridge(F0,R0a,Rm),R1a.subs(q,q0))
F2a=F2+p*pair
R2a=R2+(v-1)*e
v0=q*(1+x-y*p)-x*a
equal(field(F1,F0,R1a),F2a.subs(p,q*q-1))
equal(bridge(F1,R1a,R0a),R2a.subs(v,v0).subs(p,q*q-1))
F3a=field(F2a,F1,R2a)
equal(3*(F3a[0]-F3[0]),x*x*p)
equal(3*(F3a[3]-F3[3]),-p)
equal(F3a[1],2*p-x*x*p/3+v*v*(1-2*p/3))
equal((D*F3a)[0],-2+(2*x*x/3-2)*p-v*v*(1-2*p/3))
print('PASS six field and six bridge components, unchanged cut one and dipole at cut two')
U=1-b*x*p*p/9
w0=v*(1+x+y-y*v*v+b*(1-(-3+2*p)**2/9))-q
V=1+b*p*(6-p)/9
R3a=sp.Matrix([U,w,V,1,x,1])
equal(bridge(F2a,R2a,R1a),R3a.subs(w,w0))
F4a=field(F3a,F2a,R3a)
g=D*F3a
equal(3*(2*F3a[0]-F2a[0]-F4a[0])+g[5],U**2*g[0])
equal(g[3]-3*(2*F3a[3]-F2a[3]-F4a[3]),V**2*g[2])
equal(9*(V-1)/(p*(6-p)),b)
equal((1+2/x-b/(1-x))/(1+x),y)
equal(9*(1-U)/(x*p*p),b)
equal((q*(1+x-y*p)-v0)/x,a)
print('PASS fourth-cut neighbor reconstruction and inversion of b, y, s and the input')

# The exceptional second-cut cancellation.
equal(q0-1,(a-1)*(2-S*a*(a+1)))
equal(v0.subs({q:1,p:0}),1+x*(1-a))
equal(F3a.subs(p,0),F3+(v*v-1)*pair)
equal(w0.subs({q:1,p:0}),v*(1+x)-1-v*y*(v*v-1))
F4silent=field(F3+d*pair,F2,R3a.subs(p,0))
equal(F4silent-F4,d*sp.Matrix([1,5-2*w*w,2*w*w-5,-1,0,0])/3)
m=sp.symbols('m')
Y=2/(x*(x-m)*(2*x-m))
equal(Y.subs(m,x*(1-a)),2/(x**3*a*(a+1)))
equal(sp.diff(Y,x),-Y*(1/x+1/(x-m)+2/(2*x-m)))
print('PASS invisible second cut, third-cut signal and unique fourth-cut inverse')

# Auxiliary sign, branch and non-identifiability checks.
z,B,A,J=sp.symbols('z B A J',real=True)
f=lambda u:2*u-1+J*u*(1-u**2)
equal((z-sp.Rational(15,4)*z*z)-(f(1-z).subs(J,sp.Rational(3,2))-1),sp.Rational(3,2)*z*z*(sp.Rational(1,2)-z))
equal(sp.Rational(1,15)-z+sp.Rational(15,4)*z**2,sp.Rational(15,4)*(z-sp.Rational(2,15))**2)
equal((f(A)-f(B))/(A-B),2+J-J*(A*A+A*B+B*B))
equal(f(sp.Rational(1,2)),3*J/8)
assert 1-2*sp.Rational(16,15)*sp.Rational(31,225)>0
assert 2-sp.Rational(3,4)*sp.Rational(3,2)>sp.Rational(1,2)
assert 1-(2*sp.Rational(9,4)-sp.Rational(4,5))/4>0
bound=x*x*(x+2)/(x+1)
assert bound.subs(x,sp.Rational(4,5))<1
equal(sp.diff(bound,x),x*(2*x**2+5*x+4)/(x+1)**2)
equal(f(a).subs(J,1),3*a-a**3-1)
equal(sp.diff(f(a),a).subs(J,1),3*(1-a*a))
print('PASS sign inequalities, nonmonotone cubic and opposite-threshold ambiguity identities')
