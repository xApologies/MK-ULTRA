"""Exact identities for the fixed three-bond mismatch, repeated twice."""
import sympy as s

def zero(q):
    if isinstance(q,s.MatrixBase):
        for t in q:zero(t)
    else:assert s.simplify(s.expand(q))==0,q

A,B,C,m,z,t=s.symbols('A B C m z t',real=True)
L=s.Matrix([[A+C,-A,-C],[-A,A+B,-B],[-C,-B,B+C]])
S=A+B+C
d2=((A-B)**2+(B-C)**2+(C-A)**2)/2
zero((t*s.eye(3)-L).det()-t*((t-S)**2-d2))
big=s.zeros(6)
for j,w in enumerate([A,B,C]*2):
    i=(j+1)%6
    big[i,i]+=w
    big[j,j]+=w
    big[i,j]=big[j,i]=-w
P=s.eye(3).col_join(s.eye(3))
zero(big*P-P*L)
x,y,b,c,lo,hi=s.symbols('x y b c lo hi')
old=s.Matrix([b,c])
now=s.Matrix([x,y])
new=s.diag(2-lo,2-hi)*now-old
def det(U,V):return U[0]*V[1]-U[1]*V[0]
zero(det(now,new)-det(old,now)+(hi-lo)*x*y)
# Oriented orthonormal frame of the triangle's zero-mean plane.
e=s.Matrix([1,-1,0])/s.sqrt(2)
f=s.Matrix([1,1,-2])/s.sqrt(6)
zero(e.cross(f)-s.ones(3,1)/s.sqrt(3))
Q=e.row_join(f)
H0,H,H1=[Q*r for r in (old,now,new)]
V=(H1-H0)/2
K=[A,B,C]
J=[]
for i in range(3):
    j=(i+1)%3
    zero(H[i]*H1[j]-H[j]*H1[i]-det(now,new)/s.sqrt(3))
    J.append(K[i]*(H[i]-H[j])*(V[i]+V[j])/2)
zero(sum(a/k for a,k in zip(J,K))-s.sqrt(3)*(det(now,new)+det(old,now))/4)
# Independently verify the three original local balances without any frame restriction.
Y=s.Matrix(s.symbols('Y:3'))
X=s.Matrix(s.symbols('X:3'))
Z=2*X-Y-L*X
V=(Z-Y)/2
def current(i):
    j=(i+1)%3
    return K[i]*(X[i]-X[j])*(V[i]+V[j])/2
def energy(i,W,R):
    E=(R[i]-W[i])**2/2
    for j in range(3):
        if j!=i:E-=L[i,j]*(W[i]-W[j])*(R[i]-R[j])/4
    return E
for i in range(3):
    zero(energy(i,X,Z)-energy(i,Y,X)+current(i)-current((i-1)%3))
print('PASS lifted Laplacian, spectral split, determinant drift, weighted mean and local currents')
th,ph,sl,sh,w1,w2=s.symbols('th ph sl sh w1 w2',real=True)
beat=-s.cos(th)*s.sin(ph)*sh+s.cos(ph)*s.sin(th)*sl
assert s.trigsimp(beat-((sl+sh)*s.sin(th-ph)+(sl-sh)*s.sin(th+ph))/2)==0
assert s.trigsimp(s.expand_trig(2*s.sin(w1+w2)*s.sin(w2-w1)-s.cos(2*w1)+s.cos(2*w2)))==0
assert s.trigsimp(s.expand_trig(s.cos(th)*s.cos(ph+t)-s.cos(ph)*s.cos(th+t)-s.sin(t)*s.sin(th-ph)))==0
print('PASS beat formula, phase split and equal-frequency current criterion')
# The collective changing-strength comparison uses orthonormal plane coordinates.
zero(det(now,new).subs(hi,lo)-det(old,now))
zero(now.dot(now)*old.dot(old)-now.dot(old)**2-det(now,old)**2)
R=s.symbols('R',positive=True)
idx=range(-1,6)
fields={j:s.Matrix([s.Symbol(f'u_{j}'),s.Symbol(f'v_{j}')]) for j in idx}
deltas={j:fields[j+1]-fields[j] for j in range(-1,5)}
zero(sum(fields[j].dot(deltas[j-1]-deltas[j])-deltas[j].dot(deltas[j]) for j in range(5))-
     fields[0].dot(deltas[-1])+fields[5].dot(deltas[4]))
phi=s.symbols('phi',real=True)
X0=s.Matrix([R,0])
X1=s.Matrix([R*s.cos(phi),R*s.sin(phi)])
assert s.trigsimp((X1-X0).dot(X1-X0)-2*R**2*(1-s.cos(phi)))==0
zero(det(X0,X1)-R**2*s.sin(phi))
print('PASS variable common strength, determinant identity, summation endpoints and sharp circular example')
