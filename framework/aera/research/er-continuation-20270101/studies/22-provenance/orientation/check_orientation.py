"""Exact identities for orientation.md. No rate law or numerical calibration."""
import sympy as s
if not __debug__: raise RuntimeError('Enable assertions')
def zero(expr):
    assert s.cancel(s.expand(expr))==0, expr
D,eps=s.symbols('D eps',positive=True)
u,v,h,j,b=s.symbols('u v h j b', positive=True)
margin=b-(u*h+v*j)/((u+v)*(D+eps))
zero((D+eps)*margin-((D+eps)*b-(u*h+v*j)/(u+v)))
slack=margin.subs({b:1,h:D,j:D})
zero(slack-eps/(D+eps))
assert s.cancel(slack).is_positive
zero(slack.subs(eps,0))
print('PASS weighted selection inequality, safeguarded maximal opposition and zero-safeguard boundary')

phi,t=s.symbols('phi t',real=True)
xx,xy,yy=s.symbols('xx xy yy',real=True)
m=(xx+yy)/2
c=(xx-yy)/2
r=s.Symbol('r',positive=True)
f=xx*s.cos(phi)**2+2*xy*s.sin(phi)*s.cos(phi)+yy*s.sin(phi)**2
zero(f.subs(s.sin(phi)**2,1-s.cos(phi)**2)-s.expand_trig(m+c*s.cos(2*phi)+xy*s.sin(2*phi)))
assert s.trigsimp(f.subs(phi,phi+s.pi)-f)==0
Lw=m-r*s.cos(t)
Lb=m+r*s.cos(s.pi/3+t)
Lc=m+r*s.cos(s.pi/3-t)
for v0 in (Lw+Lb+Lc-3*m,Lc-Lb-s.sqrt(3)*r*s.sin(t),Lb-Lw-s.sqrt(3)*r*s.cos(t+s.pi/6),Lb.subs(t,-t)-Lc):
    zero(s.expand_trig(v0))
assert s.simplify((Lb-Lw).subs(t,s.pi/3))==0
assert s.simplify((Lb-Lw).subs(t,0)-3*r/2)==0
zero((s.pi/3+t)-(s.pi/3-t)-2*t)
print('PASS three-direction harmonic, minimum, plateau width, equal-load tie and doubled turn boundary')

a,x,y,A,C,p=s.symbols('a x y A C p')
S=x**3*y
q=2*a-1+S*a*(1-a**2)
M=x*(1-a)
zero(q-1-(1-a)*(S*a*(1+a)-2))
zero((1+x)-x*a-(1+M))
zero((1+x+9*C)-C*(3-p)**2-x-(1+C*p*(6-p)))
zero(2/x+y*x*x-y-1-x-(1-x*x)*((x+2)/(x*(1+x))-y))
assert (1+1/s.sqrt(3))**2-1<s.Rational(3,2)
assert (1-(-2))%3==0 and (2-3)%3==(1-2)%3==2
print('PASS paired precursor, positive-return and cancellation cases at opposite strong residues')
