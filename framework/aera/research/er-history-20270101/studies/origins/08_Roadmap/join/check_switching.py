"""Exact low-dimensional checks and a direct finite lattice update. No Monte Carlo."""
from itertools import product
import sympy as s
import numpy as np
a,b,h=s.symbols("a b h",positive=True)
r=a+b
P,Q=[u*(1-s.exp(-r*h))/r for u in [a,b]]
B=s.Matrix([[1-P,P],[Q,1-Q]])
assert B.subs(h,0)==s.eye(2)
assert (B.diff(h)-B*s.Matrix([[-a,a],[b,-b]])).applyfunc(s.simplify)==s.zeros(2)
R=B.subs({h:1,a:s.log(2)/2,b:s.log(2)/2})
assert R==s.Matrix([[3,1],[1,3]])/4
print("Master equation and exact quarter-switch embedding pass")
def T(x):return s.Matrix([[x,-1],[1,0]])
def M(x):return s.Matrix([[x**2,-2*x,1],[x,-1,0],[1,0,0]])
A,C=[s.Rational(j,4) for j in (5,1)]
assert T(A)*T(C).inv()==s.Matrix([[1,1],[0,1]])
F=s.kronecker_product(R.T,s.eye(3))*s.diag(M(A),M(C))
p=F.charpoly().as_poly()
assert p.eval(1)==-s.Rational(3,16)
print(p.as_expr()," roots ",s.nroots(p))
x=s.Matrix([1,0,1,1,0,1])/2
for n in range(1,9):
    S=s.zeros(2)
    for word in product([0,1],repeat=n):
        prob=s.prod(R[j,k] for j,k in zip(word,word[1:]))*s.S.Half
        J=s.eye(2)
        for i in word:J=T([A,C][i])*J
        S+=prob*J*J.T
    v=F**n*x
    assert s.Matrix([S[0,0],S[0,1],S[1,1]])==v[:3,:]+v[3:,:]
print("All 510 short paths weighted and summed exactly across lengths 1 to 8")
for n in [0,4,16,32,64,128]:
    v=F**n*x
    print(n,"expected squared norm",float(sum(v[j] for j in (0,2,3,5))))
# Physical-space stencil test with a separate layer transform
U=np.indices((4,4,4))[0]
z=np.take([1.,0.,-1.,0.],U)
for layer in [1,-1]:
    f=np.stack([z,layer*z])
    for routing,m in [(np.eye(2),3),(np.ones((2,2))/2,7)]:
        L=(f-f[::-1])/2
        for axis,step in product(range(1,4),[-1,1]):
            L+=f-np.einsum("ij,jabc->iabc",routing,np.roll(f,step,axis))
        assert np.array_equal(L,f*(2 if layer==1 else m))
print("Direct 128-site lattice confirms 2/2 visible and 3/7 hidden eigenvalues")
t,y=s.symbols("t y",positive=True)
for d in (1,2,3):
    phase=2*s.asin(y*s.sqrt(d)*s.sin(t/(2*s.sqrt(d))))
    assert s.simplify(phase.series(t,0,5).removeO()-y*t*(1+t*t*(y*y-1/s.Integer(d))/24))==0
print("Axis, plane diagonal and body diagonal low-frequency terms pass")
# Find the common equal-action eigenspaces without a Fourier ansatz.
I=np.eye(4)
adj=np.roll(I,1,axis=0)+np.roll(I,-1,axis=0)
G=sum(np.kron(np.kron(a,b),c) for a,b,c in [(adj,I,I),(I,adj,I),(I,I,adj)])
H=np.array([[.5,-.5],[-.5,.5]])
L=[np.kron(6*np.eye(2)+H,np.eye(64))-np.kron(W,G) for W in (np.eye(2),np.ones((2,2))/2)]
assert np.array_equal(L[0]@L[1],L[1]@L[0])
assert np.linalg.matrix_rank(L[1]-L[0],tol=1.e-10)==44
assert np.linalg.matrix_rank(L[0],tol=1.e-10)==127
print("Paired graph equal-action dimension 84, positive-frequency subspace 83.")
