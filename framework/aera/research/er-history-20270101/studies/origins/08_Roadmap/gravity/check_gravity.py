"""Exact checks of the fixed-determinant argument and a static phase source.

Run with python -I -B check_gravity.py and SymPy 1.14. No network or inputs.
No fitted parameters. Rational matrices below are derivative test points only.
"""
from itertools import product
import sympy as s

if not __debug__:
    raise RuntimeError('Keep Python assertions enabled')

def vanishes(v):
    if isinstance(v, s.MatrixBase):
        return all(vanishes(a) for a in v)
    return s.simplify(s.trigsimp(v)) == 0

def pairs(n):
    return [(i,j) for i in range(n) for j in range(i,n)]

def symmetric_basis(n):
    for i,j in pairs(n):
        V=s.zeros(n)
        V[i,j]=V[j,i]=1
        yield V

def pack(V):
    return s.Matrix([V[i,j] for i,j in pairs(V.rows)])

def metric(N2, b, g):
    return s.Matrix.vstack(s.Matrix.hstack(s.Matrix([[(b.T*g*b)[0]-N2]]), b.T*g), s.Matrix.hstack(g*b, g))

def check_jacobian():
    C=s.Matrix([[4,1,0],[1,3,1],[0,1,2]])
    b=s.Matrix([1,-2,3])/5
    N2=s.Rational(9,4)
    g=N2*C.inv()
    Xi=s.Matrix([[1,1,2,1],[0,2,1,0],[0,0,3,1],[0,0,0,1]])
    Q=Xi.inv()
    gain=s.Symbol('gain', nonzero=True)
    P=s.zeros(4)
    u=s.Symbol('u')
    for E in (s.eye(3),s.Matrix([[1,0],[1,1],[0,1]])):
        d=E.cols
        D=(E.T*g*E).det()
        P[1:,1:]=E*(E.T*g*E).inv()*E.T
        co=s.Matrix([P[i,j]*(1 if i==j else 2) for i,j in pairs(4)])
        cols=[]
        for j in range(10):
            dc=list(symmetric_basis(3))[j] if j<6 else s.zeros(3)
            db=s.eye(3)[:,j-6] if 6<=j<=8 else s.zeros(3,1)
            # Differentiate the reconstructed n to first order using rational
            # functions. Last column varies log of determinant by one.
            ci=(C+u*dc).inv()
            Nd=s.cancel(D*(1+int(j==9)*u)/(E.T*ci*E).det())
            assert vanishes(Nd.subs(u,0)-N2**d)
            dn=s.diff(Nd,u).subs(u,0)/(d*N2**(d-1))
            n=N2+u*dn
            dg=metric(n,b+u*db,n*ci).diff(u).subs(u,0)
            dw=Q*dg*Q.T/gain
            assert vanishes(gain*Xi*dw*Xi.T-dg)
            cols.append(pack(dg))
        J=s.Matrix.hstack(*cols)
        assert J[:,:9].rank()==9 and J.rank()==10
        assert co.T*J == s.Matrix([[0]*9+[1]])
        print(f'fixed d={d}: rank 9, determinant variation raises to 10, projector annihilator and W lift passed')

def connection(g, x):
    inv=g.inv()
    return [[[s.simplify(sum(inv[a,m]*(g[m,i].diff(x[j])+g[m,j].diff(x[i])-g[i,j].diff(x[m])) for m in range(4))/2) for j in range(4)] for i in range(4)] for a in range(4)]

def div(P, Gamma, x):
    return s.Matrix([s.simplify(sum(P[i,j].diff(x[i])+sum(Gamma[i][i][m]*P[m,j]+Gamma[j][i][m]*P[i,m] for m in range(4)) for i in range(4))) for j in range(4)])

def check_lapse_shift():
    t,x,y,z=X=s.symbols('t x y z',positive=True)
    N=1+x
    shift=s.Matrix([t*x,y,0])
    h=s.diag((1+t)**2,1+x,1)
    g=metric(N**2,shift,h)
    Gamma=connection(g,X)
    P=s.diag(0,*h.inv().diagonal())
    p=t*x+y
    V=div(p*P,Gamma,X)
    nlower=s.Matrix([-N,0,0,0])
    J=s.sqrt(h.det())
    K=(sum((J*shift[i]).diff(X[i+1]) for i in range(3))-J.diff(t))/(J*N)
    assert vanishes(nlower.dot(V)-K*p)
    assert vanishes((g*V)[1:,:]-s.Matrix([(p*N).diff(i)/N for i in X[1:]]))
    print('3D divergence checked with nonconstant lapse and nonzero shift')

def curvature(g,X,Gamma):
    def riemann(a,b,i,j):
        return s.trigsimp(Gamma[a][j][b].diff(X[i])-Gamma[a][i][b].diff(X[j])+sum(Gamma[a][i][m]*Gamma[m][j][b]-Gamma[a][j][m]*Gamma[m][i][b] for m in range(4)))
    Ric=s.Matrix(4,4,lambda i,j: s.simplify(sum(riemann(a,i,a,j) for a in range(4))))
    scalar=s.simplify(s.trace(g.inv()*Ric))
    return riemann, Ric-g*scalar/2, scalar

