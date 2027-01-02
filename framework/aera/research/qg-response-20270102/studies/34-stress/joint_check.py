"""Exact checks for joint_test.md, independent of any fitted source or native clock."""
import sympy as s
def zero(a):
    for z in a if isinstance(a,s.MatrixBase) else [a]:
        assert s.simplify(s.expand(z))==0,z
p,k,g,h,v,t=s.symbols('p k G hbar volume t',positive=True)
C=16*s.pi*g
O=s.sqrt(k**2+4*p**2)
f=s.cos(k*t)-s.cos(O*t)
S=s.sqrt(3*v/2)*p**2
Y=C*f/(4*p**2)
zero(Y.diff(t,2)+k**2*Y-C*s.cos(O*t))
zero(Y.subs(t,0));zero(Y.diff(t).subs(t,0))
zero(h*(O**2-k**2)*Y-k*f*(h*C/k))
zero(S*Y-4*s.pi*g*s.sqrt(3*v/2)*f)
# Cross differences at the common vacuum. Terms even in either direction cancel.
A,d=s.symbols('A d',real=True)
z0,z1,z2,z3,z4=s.symbols('z0:5')
m=z0+z1*A+z2*d+z3*A**2+z4*d**2+S*A*d
zero(sum(i*j*m.subs({A:i*A,d:j*d}) for i in (-1,1) for j in (-1,1))/(4*A*d)-S)
print('PASS  Mixed derivative, source response and amplitude-free joint null test')
# Divided differences for symmetric response. Variables u,d are cosines.
u,d,c=s.symbols('u d c',real=True)
Y1,Y2,Y3=[s.cancel((s.chebyshevt(n,u)-s.chebyshevt(n,d))/(u-d)) for n in range(1,4)]
m1=Y2/2-d*Y1
m2=(Y3+3*Y1)/4-d*Y2/2
zero(Y1-1);zero(m1-u);zero(m2-u**2)
zero(m2-2*c*m1+c**2*Y1-(u-c)**2)
for n in range(1,6):
    def w(j):return s.chebyshevt(j,c)-s.chebyshevt(j,d)
    zero(w(n+1)-2*c*w(n)+w(n-1)-2*(c-d)*s.chebyshevt(n,d))
q,r,l,a=s.symbols('q r l a',real=True)
# Skew response per unit imaginary part, with q=Omega, k=omega, l=sin(phi), a=sin(theta).
J1=-(q*l-k*a)/(q**2-k**2)
J2=-(q*2*l*d-k*2*a*c)/(q**2-k**2)
zero(J2-2*d*J1-2*k*a*(c-d)/(q**2-k**2))
zero((J2-2*d*J1).subs(k,0))
# Two analytic convolutions checked via their oscillator equations and initial data.
R=(s.cos(k*t)-s.cos(q*t))/(q**2-k**2)
for fn,rhs,initial in [(k*R,k*s.cos(q*t),0),(R.diff(t),-q*s.sin(q*t),1)]:
    zero(fn.diff(t,2)+k**2*fn-rhs)
    zero(fn.subs(t,0));zero(fn.diff(t).subs(t,0)-initial)
print('PASS  Cosine forcing, three response moments, static skew removal and time-step recursion')

