"""Independent exact test of the metric decoder and of the full linear field. x0=ct."""
from pathlib import Path
import json,sys
import sympy as s
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
eye=s.eye(4);eta=s.diag(-1,1,1,1);e=eye[:,0];R=s.Rational
X=lambda a:eye.row_join(a*e)
M=2*s.eye(5)+s.ones(5);v=s.Matrix([-1,0,0,0,1]);N=M+v*v.T/2
assert M!=N and min(N)>0 and X(1)*(N-M)*X(1).T==s.zeros(4)
idx=[(i,j) for i in range(5)for j in range(i,5)]
y=s.Matrix(s.symbols('w:15'))
W=s.Matrix(5,5,lambda i,j:y[idx.index((min(i,j),max(i,j)))])
D=lambda a:X(a)*W*X(a).T
P,Q,U=D(1),D(-1),D(0)
b=(P-Q)*e/2;b[0]/=2;c=(P[0,0]+Q[0,0]-2*U[0,0])/2
assert W==U.row_join(b).col_join(b.T.row_join(s.Matrix([[c]])))
ranks=[s.Matrix.vstack(*[D(a).reshape(16,1)for a in [0,1,-1][:j]]).jacobian(y).rank()for j in [1,2,3]]
assert ranks==[10,14,15]
a=s.symbols('a');cubic=a*(a-1)*(a+1)
assert all(cubic.subs(a,k)==0 for k in (-1,0,1))and cubic.subs(a,2)==6
# The covector map uses the same calibrated Xi, gain and reference across cases.
Xi=eye.copy();Xi[1,0]=R(1,4);gain=R(3,25);ref=2*eye+s.ones(4)
rev=lambda h:h-eta*(eta*h).trace()/2
def field(p,h):
 # Direct linear Ricci from the perturbed Christoffel symbols, with each derivative i*p.
 up=eta*p
 gamma=lambda i,j,k:eta[i,i]*(p[j]*h[i,k]+p[k]*h[i,j]-p[i]*h[j,k])/2
 Ric=s.Matrix(4,4,lambda i,j:sum(-p[k]*gamma(k,i,j)+p[j]*gamma(k,i,k)for k in range(4)))
 E=Ric-eta*(eta*Ric).trace()/2
 tides=s.Matrix(3,3,lambda i,j:(p[i+1]*p[j+1]*h[0,0]+p[0]**2*h[i+1,j+1]-p[0]*p[j+1]*h[0,i+1]-p[0]*p[i+1]*h[0,j+1])/2)
 assert up.T*E==s.zeros(1,4)
 return E,tides
def solve(p,t):
 # Geometric units with kappa=1. Particular Fourier solution only, no homogeneous addition.
 if (eta*p).T*t!=s.zeros(1,4):raise ValueError('nonconserved')
 q=p.dot(eta*p)
 if q==0:raise ValueError('resonance or zero')
 return rev(2*t/q)
z=s.zeros(4);A=R(1,1000);p=s.Matrix([-2,0,0,2]);hw=s.diag(0,A,-A,0)
k=s.Matrix([0,2,0,0]);T=A*e*e.T;hs=solve(k,T)
assert hs==A*eye/4
flow=s.Matrix([0,0,1,0]);tc=T+A*(e*flow.T+flow*e.T)/8
hc=solve(k,tc);assert hc[0,2]==A/16
r=s.Matrix([-1,3,0,0]);vel=s.Matrix([-1,R(1,3),0,0]);td=A*vel*vel.T;hd=solve(r,td)
cases={}
for name,q,h,t in [('wave',p,hw,z),('contrast',k,hs,T),('current',k,hc,tc),('travel',r,hd,td)]:
 Einstein,tidal=field(q,h);assert Einstein==t and rev(h)*eta*q==s.zeros(4,1)
 xi=s.Matrix([3,4,2,-1])/5000
 assert field(q,h+q*xi.T+xi*q.T)==(Einstein,tidal)
 if name=='wave': assert tidal==s.diag(2*A,-2*A,0)
 if name=='contrast':assert tidal==s.diag(A/2,0,0)
 cases[name]=dict(covector=str(q.T),source=str(t),h=str(h),lapse_perturbation=str(-h[0,0]/2),shift=str(h[0,1:]),tidal=str(tidal))
mixed=sum([hw,hs,hc,hd],z)
def encode(h):
 return ref+Xi.inv()*h*Xi.inv().T/gain
weights=encode(mixed)
assert min(weights)>0 and gain*Xi*(weights-ref)*Xi.T==mixed and mixed.norm(s.oo)<1
# Independently vary the phases. Infinity row-sum bound implies no eigenvalue crosses zero.
bound=max(sum(abs(h[i,j]) for h in (hw,hs,hc,hd)for j in range(4))for i in range(4))
assert bound<1
minW=min(ref[i,j]-sum(abs((encode(h)-ref)[i,j]) for h in (hw,hs,hc,hd)) for i in range(4)for j in range(4))
assert minW>0
bad=[]
for q,t in [(s.zeros(4,1),T),(p,z),(k,A*eye)]:
 try:solve(q,t);raise AssertionError
 except ValueError as ex:bad.append(str(ex))
assert field(k,hs*2)[0]!=T
# Distributional interface test for the Newtonian reference. Here keep the physical units.
x,G,R0,m=s.symbols('r G R M',positive=True)
inside=-G*m*(3*R0**2-x*x)/(2*R0**3);outside=-G*m/x
div=lambda f:s.simplify(s.diff(x*x*f.diff(x),x)/x**2)
assert div(inside)==3*G*m/R0**3 and div(outside)==0
assert all(s.simplify(s.diff(inside-outside,x,i).subs(x,R0))==0 for i in (0,1))
assert -s.diff(outside,x)==-G*m/x**2
result=dict(rank=ranks,one_point_min=str(min(N)),mixed_metric_norm_bound=str(bound),weight_lower_bound=str(minW),cases=cases,rejected=bad,ball_acceleration=str(-s.diff(outside,x)))
(out/'metric.json').write_bytes(json.dumps(result,indent=1).encode());print(result)
