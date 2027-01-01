"""Exact symbolic and finite tests of the weak-bridge precursor and source constraints."""
from pathlib import Path
from itertools import product
from csv import DictReader
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions.")


def zero(q):
    if isinstance(q, sp.MatrixBase):
        for a in q:
            zero(a)
    else:
        assert sp.cancel(q) == 0, q


B, W, V, P, r, rm = sp.symbols("B W V P r rm", real=True)
W1, P1 = B**2*W-2*B*P+V, B*W-P
zero(W1*W-P1**2-(W*V-P**2))
zero(W1.subs({W:r**2,V:rm**2,P:r*rm})-(B*r-rm)**2)
zero(P1.subs({W:r**2,P:r*rm})-(B*r-rm)*r)
zero((B*r+rm)**2-(B*r-rm)**2-4*B*r*rm)
print("PASS two squared cuts plus their signed product give exact reversible bridge data up to simultaneous sign.")

x, y = sp.symbols("x y", positive=True)
t, s = sp.symbols("t s", real=True)
beta = x*x + 2*(1-x)/(x*y)
b = (1-x)*(1+2/x-y*(1+x))
D = sp.eye(6)-sp.eye(6)[[1,2,3,4,5,0],:]
with (Path(__file__).resolve().parents[1]/"input"/"joint_history.csv").open(encoding="utf8") as f:
    data={(int(row["j"]),int(row["n"])):row for row in DictReader(f)}
assert len(data)==108


def F(n):
    return sp.Matrix([int(data[j,n%18]["H_over_h"]) for j in range(6)])


def R(n):
    return sp.Matrix([x if data[j,n%18]["bond_to_jplus1"]=="low" else 1 for j in range(6)])


def field(f, other, r):
    return (2*f-other-D.T*sp.diag(*[a**2 for a in r])*D*f/3).applyfunc(sp.factor)


def bridge(f, r, other):
    return sp.Matrix([sp.factor((2+y*(beta-a**2)-b*g**2/9)*a-o)
                      for a,g,o in zip(r,D*f,other)])


for n in range(18):
    zero(field(F(n),F(n-1),R(n))-F(n+1))
    zero(bridge(F(n),R(n),R(n-1))-R(n+1))
    for j in range(6):
        a,c=data[j,n],data[(j+3)%6,n]
        for k in ("H_over_h","C_in_units36","bond_to_jplus1","gap_over_h"):
            assert a[k]==c[k]

e=sp.eye(6)[:,1]
v=D.T*e
changed=R(0)+x*t*e
fmm=field(F(-1),F(0),R(-1))
rmm=bridge(F(-1),R(-1),changed)
fp=field(F(0),F(-1),changed)
rp=bridge(F(0),changed,R(-1))
m=(1-x*t)**2-1
q=1+2*t-s*t*(1+t)*(2+t)
p=q**2-1
model={s:x**3*y}
zero(fmm-F(-2))
zero(fp-F(1))
zero(rmm-R(-2)+x*t*e)
zero(rp-R(1)-(q.subs(model)-1)*e)
zero(field(fmm,F(-1),rmm)-F(-3)+m*v)
fpp=field(fp,F(0),rp)
zero(fpp-F(2)-p.subs(model)*v)
rpp=bridge(fp,rp,changed)
for j in (0,3):
    def gap(i):
        return (fpp[i]-fpp[i+1])*rpp[i]**2
    step3=2*fpp[j]-fp[j]-(gap(j)-gap(j-1))/3
    zero(3*(step3-F(3)[j])-(x*x if j==0 else -1)*p.subs(model))
zero(sp.diff(p,t).subs(t,0)/sp.diff(m,t).subs(t,0)-2*(s-1)/x)
zero((sp.diff(p.subs(s,1),t,2).subs(t,0)/2)/sp.diff(m,t).subs(t,0)**2+3/(2*x**2))
print("PASS all 18 reference cuts, past precursor, four equal field cuts, delayed response and the two limiting ratios.")

cuts={tuple(a[i]^a[(i+1)%6] for i in range(6)) for a in product((0,1),repeat=6)}
assert len(cuts)==32 and all(sum(c)%2==0 and sum(c)!=1 for c in cuts)
for j in range(6):
    assert {R(n)[j] for n in range(3)}=={1,x}
print("PASS 64 sign configurations yield 32 even cycle cuts. None changes only the target edge.")

w=sp.symbols("w",positive=True)
Q=sp.Rational
qw=q.subs(t,w-1)
zero(qw-((2+s)*w-s*w**3-1))
zero(qw-1-(1-w)*(s*w*(1+w)-2))
zero((Q(3,2)-x*x*(x+2)/(x+1))-(1-x)*(2*x*x+6*x+3)/(2*(x+1)))
assert Q(3,2)*Q(3,4)*Q(7,4)<2
assert Q(21,16)**2<3
zero(sp.diff(qw,w)-(2+s*(1-3*w*w)))
assert 2+(1-3*Q(3,4)**2)==Q(21,16)
def dz(h):
    return sp.diff(h,w)/(2*w)
zero(2*w*w*dz(dz(qw**2))-(sp.diff(qw,w)**2-qw*((2+s)/w+3*s*w)))
zero(dz(dz(qw**2)).subs(w,1)-(2*s*s-6*s+1))
zero(qw**2-(w**2*(2+s-s*w**2)**2+1-2*w*(2+s-s*w**2)))
u0,du,go,gc,dgo,dgc,h,dh=sp.symbols("u0 du go gc dgo dgc h dh")
def step(a,g,c,r):
    return a+g*(1-a)-c*a+r
zero(step(u0+du,go+dgo,gc+dgc,h+dh)-step(u0,go,gc,h)-
     ((1-go-gc)*du+(1-u0-du)*dgo-(u0+du)*dgc+dh))
print("PASS exact propensity residual, nonlinear curvature, reversal and saturation criteria.")

for n in (-2,0,1):
    Rn=R(n)
    target=4+1/x**2 if n==0 else 3+2/x**2
    zero(sum(1/Rn[j]**2 for j in range(6) if j!=1)-target)
    if n!=0:
        assert Rn[1]==1 and (Rn[0]==1 or Rn[2]==1)
assert Q(9,16)>Q(1,3)
print("PASS geometric detour lengths and two-strong-edge incidence on the prior and next cuts.")

