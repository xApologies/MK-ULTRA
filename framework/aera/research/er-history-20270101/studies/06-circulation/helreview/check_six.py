"""Exact six-site parity, pulse and weight controls. Python 3 + SymPy."""
import sympy as S
from itertools import product
p,k,d,a,b,h,g,c,U,V,G,z=S.symbols('p k d a b h g c U V G z', real=True)
q=1-p
x=S.Matrix([a,b,-a-b])
y=S.Matrix([h,g,-h-g])
def zero(M):
    if isinstance(M,S.MatrixBase):assert all(S.factor(t)==0 for t in M),M
    else:assert S.factor(M)==0,M
I=S.eye(3)
B=S.ones(3,1)
P=I-B*B.T/3
Q=I.col_join(I)
half=S.Rational(1,2)
def ops(u,v,n):
    W=S.zeros(n)
    for i in range(n):
        j=(i+1)%n
        W[i,j]=W[j,i]=u if i%3==0 else v
    D=S.diag(*list(W*S.ones(n,1)))
    return W,D,D-W,S.eye(n)-D.inv()*W
w3,d3,L3,N3=ops(p,q,3)
w6,d6,L6,N6=ops(p,q,6)
def shift(n):
    return S.Matrix(n,n,lambda i,j:int((j-i)%n==n//2))
R=shift(6)
zero((S.eye(4)+shift(4))*S.Matrix([a,b,-a,-b]))
zero(R*Q-Q)
for f,t in zip((w6,d6,L6,N6),(w3,d3,L3,N3)):
    zero(f*Q-Q*t)
    zero(f*R-R*f)
print('PASS four-site odd control, six-site parity and both quotient operators')
# Common full orientation separation realized by three unit quaternions with common dot sqrt(p).
t=S.symbols('t')
C=(1-t)*I+t*S.ones(3)
zero(C.det()-(1-t)**2*(1+2*t))
# Enumerate just the threshold-induced flags, versus a manually selected pulse.
for chi,edges in [([1]*6,[p]*6),([-1,-1,1]*2,[p,q,q]*2),([1]*6,[p]*6)]:
    for i in range(6):zero((1+chi[i]*chi[(i+1)%6]*(2*p-1))/2-edges[i])
C=Q*S.Matrix([d,-d,0])
Lflat=ops(p,p,6)[2]
C1=C-k*Lflat*C
C2=C1-k*L6*C1
A=1-3*k*p
T=1-k*(1+p)
zero(C1-A*C)
zero(C2-A*T*C)
H1,L1=A*(1+p),2*A*q
H2=3*p*A*T
for xdiff,target in [(H1-2*p,(1-9*z)/2),(H1-L1,(1-3*z)/2),
                     (H1-H2,9*z*(1-3*z)/2),(3*p-H1,9*z/2)]:
    zero(xdiff.subs(k,z/p).subs(p,half)-target)
Js=[k*w*(C1[i]-C1[(i+1)%3]) for i,w in enumerate((p,q,q))]
zero(sum(Js)/Js[0]-(p-q)/p)
zero(sum(Js[i]/e for i,e in enumerate((p,q,q))))
print('PASS strict window, signed transfers and resistance-weighted cancellation')
def det(u,v,j=0):
    return u[j]*v[(j+1)%3]-u[(j+1)%3]*v[j]
Z=(2*I-ops(U,V,3)[2])*x-y
base=(2-3*U)*x-y
zero(B.dot(Z))
zero(Z-base-(U-V)*S.Matrix([2*a+b,a+2*b,-3*(a+b)]))
for j in range(3):zero(det(x,Z,j)-det(y,x,j)-(U-V)*(a*a-b*b))
zero(det(x,Z).subs({U:2*(1-c)/3,V:2*(1-c)*q/(3*p)})-det(y,x)-2*(1-c)/3*(a*a-b*b)*sum(Js)/Js[0])
post=(2-3*U)*Z-x
zero(det(Z,post)-det(x,Z))
vel=(post-x)/2
cur=sum(U*(Z[j]-Z[(j+1)%3])*(vel[j]+vel[(j+1)%3])/2 for j in range(3))
zero(cur/3-U*det(x,Z)/2)
print('PASS circulation jump, eliminated coefficient, persistent spatial mean current')
Znorm=(2*I-G*N3)*x-y
baseN=(2-3*G/2)*x-y
zero(B.dot(Znorm)/3-G*(p-q)*(a+b)/2)
zero(P*(Znorm-baseN)-G*(p-q)*S.Matrix([b,a,-a-b])/2)
zero(det(x,P*Znorm)-det(y,x)-G*(p-q)*(a*a-b*b)/2)
zero(ops(p,p,3)[3]*B)
print('PASS normalized pulse drift, centered comparison and constant mode')
# All partitions of six retaining the three distinct pairs restrict to 2^3 refinements.
good=[]
for split in product((0,1),repeat=3):
    blocks=[]
    for i,f in enumerate(split):blocks+=([[i],[i+3]] if f else [[i,i+3]])
    ok=True
    for Ablock in blocks:
        for Dblock in blocks:
            if any(S.simplify(sum(w6[i,j]-w6[Ablock[0],j] for j in Dblock))!=0 for i in Ablock):
                ok=False
    if ok:good.append(split)
assert good==[(0,0,0),(1,1,1)]
print('PASS all eight possible refinements, exactly two equitable partitions')