def check_source():
    t,r,th,ph=X=s.symbols('t R theta phi',positive=True)
    A,B,k,b,w,om=s.symbols('A B kappa b omega Omega',positive=True)
    F=s.Function('F')(r)
    g0=s.diag(-F,A,r**2,r**2*s.sin(th)**2)
    _,G0,_=curvature(g0,X,connection(g0,X))
    assert vanishes((g0.inv()*G0)[0,0]*r**2-(1/A-1))
    assert vanishes((g0.inv()*G0)[1,1]*r**2-((1+r*F.diff(r)/F)/A-1))
    print('independent lapse equation for arbitrary F(R) and constant A passed')
    g=s.diag(-B*r**2,A,r**2,r**2*s.sin(th)**2)
    gi=g.inv()
    Gamma=connection(g,X)
    Riem,G,scalar=curvature(g,X,Gamma)
    # Smooth chart on the annulus. Scalar is a local phase lift.
    tau=w*t
    q=s.Matrix([tau.diff(x) for x in X])
    T=b*(q*q.T-g*(q.T*gi*q)[0]/2)
    Box=sum(gi[i,j]*(tau.diff(X[i],X[j])-sum(Gamma[m][i][j]*q[m] for m in range(4))) for i,j in product(range(4),repeat=2))
    assert vanishes(Box) and vanishes(div(gi*T*gi,Gamma,X))
    assert vanishes(gi*G*r**2-s.diag(1/A-1,3/A-1,1/A,1/A))
    residual=gi*(G-k*T)
    # A diagonal variation preserving the spatial determinant to first order.
    coframe=s.diag(1,1,r,r*s.sin(th))
    variation=coframe*s.diag(0,A,-s.Rational(1,2),-s.Rational(1,2))*coframe.T
    assert vanishes(s.trace(gi*variation))
    assert vanishes(s.trace(residual*gi*variation)-(2/A-1)/r**2)
    print('static trace-free diagonal test forces A=2')
    solved={A:2,B:k*b*w**2}
    assert vanishes(residual.subs(solved))
    assert vanishes(scalar.subs(solved)+1/r**2)
    tidal=g[0,0]*Riem(0,2,0,2)/(-g[0,0]*g[2,2])
    assert vanishes(tidal.subs(solved)-1/(2*r**2))
    P=s.diag(0,0,gi[2,2],gi[3,3])
    assert vanishes(div(P,Gamma,X)-s.Matrix([0,-2/(A*r),0,0]))
    print('2D spherical patch has nonzero normal divergence')
    print('phase equation, source conservation, full Einstein tensor, R=-1/R^2, angular tide=1/(2R^2) passed')
    # Both radial roots. Evaluate the unreduced Einstein principal symbol.
    C=B*r**2*g[1:,1:].inv()
    for sign in [-1,1]:
        kcov=s.Matrix([-om,sign*s.sqrt(A/B)*om/r,0,0])
        k2=(kcov.T*gi*kcov)[0]
        assert vanishes(k2)
        assert vanishes((kcov[1:,:].T*C*kcov[1:,:])[0]-om**2)
        e=s.Matrix([0,0,r,0])
        f=s.Matrix([0,0,0,r*s.sin(th)])
        screens=[e*e.T-f*f.T,e*f.T+f*e.T]
        assert s.Matrix.hstack(*(pack(m) for m in screens)).rank()==2
        for H in screens:
            tr=s.trace(gi*H)
            V=H*gi*kcov
            assert vanishes(tr) and vanishes(V) and vanishes(s.trace(P*H))
            lin2=k2*H+tr*kcov*kcov.T-kcov*V.T-V*kcov.T-g*(tr*k2-(kcov.T*gi*V)[0])
            assert vanishes(lin2)
    print('both radial null roots and two independent area-preserving tensor principal amplitudes passed')

def check_static_exception():
    # Einstein static product, spacetime -dt^2+a^2 dOmega_3^2, Lambda=3/a^2.
    t,r,th,ph=X=s.symbols('t chi theta phi',positive=True)
    a=s.Symbol('a',positive=True)
    g=s.diag(-1,a**2,a**2*s.sin(r)**2,a**2*s.sin(r)**2*s.sin(th)**2)
    Gamma=connection(g,X)
    Riem,G,scalar=curvature(g,X,Gamma)
    E=G+3*g/a**2
    assert vanishes(E-2*(g+s.diag(1,0,0,0))/a**2) and E!=s.zeros(4)
    assert vanishes(div(g.inv()*E*g.inv(),Gamma,X))
    print('nonzero conserved pressure residual at fixed spatial volume passed')

if __name__=='__main__':
    check_jacobian()
    check_lapse_shift()
    check_source()
    check_static_exception()
