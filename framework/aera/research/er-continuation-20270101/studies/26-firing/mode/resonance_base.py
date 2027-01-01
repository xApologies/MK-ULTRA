# Derived from aera_ER_Three_Cases.zip, stability/check_resonance.py.
# This copy additionally exposes eigenvectors, pairings and the triple derivative.
"""Exact D2 internal resonance certificate. No trajectory or physical parameter selection.
Run with assertions enabled and SymPy. Integer/rational enclosures throughout.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt
from functools import lru_cache
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')

class Interval:
    """Closed rational intervals. The sole irrational operation encloses sqrt by integer squares."""
    def __init__(self,a,b=None):
        self.l=F(a); self.h=F(a if b is None else b)
        assert self.h>=self.l
    def __neg__(self):return Interval(-self.h,-self.l)
    def __add__(self,r):
        if isinstance(r,Complex):return NotImplemented
        r=I(r);return Interval(self.l+r.l,self.h+r.h)
    __radd__=__add__
    def __sub__(self,r):return self+(-r)
    def __rsub__(self,r):return r+(-self)
    def __mul__(self,r):
        if isinstance(r,Complex):return NotImplemented
        r=I(r)
        p=[a*b for a in (self.l,self.h) for b in (r.l,r.h)]
        return Interval(min(p),max(p))
    __rmul__=__mul__
    def __pow__(self,k):
        assert type(k)==int and k>=0
        z=Interval(1)
        for j in range(k):z=z*self
        return z
    def __truediv__(self,r):
        r=I(r); assert r.nz()
        return self*Interval(1/r.h,1/r.l)
    def nz(self):return self.l>0 or self.h<0
    def sqrt(self):
        assert self.l>=0
        u=10**18
        a=isqrt(int(self.l*u*u)); b=isqrt(int(self.h*u*u))+1
        assert a*a<=self.l*u*u<=self.h*u*u<=b*b
        return Interval(F(a,u),F(b,u))
def I(x):return x if isinstance(x,Interval) else Interval(x)
class Complex:
    def __init__(self,x,y=0):self.x=I(x);self.y=I(y)
    def __neg__(self):return Complex(-self.x,-self.y)
    def __add__(self,r):
        r=Z(r);return Complex(self.x+r.x,self.y+r.y)
    __radd__=__add__
    def __sub__(self,r):return self+(-r)
    def __rsub__(self,r):return r+(-self)
    def __mul__(self,r):
        r=Z(r);return Complex(self.x*r.x-self.y*r.y,self.x*r.y+self.y*r.x)
    __rmul__=__mul__
    def conj(self):return Complex(self.x,-self.y)
def Z(x):return x if isinstance(x,Complex) else Complex(x)

# Algebraic section through the dimensionless parameter plane. No input to the D2 force.
X=F(49,50)
Y=Interval(F(1170429537619,10**12),F(1170429537621,10**12))
B=(1-X)*(1+2/X-Y*(1+X))
assert B.l>0 and (Y*X**3).l>1
y,t,z=S.symbols('y t z')
def blocks(s):
    P=S.Matrix([[0,0,s],[1,0,0],[0,1,0]])
    D=S.eye(3)-P.T;M=S.diag(-P,P)
    L=D.T*S.diag(1,S.Rational(X*X),1)*D/3
    J=2*D.T*S.diag(1,0,-1)
    E=S.diag(1-X+2*y,2*y*X*X-2*(1-X)/X,1-X+2*y)
    return M,L,J,E
def poly(s):
    M,L,J,E=blocks(s)
    b=(1-X)*(1+2/X-y*(1+X))
    # Similarity rescale the two off-diagonal blocks to remove sqrt(b/3).
    G=L.row_join(J).col_join((J.T*b/3).row_join(E))
    Q=z*M+M.T/z+G-2*S.eye(6)
    p=S.Poly(S.expand(z**6*M.det()*Q.det(method='berkowitz')),z)
    assert p.degree()==12 and p.LC()==1
    for i in range(6):assert p.nth(i)==p.nth(12-i)
    C=[2,t]
    for i in range(5):C.append(S.expand(t*C[-1]-C[-2]))
    P=S.Poly(S.expand(p.nth(6)+sum(C[i]*p.nth(6+i) for i in range(1,7))),t,y)
    if s==1:P=P.exquo(S.Poly(t+2,t,y))
    assert P.degree(t)==(5 if s==1 else 6) and P.LC()==1
    return P
def evaluate(poly,a,b):
    return sum(F(c)*I(a)**j*I(b)**k for (j,k),c in poly.terms())
ep,op=poly(1),poly(-1)
centers=[-1550915030,-1005780156,-284159630,1854062965,1999991851,
         -1884715952,-1763839127,64506770,354944177,670138023,1572166108]
roots=[Interval(F(k-1,10**9),F(k+1,10**9)) for k in centers]
for i,r in enumerate(roots):
    assert -2<r.l<r.h<2
    for s in roots[:i]:assert (r-s).nz()
    P=ep if i<5 else op
    assert (evaluate(P,r.l,Y)*evaluate(P,r.h,Y)).h<0, i
print('PASS 11 disjoint real root intervals inside (-2,2) over the entire y bracket')
def cut(P,r,Yend):
    a,b=r.l,r.h
    for i in range(25):
        c=(a+b)/2
        if evaluate(P,c,Yend).l==0:return I(c)
        if (evaluate(P,a,Yend)*evaluate(P,c,Yend)).h<0:b=c
        else:a=c
    assert (evaluate(P,a,Yend)*evaluate(P,b,Yend)).h<0
    return Interval(a,b)
def detuning(p):return cut(op,roots[9],p)**2-2-cut(ep,roots[0],p)
def derivative(P,r):return -evaluate(P.diff(y),r,Y)/evaluate(P.diff(t),r,Y)
assert detuning(Y.l).l>0 and detuning(Y.h).h<0
dv=2*roots[9]*derivative(op,roots[9])-derivative(ep,roots[0])
assert dv.h<-1
print('PASS internal resonance by sign crossing with derivative below -1')
for i,j,k in combinations_with_replacement(range(11),3):
    if (i,j,k)==(0,9,9):continue
    a,b,c=(roots[l] for l in (i,j,k))
    if i==k:
        assert (a-2).nz() and (a+1).nz()
    else:assert (a*a+b*b+c*c-a*b*c-4).nz(),(i,j,k)
print('PASS all other quadratic resonance triples excluded')
# Hermitian pencil at a unit root. q is a column of the adjugate.
def cofactor_column(Q,k):
    @lru_cache(None)
    def det(rows,cols):
        if not rows:return Complex(1)
        return sum((-1)**j*Q[rows[0]][c]*det(rows[1:],cols[:j]+cols[j+1:]) for j,c in enumerate(cols))
    def omit(i):return tuple(k for k in range(6) if k!=i)
    return [(-1)**(i+k)*det(omit(k),omit(i)) for i in range(6)]
rec={}
def pair(s,lam,pivot):
    M,L,J,E=blocks(s)
    m=(B/3).sqrt()
    G=L.row_join(J).col_join(J.T.row_join(E))
    def val(i,j):
        p=S.Poly(G[i,j],y)
        q=sum(F(c)*Y**k for (k,),c in p.terms())
        return q*m if (i<3)!=(j<3) else q
    Q=[[lam*int(M[i,j])+lam.conj()*int(M[j,i])+val(i,j)-2*int(i==j) for j in range(6)] for i in range(6)]
    q=cofactor_column(Q,pivot)
    assert q[pivot].x.nz()
    K=lam*sum(q[i].conj()*q[j]*int(M[i,j]) for i in range(6) for j in range(6))
    assert K.y.l>0
    rec[s]=(q,K.y)
    return [q[0]-q[1],q[1]-q[2],q[2]-s*q[0]],q[3:]
mu=Complex(roots[9]/2,(4-roots[9]**2).sqrt()/2)
nu=mu.conj()*mu.conj()
a,d=pair(-1,mu,0);c,f=pair(1,nu,3)
r=[1,X,1];g=[3*(B/3).sqrt(),0,-3*(B/3).sqrt()]
third=sum((r[j]*(f[j]*a[j]*a[j]+2*d[j]*a[j]*c[j])+
           g[j]*(d[j]*d[j]*c[j]+2*f[j]*d[j]*a[j]))*F(2,3)+
           6*Y*r[j]*d[j]*d[j]*f[j] for j in range(3))
assert third.x.nz() or third.y.nz()
pair_ts=(a,d,c,f,third,mu,nu,B,roots,rec)
print('PASS positive signed pairings and nonzero third derivative for odd, odd, even')

# Independent Taylor coefficient checks. The symbols are formal analysis variables.
G,R,a,c,d,f,l,m=S.symbols('G R a c d f l m')
V=(R+l*d+m*f)**2*(G+l*a+m*c)**2/6+y*(R+l*d+m*f)**4/4
pred=2*(R*(f*a*a+2*d*a*c)+G*(d*d*c+2*f*d*a))/3+6*y*R*d*d*f
assert S.expand(V.diff(l,l,m).subs({l:0,m:0})-pred)==0
K,J,T=S.symbols('K J T',positive=True)
scaleA=T/S.sqrt(8*K*J);scaleB=T/(2*K)
assert S.simplify(T/(2*K*scaleB))==1
assert S.simplify(T*scaleB/(4*J*scaleA**2))==1
L,u1,u2=S.symbols('L u1 u2',real=True)
# Through degree two the new twice-phase factor is needed only through degree one.
Brot=(1-2*S.I*u2)*(L+u1+S.I*u2+L*L)
Lnew=L+L*(L+u1)
pred=(1-L)*u1+S.I*(1-2*L)*u2+2*u2**2-2*S.I*u1*u2
assert S.expand(Brot-Lnew-pred)==-2*S.I*u2*L**2
assert S.expand((2*u2**2)**2+(2*u1*u2)**2-4*u2**2*(u1*u1+u2*u2))==0
print('PASS cubic contraction, resonant coordinate scaling and quadratic phase correction')
