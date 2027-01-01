"""Symbolic selector and static two-port identities. No numerical parameter choices."""
import sympy as s
w=s.symbols('w0:6',positive=True)
D=s.zeros(6)
for j in range(6):
    D[j,j]=1
    D[j,(j+1)%6]=-1
L=D.T*s.diag(*w)*D
k=1/sum(1/z for z in w[:5])
pot=s.Matrix([1-k*sum(1/w[i] for i in range(j)) for j in range(6)])
assert s.cancel(pot[5])==0
assert all(s.cancel(v)==0 for v in (L*pot-s.Matrix([k+w[5],0,0,0,0,-k-w[5]])))
assert s.cancel(k.diff(w[2])-k**2/w[2]**2)==0
x=s.symbols('x',positive=True)
for weak,check in [((2,5),1/(1+4*x*x)**2),((0,3),x**4/(3*x*x+2)**2)]:
    f=k.diff(w[2]).subs({w[j]:x*x if j in weak else 1 for j in range(6)})
    assert s.cancel(f-check)==0
print('PASS alternate path series response, full Laplacian balance and opposite sensitivity at both phases.')
a,b,p,q,z,sa,sb=s.symbols('a b p q z sa sb',real=True)
gap=lambda r:sa-sb+z*((a-r)**2-(b-r)**2)
assert s.expand(gap(q)-gap(p)+2*z*(a-b)*(q-p))==0
print('PASS R5 difference for two fixed competitors when only the opposite bulk projection changes.')

