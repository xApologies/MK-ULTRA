"""Polynomial certificate for the 11 frequency derivatives. No simulated or fitted coupling."""
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')
x,y,t,z,m=S.symbols("x y t z m")
def mode_polynomial(parity):
    P=S.Matrix([[0,0,parity],[1,0,0],[0,1,0]])
    D=S.eye(3)-P.T
    b=(1-x)*(1+2/x-y*(1+x))
    L=D.T*S.diag(1,x*x,1)*D/3
    E=S.diag(1-x+2*y,2*y*x*x-2*(1-x)/x,1-x+2*y)
    J=2*m/S.sqrt(3)*D.T*S.diag(1,0,-1)
    G=L.row_join(J).col_join(J.T.row_join(E))
    M=S.diag(-P,P)
    H=z*M+M.T/z+G-2*S.eye(6)
    assert M.T*M==S.eye(6) and G.T==G
    R=S.Poly(S.expand(H.det(method='berkowitz')*z**6*M.det()),z)
    assert R.degree()==12 and R.LC()==1
    def cf(j):
        assert all(e[0]%2==0 for e in S.Poly(R.nth(j),m).monoms())
        return S.factor(R.nth(j).subs(m**2,b))
    for k in range(6):assert S.cancel(cf(k)-cf(12-k))==0
    w=[2,t]
    for _ in range(5):w.append(S.expand(t*w[-1]-w[-2]))
    f=S.cancel(cf(6)+sum(w[k]*cf(6+k) for k in range(1,7)))
    if parity==1:
        f=S.cancel(f/(t+2))
        target=(t-2)*(t+1)*(t+2*y-2)*(t**2-2*t*y+2*t+4*y**2-8*y+1)
        assert S.cancel(f.subs(t,2)-S.Rational(16,3)*(x-1)**3*(x+2)**2*(x**3*y-1)*(x*x*y+x*y-x-2)/x**3)==0
    else:
        target=(3*t-2)*(t-2*y+2)*(9*t**2+15*t-2)*(t**2+2*t*y-2*t+4*y**2-8*y+1)/27
    assert S.cancel(f.subs(x,1)-target)==0
    assert S.Poly(f,t).LC()==1
    return f
A,B=[mode_polynomial(p) for p in (1,-1)]
assert S.Poly(A,t).degree()==5 and S.Poly(B,t).degree()==6
print('PASS both co-moving characteristic polynomials, uniform direction removed, and elliptic-side factorizations')
# The specialization below is a polynomial identity test outside the physical domain.
# A single nonzero reduction certifies that a rational determinant is not identically zero.
def witness(X,Y,p):
    g=S.Poly(S.expand((A*B).subs(x,X).subs(y,y+Y)),t,y)
    d=11
    coeff=[[0]*(d+1) for _ in range(d+1)]
    for (i,k),a in g.terms():
        num,den=map(int,a.as_numer_denom())
        coeff[i][k]=num*pow(den,-1,p)%p
    poly=[v[0] for v in coeff]
    assert poly[d]==1
    zero=(0,)*d
    one=(1,)+(0,)*(d-1)
    T=(0,1)+(0,)*(d-2)
    def add(*vs):return tuple(sum(col)%p for col in zip(*vs)) if vs else zero
    def scale(b,a):return tuple(b*i%p for i in a)
    def mul(a,b):
        w=[0]*(2*d-1)
        for i,ai in enumerate(a):
            if ai:
                for j,bj in enumerate(b):w[i+j]+=ai*bj
        for i in range(2*d-2,d-1,-1):
            if w[i]:
                for j,ej in enumerate(poly[:d]):w[i-d+j]-=w[i]*ej
        return tuple(v%p for v in w[:d])
    def inverse(a):
        f=S.Poly.from_list(list(reversed(a)),gens=t,modulus=p)
        q=S.Poly.from_list(list(reversed(poly)),gens=t,modulus=p)
        h=S.invert(f,q)
        v=tuple(int(h.nth(i))%p for i in range(d))
        assert mul(a,v)==one
        return v
    inv_der=inverse(tuple((i+1)*poly[i+1]%p for i in range(d)))
    inv_scale=inverse(add(scale(4,one),scale(-1,mul(T,T))))
    def convolution(a,b,k):
        return [add(*(mul(a[i],b[n-i]) for i in range(n+1))) for n in range(k+1)]
    def substitute(a,k):
        r=[zero]*(k+1)
        for row in reversed(coeff):
            out=convolution(a,r,k)
            r=[add(v,scale(row[i],one)) for i,v in enumerate(out)]
        return r
    # Taylor series t(y) in A=Fp[T]/g(T,0), through order d.
    a=[T]+[zero]*d
    for k in range(1,d+1):a[k]=scale(-1,mul(inv_der,substitute(a,k)[k]))
    assert substitute(a,d)==[zero]*(d+1)
    # u=(4-t(y)^2)/(4-T^2). Compute v with v^2 u = 1, v(0)=1.
    u=[one]+[scale(-1,mul(inv_scale,h)) for h in convolution(a,a,d-1)[1:]]
    v=[one]+[zero]*(d-1)
    for k in range(1,d):
        w=convolution(u,convolution(v,v,k),k)[k]
        v[k]=scale(-pow(2,-1,p),w)
    assert convolution(u,convolution(v,v,d-1),d-1)==[one]+[zero]*(d-1)
    der=[scale(k,a[k]) for k in range(1,d+1)]
    mat=S.Matrix(convolution(der,v,d-1))
    return int(mat.det())%p
w=witness(2,0,101)
print('Derivative determinant at the algebraic test point, reduced modulo 101:',w)
assert w
print('PASS generic full derivative rank of the eleven positive eigenangles, orders 1 through 11')
