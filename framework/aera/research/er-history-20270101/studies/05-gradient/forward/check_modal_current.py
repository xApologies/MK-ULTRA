"""Exact symbolic identities for the graph-current note. Python 3 with SymPy."""
import sympy as s
if not __debug__:
    raise RuntimeError("Run without -O.")
half=s.Rational(1,2)
quarter=s.Rational(1,4)
def zero(a):
    assert all(s.expand(t)==0 for t in a) if isinstance(a,s.MatrixBase) else s.expand(a)==0, a

# Independent edge strengths on a complete three-site graph. Missing edges
# are covered by substitution. Forces and both input slices are arbitrary.
n=3
def mat(prefix):
    a,b,c=s.symbols(prefix+':3')
    return s.Matrix([[0,a,b],[a,0,c],[b,c,0]])
def lap(A):
    return s.diag(*(A*s.ones(n,1)))-A
def vec(prefix):
    return s.Matrix(s.symbols(prefix+':3'))
def store(X,Y,A):
    return s.Matrix([half*(Y[i]-X[i])**2+quarter*sum(
        A[i,j]*(X[i]-X[j])*(Y[i]-Y[j]) for j in range(n))
        for i in range(n)])
def current(X,v,A):
    return s.Matrix(n,n,lambda i,j: half*A[i,j]*(X[i]-X[j])*(v[i]+v[j]))
K,Km=mat('k'),mat('m')
X,M,F=vec('x'),vec('h'),vec('f')
P=2*X-M+F-lap(K)*X
v=(P-M)*half
J=current(X,v,K)
E=store(X,P,K)
Eold=store(M,X,Km)
work=store(M,X,K)-Eold
zero(J+J.T)
zero(E-Eold+J*s.ones(n,1)-v.multiply_elementwise(F)-work)
zero(sum(E)-half*(P-X).dot(P-X)-half*X.dot(lap(K)*P))
zero(sum(work)-half*M.dot((lap(K)-lap(Km))*X))
# Time reversal of the unforced, fixed graph swaps the half-step energies.
P0=2*X-M-lap(K)*X
zero(2*X-P0-lap(K)*X-M)
zero(current(X,(M-P0)*half,K)+current(X,(P0-M)*half,K))
zero(store(X,M,K)-store(M,X,K))
# A single isolated edge admits negative local accounting despite stable band.
k,r=s.symbols('k r',positive=True)
one=s.Matrix([[0,k,0],[k,0,0],[0,0,0]])
on=s.Matrix([0,r,0])
zero(store(on,-on,one)[0]+quarter*k*r**2)
# Symmetric redistribution of the edge kinetic terms.
def positive(X,Y,A):
    d=Y-X
    m=half*(X+Y)
    return s.Matrix([(half-quarter*sum(A[i,:]))*d[i]**2+
      sum(A[i,j]*(quarter*(m[i]-m[j])**2+(d[i]+d[j])**2/16)
          for j in range(n)) for i in range(n)])
def redirect(X,Y,A):
    d=Y-X
    return s.Matrix(n,n,lambda i,j:A[i,j]*(d[j]**2-d[i]**2)/8)
B=redirect(X,P,K)
Bo=redirect(M,X,Km)
zero(B+B.T)
zero(positive(X,P,K)-E-B*s.ones(n,1))
zero(positive(X,P,K)-positive(M,X,Km)+(J-B+Bo)*s.ones(n,1)
     -v.multiply_elementwise(F)-work)
print('Verified the nonnegative allocation identity and locally adjusted current.')
print('Verified the local balance with drive and changing weights, reversal and the signed storage example.')

# Complex spatial amplitudes z=x+i y. H=Re(z exp(-i omega n)).
x,y,u,t,c,b,C,S=s.symbols('x y u t c b C S',real=True)
def mean(expr):
    p=s.Poly(s.expand(expr),C,S)
    assert all(i+j==2 for i,j in p.monoms())
    return half*(p.coeff_monomial(C**2)+p.coeff_monomial(S**2))
def amp(x,y): return x*C+y*S
def ahead(x,y):return x*(C*c-S*b)+y*(S*c+C*b)
def speed(x,y):return b*(-x*S+y*C)
Hi,Hj=amp(x,y),amp(u,t)
Pi,Pj=ahead(x,y),ahead(u,t)
zero(mean(half*k*(Hi-Hj)*(speed(x,y)+speed(u,t)))-half*k*b*(x*t-u*y))
zero(mean((Hi-Hj)*(Pi-Pj))-half*c*((x-u)**2+(y-t)**2))
zero(mean(half*(Pi-Hi)**2)-quarter*((1-c)**2+b**2)*(x**2+y**2))
print('Verified the two quadratures of the harmonic current and the mean invariant.')

# Ring formulas at arbitrary lattice phase, using angle addition.
A,ct,st,p,q=s.symbols('A ct st p q',real=True)
left,right=A*(ct*p+st*q),A*(ct*p-st*q)
vl,vr=A*b*(st*p-ct*q),A*b*(st*p+ct*q)
zero(half*k*(left-right)*(vl+vr)-A**2*k*2*p*q*b*st**2)
# c=cos omega, b=sin omega, Y=1-cos k. General ring with a
# single nearest-neighbor strength k has k Y = 1-c.
Y=s.symbols("Y")
average=A**2*(half*(1-c)+half*k*c*Y)
zero(average.subs(Y,(1-c)/k)-half*A**2*(1-c**2))
z=s.symbols('z',real=True)
om=s.Function('omega')(z)
relation=1-s.cos(om)-k*(1-s.cos(z))
group=s.solve(s.diff(relation,z),s.diff(om,z))[0]
assert s.simplify(group*(half*A**2*s.sin(om)**2)-half*A**2*k*s.sin(om)*s.sin(z))==0
# The four-site ring at k_wave=pi/2 has a nonzero equal-sign current
# around all edges at n=0 for a wave with phase zero.
X4=s.Matrix([A,0,-A,0])
Y4=s.Matrix([0,A,0,-A])
L4=k*s.Matrix([[2,-1,0,-1],[-1,2,-1,0],[0,-1,2,-1],[-1,0,-1,2]])
zero(L4*X4-2*k*X4)
zero(L4*Y4-2*k*Y4)
for i in range(4):
    zero(((c-1)*X4[i]+b*Y4[i])**2-((1-c)*X4[i]+b*Y4[i])**2)
    j=(i+1)%4
    zero(half*k*(X4[i]-X4[j])*b*(Y4[i]+Y4[j])-half*k*b*A**2)
print('Verified the traveling-ring flux, speed ratio and four-site circulation witness.')
