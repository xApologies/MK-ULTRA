"""Symbolic checks of two_samples.md. Run with Python 3 and SymPy."""
import sympy as s
if not __debug__:
    raise SystemExit("Enable assertions")
def zero(expr):
    assert s.simplify(s.together(expr))==0, expr

u,x,d,c,r=s.symbols("u x d c r",real=True)
tau,phi,theta,nu,omega,Om,h=s.symbols("tau phi theta nu omega Om h",positive=True)
F=phi**2/x-x
# Differentiate on u=cos(x), 0<x<pi.
def du(y):return -s.diff(y,x)/s.sin(x)
f1=du(F)
f2=du(f1)
f3=du(f2)
zero(f1-(1+phi**2/x**2)/s.sin(x))
zero(f2.subs(x,phi)-2*(s.sin(phi)+phi*s.cos(phi))/(phi*s.sin(phi)**3))
positive=6*(s.sin(x)+x*s.cos(x)/2)**2+(1+s.cos(x)**2/2)*x**2
zero(s.trigsimp(f3-(1+2*s.cos(x)**2)/s.sin(x)**5-phi**2*positive/(x**4*s.sin(x)**5)))
zero(s.integrate(r**2*(1-r),(r,0,1))-s.Rational(1,12))
zero(s.integrate(r**2,(r,0,1))*s.integrate(1-r,(r,0,1))-s.Rational(1,6))
g=F/(tau*(s.cos(x)-s.cos(phi)))
zero(du(g)-(f1/tau-g)/(s.cos(x)-s.cos(phi)))
zero(s.limit(g,x,phi)-2/(tau*s.sin(phi)))
zero(g*(x/tau)*(s.cos(x)-s.cos(phi))/((phi/tau)**2-(x/tau)**2)-1)
print("PASS reciprocal weight, resonance limit, third-derivative squares and convexity constant")

t=s.Symbol("t",real=True)
den=Om**2-nu**2
S=nu*(s.cos(nu*t)-s.cos(Om*t))/den
A=-(Om*s.sin(Om*t)-nu*s.sin(nu*t))/den
for Y,initial in [(S,0),(A,-1)]:
    zero(Y.subs(t,0))
    zero(Y.diff(t).subs(t,0)-initial)
    zero(Y.diff(t,2)+nu**2*Y-initial*(-Om*s.sin(Om*t))-(nu*s.cos(Om*t) if Y==S else 0))
zero(s.limit(S.subs(t,tau),nu,Om)-tau*s.sin(Om*tau)/2)
A12=A.subs(t,2*tau)-2*s.cos(Om*tau)*A.subs(t,tau)
zero(s.expand_trig(A12)-2*nu*s.sin(nu*tau)*(s.cos(nu*tau)-s.cos(Om*tau))/den)
B,P,V,gc,gp=s.symbols("B P V gc gp",real=True)
S1,S2,S3=[B*(s.chebyshevt(j,u)-s.chebyshevt(j,d))/(u-d) for j in (1,2,3)]
M0,M1,M2=S1,S2/2-d*S1,(S3+3*S1)/4-d*S2/2
zero(M0-B)
zero(M1-u*B)
zero(M2-u**2*B)
zero(M2-2*c*M1+c**2*M0-(u-c)**2*B)
zero(P-h*(gc*M0+gp*(M1-c*M0))-(P-h*B*(gc+gp*(u-c))))
print("PASS driven sine and cosine integrals via exact ODE, skew isolation, three moments and two-time discrepancy")

g1,g2=s.symbols("g1 g2",positive=True)
lam=(g2-gc)/(g2-g1)
zero(lam*g1+(1-lam)*g2-gc)
zero(1-2*phi*theta/(phi**2+theta**2)-(phi-theta)**2/(phi**2+theta**2))
print("PASS one-sample mixture and the strict skew argument's arithmetic inequality")

