"""Exact D2 work-readout identities. Requires SymPy, uses no chosen response law."""
from pathlib import Path
import runpy
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
d=runpy.run_path(str(Path(__file__).resolve().with_name('local_predict.py')))
forces,read,advance=d['forces'],d['read'],d['advance']
def zero(x):assert s.factor(x)==0,x
g,b,c,G,B,C=s.symbols('g b c G B C')
p,q,r,P,Q,R=s.symbols('p q r P Q R')
# Central signed force p, neighbors q and r. Upper case is the previous cut.
work=[G*p-g*P,B*q-b*Q,C*r-c*R] # 6 times the edge work
L=work[0]+work[1]+B*(p-q)-b*(P-Q)
T=work[0]+work[2]-C*(r-p)+c*(R-P)
M=s.Matrix([[G+B,-g-b],[G+C,-g-c]])
assert (M*s.Matrix([p,P])-s.Matrix([L,T])).applyfunc(s.expand)==s.zeros(2,1)
zero(M.det()-(g+b)*(G+C)+(g+c)*(G+B))
print('PASS local two-site work equations, divergence signs and determinant')
# Test the exact reference on all phases. No joining of history records.
X=lambda n,i:(-1 if n%2 else 1)*(2,-1,-1)[(i-n)%3]
x,y=s.symbols('x y',positive=True)
A=2/x+y*x**2
C0=(A-y-1-x)/9
count=0
for n in range(6):
    for j in range(6):
        Xs={t:{i:X(n+t,j+i) for i in ((0,1) if t in (-2,1) else (-1,0,1,2))} for t in range(-2,2)}
        gap=lambda t,i=0:X(n+t,j+i)-X(n+t,j+i+1)
        assert forces(Xs,(0,0))==(gap(0),gap(-1),9)
        if gap(1)==0:
            assert read(Xs,(0,0))==(1,1)
            z=advance(1,1,gap(0),A,y,C0)
            zero(z-x);zero(advance(z,1,gap(1),A,y,C0)-1)
            h=gap(0)+gap(0,1)
            hm=gap(-1)+gap(-1,1)
            assert h==0 and hm*gap(0)==9
            count+=1
        else:
            try:read(Xs,(0,0))
            except ValueError:pass
            else:raise AssertionError("must decline division by a vanishing gap")
assert count==12
print('PASS determinant 9 at all 36 edge/phase positions, 12 weak forecasts and 24 singularity guards')
# Global sum telescopes. Test from the unaggregated signed works, not a chosen flux.
X0=s.Matrix(s.symbols('x0:6')); X1=s.Matrix(s.symbols('z0:6'))
p0=s.Matrix(s.symbols('p0:6')); p1=s.Matrix(s.symbols('q0:6'))
D=s.eye(6)
for i in range(6):D[i,(i+1)%6]=-1
N=2*s.eye(6)-D.T
assert N*s.ones(6,1)==2*s.ones(6,1)
u,v=s.symbols('u v')
def sources(p0,p1):return N*((D*X0).multiply_elementwise(p1)-(D*X1).multiply_elementwise(p0))/12
Z=sources(p0,p1)
zero(6*sum(Z)-X0.dot(D.T*p1)+X1.dot(D.T*p0))
delta=12*(sources(p0+s.ones(6,1)*v,p1+s.ones(6,1)*u)-Z)
assert (delta-N*(u*D*X0-v*D*X1)).applyfunc(s.expand)==s.zeros(6,1)
zero(sum(delta))
print('PASS total work from fields and exact two-parameter local work variation')
# One-site local read at a known current activation. At the reference h=0, h^-g=9.
z,U=s.symbols('z U',positive=True)
q1=advance(z,x,3,A,y,C0)
f=9*z**2
q2=advance(x,z,0,A,y,C0)
zero(q1.subs(z,1)-1)
zero(s.diff(f,z).subs(z,1)-18)
zero((12*s.diff(U*q2**2,z)/s.diff(f,z)).subs(z,1)+4*U/3)
print('PASS single-site source derivative and limiting activation ratio')
# Two strong-pair work readings as functions of a signed amplitude pair.
a,b=s.symbols('a b')
h=1+x-2*y;k=2*(1-x**3*y)/x;H=h-1
c=h*b-a;d1=k*c-b;e=h*d1-c
J=s.Matrix([2*(b-a),2*(e-d1)]).jacobian((a,b))
zero(J.det()+4*H*(k*H-2))
zero(2-k*H-2*y*(x**4+2-2*x**3*y)/x)
zero(x**4+2-2*x**2*(x+2)/(1+x)-(1-x)*(2+4*x-2*x**3-x**4)/(1+x))
print('PASS consecutive strong-pair work Jacobian and stability-candidate sign factors')
