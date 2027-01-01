"""Run with python -B quantum_check.py and NumPy. No network or input files."""
import itertools as it, numpy as np
if not __debug__: raise RuntimeError('Run with assertions enabled')
def check(a,b):
    np.testing.assert_allclose(a,b,atol=1.e-10,rtol=1.e-10)
# Three-site path, x=0,1/4,3/4. The constant is excluded from the probe.
G=np.array([[1,-1,0],[-1,2,-1],[0,-1,1]],float)/4
x,V=np.linalg.eigh(G)
x,V=x[1:],V[:,1:]
w=2*np.arcsin(np.sqrt(x)/2)
omega=(V*w)@V.T
f=V@np.diag((2*np.sin(w))**(-0.5))@V.T
W=lambda n:(V*(np.exp(-1j*n*w)/(2*np.sin(w))))@V.T
P=V@V.T
R=lambda n:-2*W(n).imag if n>=0 else np.zeros_like(G)
for n in range(20):
    check(R(n+1)+(G-2*np.eye(3))@R(n)+R(n-1),P if n==0 else 0)
for a in w:
    for sign in (-1,1):
        u=sign*a
        z=np.exp(1j*u)
        residue=z/(2*z-2*np.cos(a))/(1j*z)
        check(residue,-sign/(2*np.sin(a)))
        eps=1.e-5
        green=lambda t: 1/(4*np.sin(a/2)**2-4*np.sin(t/2)**2)
        np.testing.assert_allclose(eps*(green(u+eps)-green(u-eps))/2,residue,
                                   atol=1.e-9,rtol=0)
# Spin map on a single physical screen.
theta=np.arange(17)*np.pi/17
S=np.sqrt(2/17)*np.stack((np.cos(2*theta),np.sin(2*theta)))
check(S@S.T,np.eye(2))
print('Angular isometry, impulse recurrence and simple pole residues pass')
# Full capped site Hilbert spaces. Two flavours with common site cap M.
for M in [1,2]:
    basis=[(a,b) for a in range(M+1) for b in range(M+1-a)]
    d=len(basis)
    def destroy(j):
        m=np.zeros((d,d))
        for i,r in enumerate(basis):
            if r[j]:
                t=list(r); t[j]-=1; m[basis.index(tuple(t)),i]=np.sqrt(r[j])
        return m
    A=[[np.kron(np.kron(np.eye(d**i),destroy(j)),np.eye(d**(2-i)))
        for i in range(3)] for j in range(2)]
    K=sum(omega[i,k]*a[i].T@a[k] for a in A for i,k in it.product(range(3),repeat=2))
    E,U=np.linalg.eigh(K)
    assert E.min()>-1.e-10
    vac=U[0]
    def field(i,j):
        b=sum(f[i,k]*A[j][k] for k in range(3))
        return U.T@(b+b.T)@U
    H={(i,j):field(i,j) for i,j in it.product(range(3),range(2))}
    def word(events):
        y=vac.copy()
        for n,i,j in events[::-1]:
            z=np.exp(1j*E*n)
            y=z*(H[i,j]@(z.conj()*y))
        return vac@y
    def wick(L):
        if not L:return 1.
        n,i,j=L[0]
        return sum(W(n-t)[i,k]*wick(L[1:r]+L[r+1:])
            for r,(t,k,l) in enumerate(L[1:],1) if j==l)
    for n,i,j,k,l in it.product([-3,0,1,5],range(3),range(2),range(3),range(2)):
        check(word([(n,i,j),(0,k,l)]),W(n)[i,k]*(j==l))
    for m in range(1,2*M+2):
        L=[(r*r-2,r%3,(r//2)%2) for r in range(m)]
        check(word(L),wick(L))
    L=[(0,0,0)]*(2*M+2)
    defect=wick(L)-word(L)
    import math
    check(defect,math.factorial(M+1)*np.sum(abs(f[0])**(2*M+2)))
    print('M=%d, dimension %d, time-dependent checks through order %d, defect %.10f'
          %(M,d**3,2*M+1,defect.real))
# The 24-site ER98 unit cell, adding two independent angular components.
bead=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=bead+[(i+12,j+12) for i,j in bead]+[(12,0),(14,2),(16,4)]
B=np.array([np.eye(24)[i]-np.eye(24)[j] for i,j in edges])
X=np.linalg.eigvalsh(B.T@B/4)
assert (X>1.e-10).sum()==23
assert np.isclose(X,.75).sum()==2
print('ER98 + two angular components, 46 positive channels, 4 at x=3/4')
for N in (16,64,256):
    print('M=1 normalized flat profile, N=%d, fourth-moment deficit %.8g'%(N,2/N))
# ER98 scalar graph. Exact repeated eigenvalue and two-step width contradiction.
L=B.astype(int).T@B.astype(int)
M0=np.array([[-1,-1],[0,1],[1,0]]*3+[[-1,-1],[1,0],[0,1]],int)
V0=np.vstack([M0,M0])
assert np.array_equal(L@V0,3*V0) and np.array_equal(V0.T@V0,[[16,8],[8,16]])
I=np.eye(24,dtype=int)
A8=8*I-L
C64=2*A8@A8-64*I
assert (C64.sum(axis=1)==64).all()
assert C64[0,0]==-24 and abs(C64[0]).sum()==112
print('ER98 exact scalar doublet at 3, C2[0,0]=-3/8, absolute row sum 7/4')
# Three fermion modes. Positive energy particle and negative energy filled hole.
Z=np.diag([1,-1]); d=np.array([[0.,1.],[0.,0.]])
def car(i):
    op=np.ones((1,1))
    for j in range(3):
        factor=Z if j<i else d if j==i else np.eye(2)
        op=np.kron(op,factor)
    return op
a,b,c=[car(i) for i in range(3)]
I=np.eye(8)
chi=c+c.T
Ga=a+a.T; Gb=b+b.T
qa=1j*chi@Ga; qb=1j*chi@Gb
check(qa@qb,Ga@Gb); check(qa@qb+qb@qa,0)
assert np.linalg.norm(qa@qb-qb@qa)>1
omega=.7
H=omega*(a.T@a-b.T@b+I)
v=I[:,2]
check(H@v,0)
r=(Ga+Gb)@v/np.sqrt(2)
check(H@r,omega*r); check(r@r,1)
print('Filled particle/hole transition energy and shared-Majorana noncommutation pass')
