"""Check exact paired events, parity on every incoming state, the inverse and angular gain."""
from itertools import product
import sympy as s
x,k,U,u,p,t=s.symbols('x k U u p t',positive=True)
def zero(f):assert s.simplify(f)==0,f
links=[(i,j) for i in range(4) for j in range(i+1,6) if j//2-i//2==1]
for signs in product((-1,1),repeat=3):
    chi=[v for q in signs for v in (q,-q)]
    def match(ch):return {(i,j) for i,j in links if ch[i]==ch[j]}
    active=match(chi)
    assert len(active)==4
    energy=[U+x]*2+[U]*2+[U-x]*2
    delta=[0]*6
    stress=[0]*6
    for i,j in active:
        flow=k*(energy[i]-energy[j])
        zero(flow-k*x)
        delta[i]-=flow
        delta[j]+=flow
        stress[i]+=x
        stress[j]+=x
    assert delta==[-k*x]*2+[0]*2+[k*x]*2
    assert stress==[x]*2+[2*x]*2+[x]*2
    for flags in ((0,0,0),(1,1,1),(0,1,0)):
        after=match([v*(-1)**flags[i//2] for i,v in enumerate(chi)])
        assert (after==active if flags[0]==flags[1] else after==set(links)-active)
print('All eight incoming matching orientations and three stress regimes verified')
# For each threshold check a whole path on an exact grid, including equality.
from fractions import Fraction as F
for r in (F(1,2),F(2,3),F(9,10)):
    for h in [0,1,2]+[a*r**n for a in (1,2) for n in range(14)]:
        q=F(1)
        switches=[]
        flux=F(0)
        for n in range(32):
            if (2*q>h)!=(q>h): switches.append(n)
            assert (q<=h<2*q)==(n in switches)
            flux+=2*(1-r)*q
            q*=r
            assert flux==2*(1-q)
        if switches:assert switches==list(range(min(switches),max(switches)+1))
# exp(2O/p) = (1+u)/(1-u), exp(2D/p) = (1-u^2)
zero(((1+u)/(1-u)).subs(u,s.tanh(t)).rewrite(s.exp)-s.exp(2*t))
zero(1-s.tanh(t)**2-s.cosh(t)**(-2))
f=s.log(s.cosh(t))/t
zero(s.diff(t**2*s.diff(f,t),t)-t/s.cosh(t)**2)
zero(s.diff(((1+u)**p+(1-u)**p)/2,u,2).subs(u,0)-p*(p-1))
y=s.symbols('y',real=True)
zero(s.integrate((y*y-s.Rational(1,3))*y*y,(y,-1,1))*p*(p-1)/4-s.Rational(2,45)*p*(p-1))
print('Cumulative transfer, exchange window, area inversion and angular coefficient verified')
