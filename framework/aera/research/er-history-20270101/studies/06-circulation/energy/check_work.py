"""Check the unforced pulse work and transport on full four- and six-site graphs."""
import sympy as m
U,V,l,a,b,D,S,d0,s0,t,t0,p,k,x,c,g=m.symbols('U V ell a b D S D0 S0 t t0 p k x c g', real=True)
half=m.Rational(1,2)
def check(expr):
    if isinstance(expr,m.MatrixBase):
        for e in expr:check(e)
    else:assert m.factor(expr)==0,expr
def lap(coefficients):
    n=len(coefficients)
    B=m.zeros(n)
    for i in range(n):
        B[i,i]=1
        B[i,(i+1)%n]=-1
    return B.T*m.diag(*coefficients)*B
def edgework(h,j,delta):
    return [half*w*(h[i]-h[i-1])*(j[i]-j[i-1]) for i,w in enumerate([delta[-1],*delta[:-1]])]
def energy(h,j,L):
    return half*((j-h).dot(j-h)+h.dot(L*j))
def current(h,v):
    return sum(U*half*(h[i-1]-h[i])*(v[i-1]+v[i]) for i in range(len(h)))/len(h)
I=m.eye(6)
base=lap([U]*6)
pulse=lap([U,V,V]*2)
inc=[0,V-U,V-U]*2
rev=[-w for w in inc]
def triple(r,s):
    return m.Matrix([r+s/3,s/3-r,-2*s/3]*2)
h1=triple(D,S)
h0=l*h1
h2=(2*I-pulse)*h1-h0
h3=(2*I-base)*h2-h1
D2=(2-2*U-V-l)*D
S2=(2-3*V-l)*S
check(h2-triple(D2,S2))
w1=sum(edgework(h0,h1,inc))
w2=sum(edgework(h1,h2,rev))
e0=energy(h0,h1,base)
e1=energy(h1,h2,pulse)
e2=energy(h2,h3,base)
check(e1-e0-w1)
check(e2-e1-w2)
check(w1-2*(V-U)*l*(D*D+S*S))
check(w2+2*(V-U)*(D*D2+S*S2))
check(e0.subs(l,0)/6-(D*D+S*S/3)/3)
om=4*(U-V)*D*S/3
check((h1[0]*h2[1]-h1[1]*h2[0])-om)
check(current(h2,(h3-h1)/2)-U*om/2)
print('PASS six-site full operators, switch work, spatial current and energy')
for direction in (1,-1):
    branch={l:0,D:-direction*3*b/2,S:-3*b/2,U:2-2*V}
    for w in edgework(h0,h1,inc)+edgework(h1,h2,rev):check(w.subs(branch))
    delta=2-3*V
    template=[1,-2,1] if direction==1 else [-2,1,1]
    check(h2.subs(branch)-b*delta*m.Matrix(template*2))
    check(e2.subs(branch)-6*b*b)
    check(om.subs(branch)-direction*3*delta*b*b)
    check((current(h2,(h3-h1)/2)/(e2/6)).subs(branch)-direction*delta*(1+delta))
print('PASS both edgewise workless pulses and phase-only transport ratio')
# r = D^2/(S^2/3), here x. Normalize the velocity by the pure traveling-wave speed.
u=2*(1-c)/3
q=-2*c*(x+3)/(x+9)
check(((2-2*U-V)*x+3*(2-3*V)).subs({U:u,V:u-q}))
eta_sq=m.cancel((U*om/2/((D*D+S*S/3)/3))**2*4*(1-c*c)/(3*U*U))
check(eta_sq.subs({D**2:x*S*S/3,U:u,V:u-q})-64*c*c*(1-c*c)*x*(x+3)**2/((x+1)*(x+9))**2)
check(3*m.Rational(1,4)-16*x*(x+3)**2/((x+1)*(x+9))**2-
      (x-3)**2*(3*x**2+14*x+27)/(4*(x+1)**2*(x+9)**2))
check(eta_sq.subs({D:S,U:u,V:u+c})-3*c**2*(1-c*c))
print('PASS directionality bound and restriction to the edgewise branch')
A=1-3*k*p
T=1-k*(1+p)
H=A*(1+p)
L=2*A*(1-p)
hi=(1-p)/(3*p*(1+p))
lo1=(2*p-1)/(3*p*(1+p))
lo2=(2-5*p)/(6*p*(1-p))
check(H-L-A*(3*p-1))
check(H-2*p-3*p*(1+p)*(hi-k))
check(H-3*p*A*T-A*3*p*(1+p)*(k-lo1))
check(3*p-L-6*p*(1-p)*(k-lo2))
check(3*p*(1+p)*(hi-lo1)-(2-3*p))
check(6*p*(1+p)*(1-p)*(hi-lo2)-p*(7*p-1))
delta=(4*p-2)/(2-p)
check(delta.subs(p,m.Rational(1,3))+m.Rational(2,5))
check(delta.subs(p,m.Rational(2,3))-half)
check(m.diff(delta,p)-6/(2-p)**2)
j=[2*k*A*p,-k*A*(1-p),-k*A*(1-p)]
rho=sum(j)/j[0]
check(2/(2-p)*p-2/(3-2*rho))
check(1-3*p/(2-p)+2*rho/(3-2*rho))
check(delta*(1+delta)-6*rho/(3-2*rho)**2)
print('PASS strict historical interval, inferred weight bounds and transfer-only predictions')
# Four-site comparison including checkerboard. Use g for the prior split of the two entries.
f=m.Matrix([a,b,-a,-b])+t*half*m.Matrix([1,-1,1,-1])
j=m.Matrix([g,s0-g,-g,g-s0])+t0*half*m.Matrix([1,-1,1,-1])
Q=lap([U,V,U,V]); R=lap([U]*4)
h=(2*m.eye(4)-Q)*f-j
s=a+b
s2=2*(1-V)*s-s0
t2=2*(1-U-V)*t-t0
check(h[0]+h[1]-s2)
check(h[0]+h[2]-t2)
ff=[0,V-U,0,V-U]
bb=[-w for w in ff]
check(sum(edgework(j,f,ff))-(V-U)*(s0*s+t0*t))
check(sum(edgework(f,h,bb))+(V-U)*(s*s2+t*t2))
check((R-m.eye(4)*x).det()-x*(x-2*U)**2*(x-4*U))
check((Q-m.eye(4)*x).det()-x*(x-2*U)*(x-2*V)*(x-2*(U+V)))
post=(2*m.eye(4)-R)*h-f
J=current(h,(post-f)/2)
check(J-J.subs({t:0,t0:0}))
for z in (-1,1):
    for w in edgework(j,f,ff)+edgework(f,h,bb):
        check(w.subs({t:z*s,s0:-z*t0,U:2-2*V}))
for w in edgework(j,f,ff)+edgework(f,h,bb):
    check(w.subs({t:0,t0:0,s0:0,V:1}))
print('PASS full spectra and every four-site workless branch, including checkerboard control')
