"""Full rank of the eleven phase derivatives by exact polynomial arithmetic.
The finite-field residues certify a nonzero rational function. They do not
instantiate the physical parameters. Requires Python 3 and SymPy.
"""
import sympy as S
from math import comb
x,y,t,m,z=S.symbols('x y t m z')
gap=(1-x)*(1+2/x-y*(1+x))
def spectral(parity):
    # Frame from D2 on (site deviation, sqrt(I) * edge deviation).
    P=S.Matrix([[0,0,parity],[1,0,0],[0,1,0]])
    D=S.eye(3)-P.T
    U=S.Rational(1,3)
    A=U*D.T*S.diag(1,x*x,1)*D
    C=S.diag(1-x+2*y,2*y*x*x-2*(1-x)/x,1-x+2*y)
    J=2*S.sqrt(U)*m*D.T*S.diag(1,0,-1)
    G=A.row_join(J).col_join(J.T.row_join(C))
    M=S.diag(-P,P)
    Q=z*M+M.T/z+G-2*S.eye(6)
    R=S.Poly(S.expand(Q.det(method='berkowitz')*z**6*M.det()),z)
    assert R.degree()==12 and R.LC()==1
    def cf(j):return S.factor(R.nth(j).subs(m**2,gap))
    for i in range(6):assert S.cancel(cf(i)-cf(12-i))==0
    a=[2,t]
    for _ in range(5):a.append(S.expand(t*a[-1]-a[-2]))
    f=S.cancel(cf(6)+sum(a[i]*cf(6+i) for i in range(1,7)))
    if parity==1:
        assert S.cancel(f.subs(t,-2))==0
        f=S.cancel(f/(t+2))
    assert S.Poly(f,t).LC()==1 and not f.has(m)
    return S.fraction(f)[0]
n=11
def certificate(poly,p,x0,y0):
    # F(x0+s,y0,t) by powers of t then powers of s.
    F=[[0]*(n+1) for _ in range(n+1)]
    for (i,j,k),a in poly.terms():
        c=int(a)*pow(y0,j,p)
        for h in range(min(n,i)+1):
            F[k][h]=(F[k][h]+c*comb(i,h)*pow(x0,i-h,p))%p
    f=S.Poly(sum(row[0]*t**k for k,row in enumerate(F)),t,modulus=p)
    if f.degree()!=n or not f.eval(2) or not f.eval(-2) or S.gcd(f,f.diff()).degree()!=0:
        return None
    # R=Fp[t]/(f). Use coefficient lists in increasing powers.
    red=[int(f.monic().nth(i))%p for i in range(n)]
    def inverse(a):
        b=S.invert(a,f)
        return [int(b.nth(i))%p for i in range(n)]
    def mul(a,b):
        v=[0]*(2*n-1)
        for i,u in enumerate(a):
            if u:
                for j,w in enumerate(b):v[i+j]+=u*w
        for j in reversed(range(n,len(v))):
            c=v[j]%p
            if c:
                for i,u in enumerate(red):v[j-n+i]-=c*u
        return [u%p for u in v[:n]]
    def linear(pairs):
        ans=[0]*n
        for k,w in pairs:
            for j,u in enumerate(w):ans[j]+=k*u
        return [u%p for u in ans]
    def scalar(a):return [a%p]+[0]*(n-1)
    def product(a,b,h):
        return linear((1,mul(a[i],b[h-i])) for i in range(h+1))
    dt=inverse(f.diff())
    d4=inverse(S.Poly(4-t*t,t,modulus=p))
    T=[[0,1]+[0]*(n-2)]
    # Recover T(s) by f_t(T(0)) T_h = -[s^h] F(x0+s,y0,T_{<h}(s)).
    for h in range(1,n+1):
        T.append(scalar(0))
        Y=[scalar(a) for a in F[n][:h+1]]
        for k in reversed(range(n)):
            Y=[linear([(1,scalar(F[k][j])),(1,product(Y,T,j))]) for j in range(h+1)]
        T[h]=linear([(-1,mul(Y[h],dt))])
        assert all(u==scalar(0) for u in Y[:h])
        assert linear([(1,Y[h]),(1,mul(T[h],[((i+1)*F[i+1][0])%p for i in range(n)]))])==scalar(0)
    # E=(4-T(s)^2)/(4-t^2) and G=E^(-1/2), fixed by G(0)=1.
    E=[scalar(1)]+[linear([(-1,mul(d4,product(T,T,h)))]) for h in range(1,n)]
    G=[scalar(1)]
    for h in range(1,n):
        G.append(scalar(0))
        rem=product([product(G,G,j) for j in range(h+1)],E,h)
        G[h]=linear([(-pow(2,-1,p),rem)])
    assert [product([product(G,G,j) for j in range(n)],E,h) for h in range(n)]==[scalar(1)]+[scalar(0)]*(n-1)
    # Row k consists of [s^k] G(s)T'(s) in the basis 1,t,...,t^10.
    deriv=[linear([(i+1,T[i+1])]) for i in range(n)]
    rows=[product(G,deriv,k) for k in range(n)]
    det=int(S.Matrix(rows).det())%p
    return red,det
if __name__=='__main__':
    P=S.Poly(spectral(1)*spectral(-1),x,y,t)
    assert P.degree(t)==n and P.domain==S.ZZ
    p=13
    assert p>n and S.isprime(p)
    i,j=2,2
    c=certificate(P,p,i,j)
    assert c==([3,0,9,9,6,10,4,10,9,3,2],7)
    print('PASS field modulus, x residue, y residue, reduced monic polynomial (without leading term), jet determinant:',p,i,j,c)
