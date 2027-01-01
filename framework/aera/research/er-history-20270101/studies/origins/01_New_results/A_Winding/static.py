"""Linear response inverse at the three-mark control. Exact rational and symbolic checks."""
from winding import s,r,P,T,dyad,flat,to_sym
if not __debug__:raise RuntimeError('Enable assertions')
H=r.row_join(P[:,0])
C=H.T*H
A=(T*dyad(H)).T
R=A.col_join(s.ones(1,24))
assert R.rank()==7
J=R.T*(R*R.T).inv()[:,:6]
assert A*J==s.eye(6) and s.ones(1,24)*J==s.zeros(1,6)
print('rank [cone; sum] = 7. Six cone entries accessible at zero total memory change.')
a=s.Symbol('alpha',real=True,nonzero=True)
Id=s.eye(3)
def back(h00,g,b):
    dn=-h00
    dC=dn*Id-g
    dm=-s.trace(g)/(2*a)
    db=b
    n1=(s.trace(dC)-2*a*dm)/3
    assert s.simplify(n1-dn)==0 and (n1*Id-dC-g).applyfunc(s.simplify)==s.zeros(3)
    return dC,dm,db
for j in range(10):
    q=s.eye(10)[:,j]
    g=to_sym(q[1:7,0])
    dc,dm,db=back(q[0],g,q[7:,0])
    assert db==q[7:,0]
    assert to_sym(A*(J*q[1:7,0]))==g
print('all 10 columns of the conditional local metric inverse verified')
dc,dm,db=back(1,Id,s.zeros(3,1))
assert dc==-2*Id and dm==-s.Rational(3,2)/a and db==s.zeros(3,1)
p=J*flat(-2*C)
assert sum(p)==0 and to_sym(A*p)==-2*C
print('static target per unit h00 has delta C = -2 C and delta log density = -3/(2 alpha)')
# Linear Einstein tensor for h=b cos(2x) I4 about diag(-1,1,1,1).
x,b=s.symbols('x b',real=True)
eta=s.diag(-1,1,1,1)
h=b*s.cos(2*x)*s.eye(4)
def der(z,i,j):return z.diff(x,2) if i==j==1 else s.S.Zero
Ric=s.Matrix(4,4,lambda i,j:(der(h[1,j],1,i)+der(h[1,i],1,j)-h[i,j].diff(x,2)-der(s.trace(eta*h),i,j))/2)
G=Ric-eta*s.trace(eta*Ric)/2
assert G==s.diag(4*b*s.cos(2*x),0,0,0) and -h[0,0].diff(x,2).subs(x,0)/2==2*b
print('linearized G00 = 4 b cos(2 x), all other entries zero. Crest tidal entry = 2 b.')
# Independent static Green function with two bridge marks and one internal mark.
import numpy as np
from winding import B,edges
d=np.eye(33)[:,[31,32,0]]
e=np.ones(24)/np.sqrt(24)
l,V=np.linalg.eigh(np.array(C,float))
Q=(V*l**(-.5))@V.T
for direction in [[1,0,0],[0,1,0],[0,0,1],[1,-2,3]]:
    n=np.array(direction)/np.linalg.norm(direction)
    err=[]
    for t in [.08,.04,.02]:
        k=t*Q@n
        G=np.array(B*B.T,complex)
        for (i,j),angle in zip(edges,d@k):
            G[i,j]=-np.exp(1j*angle);G[j,i]=G[i,j].conjugate()
        val=e@np.linalg.solve(G,e)
        assert abs(val.imag)<1.e-7
        err.append(abs(t**2*val.real/24-1))
    print('static inverse scaled errors',direction,*[format(x,'.3g') for x in err])
    assert err[2]<.09*err[0] and err[2]<.0002
