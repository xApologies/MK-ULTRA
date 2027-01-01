"""Exact symbolic identities in the original D2 units. No physical settings."""
import sympy as S
if not __debug__:raise ValueError('Run with assertions')
r,p,g,h,c,u,I,nu=S.symbols('r p g h c rstar I nu', real=True, nonzero=True)
def U(a):return nu*(a*a-u*u)**2/4
def F(a,b):return c*c*a*b*b
def f(a,b):return F(a,b)+nu*a*(a*a-u*u)
def eq(z):assert S.cancel(z)==0,z
d=r-p
dn=d-f(r,g)/I
dp=d+f(p,h)/I
v=(dn+d)/2
B=U(r)+I*d*dn/2
Bm=U(p)+I*d*dp/2
P=-F(r,g)*v
T=d*(F(r,g)+F(p,h))/2
G=c*c*(r*r-p*p)*h*g/2
L=F(r,g)*dn/2
Lm=F(p,h)*d/2
Q=nu*(r+p)*d**3/4
D=-c*c*d*(g-h)*(r*g-p*h)/2-Q
eq(S.diff(U(r),r)+F(r,g)-f(r,g))
eq(B-U(r)+f(r,g)**2/(8*I)-I*v*v/2)
eq(I*(dn*dn-d*d)/2-P+S.diff(U(r),r)*v)
eq(B-Bm+T+Q)
eq(P+T-Lm+L)
eq(G+B-Bm-D)
eq((B-L)-(Bm-Lm)-P+Q)
eq(D.subs({h:0,g:0})+Q)
print('PASS kinetic change, signed storage, common interaction, boundary shift and finite-step defect')
a,b=S.symbols('a b')
eq(G.subs({g:g+b,h:h+a})-G.subs(g,g+b)-G.subs(h,h+a)+G-a*b*c*c*(r*r-p*p)/2)
N=6
Dmat=S.eye(N)-S.eye(N).extract([1,2,3,4,5,0],list(range(6)))
w=S.symbols('w:6')
M=Dmat.T*S.diag(*w)*Dmat
for i in range(N):
    v=S.eye(N)[:,i]-S.ones(N,1)/N
    z=S.eye(N)[:,(i+1)%N]-S.ones(N,1)/N
    eq((v.T*M*z)[0]+w[i])
print('PASS no three-slice bridge-only cancellation on open ring data, including mean-free directions')


length,old=S.symbols('ell ellprev',positive=True)
sub={r:1/S.sqrt(length),p:1/S.sqrt(old)}
eq(G.subs(sub)+c**2*(length-old)*h*g/(2*length*old))
eq(U(r).subs(sub)-nu*(1/length-u*u)**2/4)
eq((r*F(r,g)/2).subs(sub)-c**2*g**2/(2*length))
eq((I*d*d/2).subs(sub)-I*(1/S.sqrt(length)-1/S.sqrt(old))**2/2)
print('PASS conditional reciprocal-length form of all three terms and graph work')
