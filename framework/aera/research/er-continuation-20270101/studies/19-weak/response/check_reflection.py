"""Exact finite zero-work probe and a positive-coefficient sign certificate."""
import sympy as S
if not __debug__:raise RuntimeError('Use assertions')
x,b,t,v,w,alpha=S.symbols('x b t v w alpha')
def eq(a,b=0):
    d=a if b==0 else a-b
    for z in (list(d) if isinstance(d,S.MatrixBase) else [d]):assert S.cancel(z)==0,z
D=S.eye(3)-S.eye(3)[[1,2,0],:]
M=S.Matrix
F0=M([2,-1,-1]);F1=M([1,-2,1]);Fm=M([1,1,-2])
V=M([0,1,-1])
def field(f,fm,r):return (2*f-fm-D.T*S.diag(*[a*a for a in r])*D*f/3).applyfunc(S.factor)
def energy(f,fm,r):return ((f-fm).dot(f-fm)+fm.dot(D.T*S.diag(*[a*a for a in r])*D*f/3))
def bridges(r,rm,f,y,A):return (M([(A-y*a*a-b*g*g/9)*a-p for a,g,p in zip(r,D*f,rm)])).applyfunc(S.factor)
eq((alpha*V).dot(F1+alpha*V-Fm),2*alpha*(alpha-3))
eq(F1+3*V,Fm)
r3={}
for tau in [1,-1]:
    y=(2/x-x-tau-b)/(1-x*x)
    A=2/x+y*x**2
    r0=M([tau,x,1]);r1=M([1,1,x])
    rm=M([tau*x,1,tau])
    eq(field(F0,Fm,r0),F1)
    eq(bridges(r0,rm,F0,y,A),r1)
    eq(energy(F0,Fm,rm),9)
    eq(energy(Fm,F0,r0),9)
    eq(energy(F1,F0,r0),9)
    f2=field(Fm,F0,r1)
    eq(f2,M([-x*x,2,x*x-2]))
    r2=bridges(r1,r0,Fm,y,A)
    eq(r2,M([x+b,tau,1-b*x]))
    f3=field(f2,Fm,r2)
    eq(3*f3[1],5+x*x-(2+x*x)*(x+b)**2)
    eq(3*(D*f3)[0],2*b*b*x**4+4*b*b+12*b*x+2*x**4-x*x-10)
    r3[tau]=bridges(r2,r1,f2,y,A)
    eq(r3[tau][1],tau*(x+b*(1-(4-x*x)**2/9)))
    eq(r3[tau][0],(2/x+y*(x*x-(x+b)**2)-b*(2+x*x)**2/9)*(x+b)-1)
eq(r3[1][0]-r3[-1][0],2*b*(x+b)*(b+2*x)/(1-x*x))
print('PASS exact impulse work, incoming and outgoing interval energies, both sign patterns through the third bridge cut')
def certify(h):
    p=S.Poly(h,t,x)
    m,n=p.degree_list()
    transformed=S.Poly(sum(c*w**i*(1+w)**(m-i)*(4+5*v)**j*(5+5*v)**(n-j)
        for (i,j),c in p.terms()),w,v)
    assert min(transformed.coeffs())>0
    return len(transformed.terms())
for expr in [r3[1][0]+r3[-1][0],-(D*f3)[0]]:
    num,den=S.fraction(S.cancel(expr.subs(b,t*(3/x-1/x**3-1-x))))
    if den.subs({x:1,t:0})<0:num,den=-num,-den
    print('PASS positive transformed numerator and denominator. Nonzero term counts',certify(num),certify(den))
print('PASS fourth field reading separates all surviving two-sign alternatives in the necessary window')
