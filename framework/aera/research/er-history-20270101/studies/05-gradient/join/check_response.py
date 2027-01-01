"""Symbolic component and recurrence checks, without empirical inputs or calibration."""
import sympy as S
from itertools import permutations
I=S.eye(3)
one=S.ones(4,1)
a,b,c,u,w,R,t,z,r,H=S.symbols('a b c u w R t z r H',positive=True)
def ok(M):
    if isinstance(M,S.MatrixBase):assert all(S.simplify(e)==0 for e in M),M
    else:assert S.simplify(M)==0,M
vs=[S.Matrix(v)/S.sqrt(3) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
N=S.Matrix.hstack(*vs)
ok(N*N.T-4*I/3)
ok(N*one)
def skew(v):
    x,y,z=v
    return S.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
def rot(v):
    return (I+3*v*v.T+S.sqrt(15)*skew(v))/4
Os=list(map(rot,vs))
for O in Os:
    ok(O*O.T-I)
    ok(O.det()-1)
ok(sum(Os,S.zeros(3))-2*I)
def Q(d):
    return sum((p*(v*v.T-I/3) for p,v in zip(d,vs)),S.zeros(3))
d=S.Matrix([a,b,c,-a-b-c])
Z=Q(d)
for i,v in enumerate(vs):ok(v.dot(Z*v)-8*d[i]/9)
ok(S.trace(Z**2)-8*d.dot(d)/9)
D=sum((p*O for p,O in zip(d,Os)),S.zeros(3))
ok((D+D.T)/2-3*Z/4)
ok(S.Matrix([Z[i,i] for i in range(3)]))
cnt=0
for perm in permutations(range(4)):
    Nm=S.Matrix.hstack(*(vs[j] for j in perm))
    A=S.Rational(3,4)*Nm*N.T
    if A.det()!=1:continue
    ok(A*N-Nm)
    ok(A*Z*A.T-Q([d[perm.index(j)] for j in range(4)]))
    cnt+=1
assert cnt==12
def screen(v,x):
    P=I-v*v.T
    M=P*Q(x)*P
    return M-P*S.trace(M)/2
basis=[S.eye(4)[:,i]-S.eye(4)[:,3] for i in range(3)]
for v,k in [(I[:,0],1),(vs[3],2),((I[:,1]+I[:,0])/S.sqrt(2),2)]:
    assert S.Matrix.hstack(*(screen(v,x).reshape(9,1) for x in basis)).rank()==k
L=(4*S.eye(4)-one*one.T)/3
ok((S.eye(4)-u*L)*d-(1-4*u/3)*d)
print('Tetrahedron, 12 proper rotations, exposure map, inverse, ranks and input evolution verified')
# cofactor expansion and projected angular load
Y=S.Matrix([[a,b,c],[b,w,u],[c,u,-a-w]])
B=I/2+z*Y
s=2/R
F=s**2*(B.cofactor_matrix()-B)
ok(F.subs(z,0)+I/R**2)
ok(F.diff(z).subs(z,0)+3*s**2*Y/2)
ok(S.trace(F.T*F).expand().coeff(z,2)-S.Rational(5,2)*s**4*S.trace(Y**2))
G=F.T*F
moment=-8*S.pi*(G-I*S.trace(G)/3)/15
ok(moment.diff(z).subs(z,0)*S.Rational(3,4)+3*S.pi*s**3*Y/(5*R))
ok(S.diff(S.Rational(5,2)*a*s**4*z**2+H*s**2*(z-1)**2,z).subs(z,H/(H+10*a/R**2)))
print('Homogeneous Hessian, selected connection and curvature moment verified')
def conv(n,q):return sum(q**(n-j-1)*r**j for j in range(n))
def out(n):return u*conv(n,t)+w*conv(n,z)
mom=[]
for n in range(8):
    ok((t-r)*conv(n,t)-(t**n-r**n))
    if n:ok(conv(n,r)-n*r**(n-1))
    mn=S.cancel((out(n+1)-r*out(n))/out(1))
    ok(mn-(u*t**n+w*z**n)/(u+w))
    mom.append(mn)
ok(mom[2]-mom[1]**2-u*w*(z-t)**2/(u+w)**2)
ok(conv(3,t)-r*conv(2,t)-(conv(2,t)-r)**2)
for k in range(5):
    for i in range(8-k):
        ok(sum((-1)**j*S.binomial(k,j)*mom[i+j] for j in range(k+1))-
           (u*t**i*(1-t)**k+w*z**i*(1-z)**k)/(u+w))
ok(S.Matrix(3,3,lambda i,j:mom[i+j]).det())
ok(r+1/r-2-(1-r)**2/r)
print('Filter recurrence, equal rates, variance, finite differences, Hankel rank and free-wave residual verified')
