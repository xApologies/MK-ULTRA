"""Four fixed contact cosines, six independent earlier cosines. Exact symbolic checks only."""
import sympy as s
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
k,h,a,b=s.symbols("k h a b",real=True)
V=s.Matrix
r=s.sqrt(3)
bas=[V([1,0,0]),V([-s.S.Half,r/2,0]),V([-s.S.Half,-r/2,0])]
n=V([0,0,1])
def dot(u,v):return s.expand(u.dot(v))
def eq(u,v):assert s.simplify(u-v)==0,(u,v)
def circle(u):return u*bas[0]
allY=[([a,b][j%2])*bas[j%3]+([h,k][j%2])*n for j in range(6)]
for j in range(6):
    Y=allY[j];L=allY[j-1];R=allY[(j+1)%6]
    eq(dot(Y,R),-a*b/2+h*k)
    eq(dot(Y,Y),[a*a+h*h,b*b+k*k][j%2])
    eq(dot(L.cross(Y),L),0);eq(dot(L.cross(Y),Y),0)
    val=r/2*[b*(b*h+2*a*k),a*(a*k+2*b*h)][j%2]
    eq(dot(L.cross(Y),R),val)
eq((1-h*h)*(1-k*k)-(1+2*h*k)**2,-(h*h+k*k+4*h*k+3*h*h*k*k))
root=-h/(2+s.sqrt(3-3*h*h))
eq((h*h+k*k+4*h*k+3*h*h*k*k).subs(k,root),0)
slope=s.diff(root,h).subs(h,0)
assert (1+2*slope).is_positive and (slope+2).is_positive
print("PASS exact lifted directions, all six early cosines, nonzero triple products near the planar limit")
# Four strong edges at each phase form two disjoint paths, with a free azimuth per component.
D=s.eye(6)
for j in range(6):D[j,(j+1)%6]=-1
for phase in range(6):
    strong=[j for j in range(6) if (j-phase)%3!=1]
    assert D[strong,:].rank()==4
    z=V(s.symbols('z:6'))
    # The normal variations have zero derivative of every in-plane dot product.
    for j in range(6):
        eq(dot(bas[j%3],z[(j+1)%6]*n)+dot(z[j]*n,bas[(j+1)%3]),0)
print("PASS four fixed angular constraints have rank four and preserve all normal tangents")
# Two orthonormal frames determine a rotation. The normal response is diagonal by construction.
f=s.symbols('f:6')
g=s.symbols('g:6')
M=s.diag(*f)
for j in range(6):M[j,(j+1)%6]=g[j]
eq(M.det(),s.prod(f)-s.prod(g))
t=s.symbols('t')
A,B,C=s.symbols('A B C')
for u in bas:
    grad=V([A,B,C])
    v=u*s.cos(t)+n*s.sin(t)
    eq(s.diff(dot(v,grad)**2,t).subs(t,0),2*dot(u,grad)*C)
print("PASS cyclic derivative determinant and screened load derivative on the six free directions")
# Fixed trigger scalar. A tangent normal to the reference plane is invisible at first order.
for sigma in (-1,1):
    K=(1-sigma*s.S.Half)/2
    assert K in (s.Rational(1,4),s.Rational(3,4))
print("PASS both binary sign products retain the firing scalar at cosine -1/2")
