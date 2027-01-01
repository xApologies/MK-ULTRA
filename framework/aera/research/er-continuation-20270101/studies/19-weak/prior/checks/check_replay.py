"""Exact recovery from one relative edge perturbation using the full six coupled recursions."""
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
x,y=s.symbols("x y",positive=True)
t=s.symbols("t",real=True)
b=(1-x)*(1+2/x-y*(1+x))
beta=x*x+2*(1-x)/(x*y)
S=x**3*y
D=s.eye(6)-s.eye(6)[[1,2,3,4,5,0],:]
def eq(a):
    for k in (list(a) if isinstance(a,s.MatrixBase) else [a]):
        assert s.cancel(k)==0,k
def field(H,Hm,R):
    return (2*H-Hm-D.T*s.diag(*[r**2 for r in R])*D*H/3).applyfunc(s.factor)
def edges(H,R,Rm):
    return s.Matrix([s.factor(2*r-v-r*(b*g*g/9+y*(r*r-beta))) for r,v,g in zip(R,Rm,D*H)])
Hm=s.Matrix([1,1,-2]*2)
H=s.Matrix([2,-1,-1]*2)
Rm=s.Matrix([x,1,1]*2)
R=s.Matrix([1,x,1]*2)
H1=field(H,Hm,R);R1=edges(H,R,Rm)
H2=field(H1,H,R1);R2=edges(H1,R1,R)
H3=field(H2,H1,R2)
eq(H1-s.Matrix([1,-2,1]*2));eq(H2-s.Matrix([-1,-1,2]*2));eq(H3+H)
eq(R1-s.Matrix([1,1,x]*2));eq(R2-Rm)
a=R.copy();a[1]*=1+t
H1a=field(H,Hm,a);R1a=edges(H,a,Rm)
q=1+2*t-S*(t*(1+t)*(2+t));p=q*q-1
eq(H1a-H1);eq(R1a-R1-(q-1)*s.eye(6)[:,1])
H2a=field(H1a,H,R1a);R2a=edges(H1a,R1a,a)
eq(H2a-H2-p*s.Matrix([0,1,-1,0,0,0]))
eq(R2a-R2-(q+x*(q-1-t)+y*(q-q**3)-1)*s.eye(6)[:,1])
H3a=field(H2a,H1a,R2a)
eq(3*(H3a[0]-H3[0])-x*x*p);eq(3*(H3a[3]-H3[3])+p)
eq(1+2*t-q-S*(t*(1+t)*(2+t)))
eq(s.diff(q,t).subs(t,0)-2*(1-S))
eq(s.diff(p,t).subs(t,0)-4*(1-S))
eq(q.subs(y,x**(-3))-1+t**2*(3+t))
eq(2-q-q.subs(t,-t)-6*S*t*t)
print("PASS one-bridge replay through three updates with all six bridges dynamical")
print("PASS exact dimensionless branch recovery, independent neighbor check and threshold response")
