"""Reproduce the orientation tests using Python 3 and SymPy. No repository code is run."""
import sympy as s
I=s.I
def verify(label, claim):
    if not claim:
        raise AssertionError(label)
    print('PASS',label)
def Z(c,t):
    return s.Matrix([[c,-t,0],[t,c,0],[0,0,1]])
def X(c,t):
    return s.Matrix([[1,0,0],[0,c,-t],[0,t,c]])
def quad(D):
    return (D[0,0]-D[1,1]+I*(D[0,1]+D[1,0])).expand()
def unit(t): # rational unit circle
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
a,b,r,t,u=s.symbols('a b r t u',real=True)
D=s.Matrix(3,3,s.symbols('D:9',real=True))
R=Z(a,b)
verify('second harmonic covariance under screen rotations',s.expand(quad(R*D*R.T)-(a+I*b)**2*quad(D))==0)
j=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
M=s.Matrix(2,3,s.symbols('M:6'))
equations=list(2*j[:2,:2]*M-M*j)
verify('zero linear intertwiner from an infinitesimal rotation into the two polarizations',s.linear_eq_to_matrix(equations,list(M))[0].rank()==6)
rho0,rho1=X(*unit(s.Rational(2,3))),Z(*unit(s.Rational(-1,5)))
h0,h1=Z(*unit(s.Rational(4,7))),X(*unit(s.Rational(1,2)))
G=X(0,1)*Z(0,1)
inv0=rho1.T*G*rho0
inv1=(h1*rho1).T*(h1*G*h0.T)*(h0*rho0)
verify('independent frame changes cancel even for a nonidentity relative rotation',inv0==inv1 and inv0!=s.eye(3))
def tilt(phi,gam):
    A=Z(s.cos(phi),s.sin(phi))
    return A*X(s.cos(gam),s.sin(gam))*A.T
D1=tilt(t,s.pi/2+r)
D2=tilt(s.pi/2-t,s.pi/2-r)
H=D1+D2
verify('two independent rotations give the exact polarization pair',s.trigsimp(quad(H)-2*s.sin(r)*s.cos(2*t)-2*I*s.sin(2*t))==0)
verify('screen trace fixed',s.trigsimp(H[0,0]+H[1,1])==2)
q=quad(H).expand(complex=True)
J=s.Matrix([s.re(q),s.im(q)]).jacobian([r,t]).subs({r:0,t:0})
verify('local two-rotation lift near zero output',J==s.diag(2,4))
for n in (4,6):
    W=s.Matrix(n,2,lambda k,l: [s.cos(4*s.pi*k/n),s.sin(4*s.pi*k/n)][l])
    P=s.Matrix(n,n,lambda k,l:s.Rational(1,2) if (k-l)%n in [1,n-1] else 0)
    verify('C%d second harmonic real rank %d'%(n,W.rank()),W.rank()=={4:1,6:2}[n] and W[:n//2,:]==W[n//2:,:])
    verify('C%d illustrative local angular eigenvalue %s'%(n,1-s.cos(4*s.pi/n)),(s.eye(n)-P)*W==(1-s.cos(4*s.pi/n))*W)
# One triangle. A source-frame half-turn is invisible to the double angle.
for a,d in [(1,2),(-1,2),(I,0)]:
    B=s.Matrix([[-1,1,0],[0,-1,1],[1,0,-a*a]])
    verify('triangle with vector holonomy %s gives real nullity %d'%(a,d),2*(3-(B.H*B).rank())==d)
# r19 (10.159) sign convention. m = p - i q for p cross q = n.
u,v=s.symbols('u v',real=True)
w=u+I*v
den=1+u*u+v*v
def dyad(a,b):
    return s.Matrix([b*b-a*a,I*(b*b+a*a),2*a*b])
m=dyad(w,1)/den
n=s.Matrix([2*u,2*v,den-2])/den
def zero(x):
    return s.cancel(s.expand(x))==0
verify('r19 Hopf unit normal and complex null screen vector',all(zero(x) for x in (n.dot(n)-1,m.dot(n),m.dot(m),m.dot(m.conjugate())-2)))
p=m.applyfunc(s.re)
q=-m.applyfunc(s.im)
verify('right-handed screen with the r19 Z sign',all(zero(x) for x in p.cross(q)-n))
B=m*m.T
verify('Hopf screen tensor transverse, traceless, squared norm four',all(zero(x) for x in list(B*n)+[B.trace(),(B.H*B).trace()-4]))
a0,b0,phase=s.symbols('a0 b0 phase')
y=dyad(a0,b0)
y1=dyad(a0*phase,b0*phase)
verify('quartic phase law in both charts',all(zero(x) for x in (y1*y1.T-phase**4*y*y.T)))
for coord,alpha in [(u,-v/den),(v,u/den)]:
    verify('induced connection along '+str(coord),zero((B.H*B.diff(coord)).trace()-16*I*alpha))
