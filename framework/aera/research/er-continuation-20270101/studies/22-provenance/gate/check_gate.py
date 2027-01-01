"""No gain values supplied. Algebraic checks of the within-pass and fresh-preparation tests."""
import sympy as s
if not __debug__:
    raise RuntimeError('Enable assertions')
def verify(x,y):
    assert s.cancel(x-y)==0,(x,y)
x,y,k,z=s.symbols('x y k z')
a,b=x-k*x+k*y,y-k*y+k*x
verify(a+b,x+y)
verify(a-b,(1-2*k)*(x-y))
verify((k*x+k*y)/(x+y),k)
verify((k*x-k*y)/(x-y),k)
print('PASS one-cell R2 invariant, paired contrast and transfer-per-stock test')
p,l,h,U,u,v,r=s.symbols('p l h U u v r')
def V(t):return (1-p)/(s.Rational(1,2)+t-p)
verify(V(h)-V(l),(1-p)*(l-h)/((s.Rational(1,2)+l-p)*(s.Rational(1,2)+h-p)))
G=s.symbols('G')
W=(1-r)*v+r*G
verify(W*u-U*v,r*u*G+v*((1-r)*u-U))
verify((W*u-U*v).subs(U,(1-r)*u),r*u*G)
print('PASS normalization contrast and ratios of successive adjacency differences')
a,b,c,da,db,dc=s.symbols('a b c da db dc')
def shell(a,b,c):
    return s.Matrix([1-a*b,1-a+a*b-c*(1-2*a),a+c*(1-2*a)])
verify(sum(shell(a,b,c)),2)
P=shell(a+da,b+db,c+dc)-shell(a,b,c)
verify(P[0],-(b+db)*da-a*db)
verify(P[2],(1-2*(c+dc))*da+(1-2*a)*dc)
verify(P[1],-(1-b-db-2*(c+dc))*da+a*db-(1-2*a)*dc)
m,Vv=s.symbols('m Vv')
verify((a*db-(1-2*a)*dc).subs({db:m*U,dc:m*(U-Vv)}),m*((1-2*a)*Vv-(1-3*a)*U))
low,mid,high=s.symbols('low mid high')
fraction=(mid-low)/(high-low)
for var,desired in ((low,(mid-high)/(high-low)**2),(mid,1/(high-low)),(high,(low-mid)/(high-low)**2)):
    verify(fraction.diff(var),desired)
print('PASS finite shell contrasts, sufficient sign test and min–max normalization monotonicity')
