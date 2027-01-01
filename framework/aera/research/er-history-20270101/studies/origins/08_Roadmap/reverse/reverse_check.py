"""Exact matched Einstein–scalar tests. Run python reverse_check.py with SymPy."""
import sympy as sy
from itertools import product

dim=range(4)
z,b,E=sy.symbols('z b E',positive=True,real=True)  # z=tan(theta/2), b=|k_in|, E=scalar energy
co=(1-z**2)/(1+z**2)
si=2*z/(1+z**2)
m2=E**2-b**2
s=(E+b)**2
r=m2*z**2/s
D=sy.diag(-1,1,1,1)
u=sy.Matrix([0,0,1,0])
v=sy.Matrix([0,-si,co,0])
w=sy.Matrix([0,0,0,1])
k=sy.Matrix([b,b,0,0])
l=sy.Matrix([b,b*co,b*si,0])
p=sy.Matrix([E,-b,0,0])
q=sy.Matrix([E,-b*co,-b*si,0])
def dot(x,y):
    return (x.T*D*y)[0]
def zero(x):
    if isinstance(x,sy.MatrixBase):
        for item in x:
            zero(item)
    else:
        assert sy.simplify(sy.factor(x))==0, x
def screen(a,plus):
    return (a*a.T-w*w.T if plus else a*w.T+w*a.T)/sy.sqrt(2)
def gamma(h,U): # linear Christoffel / i, h and U covariant
    return [sy.Matrix(4,4, lambda i,j: D[a,a]*(U[i]*h[a,j]+U[j]*h[a,i]-U[a]*h[i,j])/2)
            for a in dim]
def ricci(f,g,K,L):
    # Mixed derivative. K,L both oriented into the cubic vertex.
    U=D*K
    V=D*L
    W=U+V
    A=gamma(f,U)
    B=gamma(g,V)
    M=[-D[a,a]*sum((f[a,d]*B[d]+g[a,d]*A[d] for d in dim),sy.zeros(4)) for a in dim]
    return sy.Matrix(4,4,lambda i,j: sy.factor(
        sum(-W[a]*M[a][i,j]+W[j]*M[a][i,a] for a in dim)+sum(
        A[a][j,d]*B[d][i,a]+B[a][j,d]*A[d][i,a]
        -A[a][a,d]*B[d][i,j]-B[a][a,d]*A[d][i,j] for a,d in product(dim,dim))))
def con(x,A,y):
    return (x.T*A*y)[0]
def tree(f,g):
    # Sum iM stripped of i and of the common factor kappa_q^2.
    for h,K in [(f,k),(g,l)]:
        zero(h*K)
        zero(sy.trace(h*D))
    rr=ricci(f,g,k,-l)
    zero(rr-rr.T)
    zero((rr-D*sy.trace(D*rr)/2)*(k-l))
    Q2=sy.factor(dot(k-l,k-l))
    T=p*q.T+q*p.T-D*(dot(p,q)+m2)
    zero(T*D*(k-l))
    grav=sy.factor(-sy.trace(T*rr)/Q2)
    contact=sy.factor(-con(p,(f*D*g+g*D*f),q)+sy.trace(f*D*g*D)*(dot(p,q)+m2)/2)
    direct=sy.factor(con(p,f,p)*con(q,g,q)/(2*dot(p,k)))
    crossed=sy.factor(con(p,g,p)*con(q,f,q)/(-2*dot(p,l)))
    return sy.factor(grav+contact+direct+crossed)

def gauge(K,a):
    # Transverse trace-free gauge leg. Include a longitudinal component of xi.
    xi=a+D*K/(E+b)
    return D*K*xi.T+xi*K.T*D

if __name__=='__main__':
    zero(k+p-l-q)
    zero(dot(p,p)+m2)
    zero(dot(q,q)+m2)
    zero(dot(k,k))
    zero(dot(l,l))
    cross=s*(1-r)/(4*z**2)
    plus=s*(1+r**2)/(4*z**2*(1+r))
    matrix=sy.Matrix(2,2,lambda i,j:tree(screen(u,i),screen(v,j)))
    zero(matrix-sy.diag(cross,plus))
    print('All four polarized amplitudes from the four diagrams, exact PASS')
    # Gauge replaced legs, one and both. Transverse directions span the physical screen.
    zero(tree(gauge(k,u+w),screen(v,1)))
    zero(tree(screen(u,0),gauge(l,v+w)))
    zero(tree(gauge(k,u+w),gauge(l,v+w)))
    print('Three residual-gauge controls and mixed Einstein divergences, exact PASS')
    # kappa_q^4 / (64 pi^2 s) = 16 G_N^2 / s
    reduced=sy.factor((16/s)*sy.trace(matrix.T*matrix)/2)
    zero(reduced-s*(1+r**4)/(z**4*(1+r)**2))
    print('Unpolarized differential cross section / G_N^2, exact PASS')
    # Soft direction normal to scattering plane, and orthonormal xy cross polarization.
    normal=sy.Matrix([1,0,0,1])
    x_axis=sy.Matrix([0,1,0,0])
    soft=(x_axis*u.T+u*x_axis.T)/sy.sqrt(2)
    soft_sum=lambda h:sum(con(P,h,P)/dot(P,normal) for P in [-k,-p,l,q])
    zero(soft_sum(soft)+b*(1+b/E)*(2*si*co)/sy.sqrt(2))
    zero(soft_sum(gauge(normal,u)))
    print('Signed soft sum and gauge shift, exact PASS')
    # Free discrete canonical map in (position, incoming difference) coordinates.
    a=sy.symbols('x',real=True)
    T=sy.Matrix([[1-a,1],[-a,1]])
    J=sy.Matrix([[0,1],[-1,0]])
    zero(T.T*J*T-J)
    y=sy.symbols('y',nonzero=True) # y = exp(-i omega)
    h=sy.Matrix([1,1-1/y])
    hb=sy.Matrix([1,1-y])
    zero(T.subs(a,2-y-1/y)*h-y*h)
    zero((hb.T*J*h)[0]-(y-1/y))
    print('Free symplectic map, dispersion and mode norm, exact PASS')
