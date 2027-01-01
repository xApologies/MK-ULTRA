"""Algebra of the matched R passes. All quantities exact, no inferred constants."""
import sympy as s
from sympy import Rational as Q
if not __debug__:raise RuntimeError('Use assertions')
a,b,l,f,d,t,D,J,Z,m,c,E=s.symbols('a b l f d t D J Z m c E',positive=True)
def eq(x,y=0):
    assert s.cancel(x-y)==0,(x,y)
def read(m,c,E,L):
    A=(1-a)*m+a*E
    B=(1-b)*c+b
    K=1-l+l*(A+B)/L
    return K,d*A,d*((1-f)*B+f*K)
def diff(x,y):return [i-j for i,j in zip(x,y)]
K0,D0,J0=diff(read(0,0,1,a+b),read(0,0,t,a+b))
eq(K0,l*a*(1-t)/(a+b));eq(D0,d*a*(1-t));eq(J0,d*f*K0)
p=d*(1-a)
h=d*(1-f)*(1-b)
j=d*f*(1-b)
K1,D1,J1=diff(read(m+D,c+J,E,Z),read(m,c,E,Z))
eq(K1,l*((1-a)*D+(1-b)*J)/Z);eq(D1,p*D)
eq(J1,(h+l*j/Z)*J+d*f*l*(1-a)*D/Z)
print('PASS initial R4 contrast, matched return and all three difference equations')
A,B=s.symbols('A B')
eq((1-a)*d*A+a,p*A+a)
eq((1-b)*d*((1-f)*B+f)+b,h*B+j+b)
Z0=a/(1-p)+(b+j)/(1-h)
u=h+l*j/Z0
eq(1-u,((1-h)*a/(1-p)+b+(1-l)*j)/Z0)
print('PASS exact positive decomposition of one minus the limiting corridor multiplier')
old={a:Q(1,10),b:Q(11,100),f:Q(33,100),l:Q(1,2),d:Q(9,10),t:Q(5,8)}
eq(p.subs(old),Q(81,100));eq((d*a).subs(old),Q(9,100))
eq(K0.subs(old),Q(5,56));eq(D0.subs(old),Q(27,800));eq(J0.subs(old),Q(297,11200))
eq(K1.subs({D:D0,J:J0,Z:p*a+a+h*b+j+b}).subs(old),Q(2518875,57340612))
assert 0<u.subs(old)<p.subs(old)<1
eq(s.limit(p,a,1),0)
print('PASS exact recovery of the archived settings as one special case. No physical rate assigned.')

