"""Exact nonlinear phase beam and two-profile metric test."""
from pathlib import Path
import runpy
import sympy as s

gravity=runpy.run_path(str(Path(__file__).with_name('check_gravity.py')))
connection,curvature,div,vanishes=[gravity[k] for k in ('connection','curvature','div','vanishes')]
u,v,x,y=X=s.symbols('u v x y',real=True)
k,b=s.symbols('kappa b',positive=True)
phase=s.Function('tau')(u)
flux=b*phase.diff(u)**2
H=s.Function('H')(u,x,y)
m=s.zeros(4)
m[0,1]=m[1,0]=-1
m[2,2]=m[3,3]=1
U=s.diag(1,0,0,0)
V=s.diag(0,1,0,0)
g=m+H*U
gi=g.inv()
Gamma=connection(g,X)
Riem,G,scalar=curvature(g,X,Gamma)
q=s.Matrix([phase.diff(i) for i in X])
T=b*(q*q.T-g*(q.T*gi*q)[0]/2)
assert g.det()==-1 and vanishes(scalar)
assert vanishes(T-flux*U)
assert vanishes(sum((gi*q)[i].diff(X[i]) for i in range(4)))
assert vanishes(div(gi*T*gi,Gamma,X))
L=H.diff(x,2)+H.diff(y,2)
assert vanishes(G+L*U/2)
E=G-k*T
assert vanishes(gi*E*gi-(-L/2-k*flux)*V)
assert vanishes(s.trace(U*gi*E*gi)) and vanishes(s.trace(V*gi*E*gi)+L/2+k*flux)
print('arbitrary H: source equations, conservation, Einstein tensor, blind U and detecting V variations passed')

plus=s.Function('a_plus')(u)
cross=s.Function('a_cross')(u)
gain,alpha=s.symbols('lambda alpha',nonzero=True)
W=((-k*flux/2)*(x*x+y*y)+plus*(x*x-y*y)+2*cross*x*y)/gain
sol=alpha*phase.diff(u)**2+gain*W
assert vanishes(E.subs(H,sol).doit())
tidal=s.Matrix(2,2,lambda i,j:sum(g[0,a]*Riem(a,i+2,0,j+2) for a in range(4)))
assert vanishes(tidal+s.hessian(H,(x,y))/2)
read=tidal.subs(H,sol).doit()
assert vanishes(read-s.Matrix([[k*flux/2-plus,-cross],[-cross,k*flux/2+plus]]))
assert vanishes(read.trace()-k*flux)
assert vanishes((read[1,1]-read[0,0])/2-plus) and vanishes(read[0,1]+cross)
print('mixed solution: arbitrary source profile, two exact curvature amplitudes, trace and inverse passed')

# t,z,x,y coframe, u=(t-z)/sqrt(2), v=(t+z)/sqrt(2)
J=s.Matrix([[1,-1,0,0],[1,1,0,0],[0,0,s.sqrt(2),0],[0,0,0,s.sqrt(2)]])/s.sqrt(2)
gt=J.T*g*J
h=gt[1:,1:]
beta=h.inv()*gt[1:,0]
n= -gt[0,0]+(beta.T*h*beta)[0]
assert vanishes(n-2/(2+H)) and vanishes(beta-s.Matrix([-H/(2+H),0,0]))
P=s.Matrix([[0,0],[1,0],[0,1]])
C=n*h.inv()
assert vanishes(n**2*(P.T*C.inv()*P).det()-1)
assert vanishes(h.det()-1-H/2)
assert vanishes((J.T*U*J)[1:,1:][1:,1:]) and vanishes((J.T*V*J)[1:,1:][1:,1:])
assert not vanishes(s.trace(J.T*V*J))
Et=s.diag(1,0,0,0)
dt2=J*Et*J.T
assert vanishes(s.trace(dt2*gi*E*gi)-E[0,0]/2)
f=s.symbols('f')
Wfull=s.Matrix(4,4,lambda i,j:s.Symbol('w%d%d'%(min(i,j),max(i,j))))
def lap(W):
    return s.diag(*(W*s.ones(4,1)))-W
assert lap(Wfull+f*Et)==lap(Wfull)
assert (gt+f*Et)[1:,1:]==h
assert vanishes((gt+f*Et)[0,0]-gt[0,0]-f)
print('time self-weight: both determinants and graph Laplacian unchanged, residual projection E_uu/2 passed')
print('same chart: nonzero shift, lapse, patch determinant, spatial determinant and two lifts passed')
