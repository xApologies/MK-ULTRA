"""Exact conditional response checks. Run with Python 3 and SymPy, assertions enabled."""
from csv import DictReader
from hashlib import sha256
from pathlib import Path
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions.")
file = Path(__file__).resolve().parents[1] / "input" / "joint_history.csv"
assert sha256(file.read_bytes()).hexdigest() == "34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0"
with file.open() as f:
    data = {(int(r["n"]), int(r["j"])): r for r in DictReader(f)}
assert len(data) == 108
for t in range(6):
    for j in range(6):
        for field in ("H_over_h","gap_over_h","Z_angle_mod6","C_in_units36","C_out_units36","F_to_jplus1_units36"):
            assert data[t,j][field] == data[t+6,j][field]

def X(t,j):
    return sp.Integer(data[t,j % 6]["H_over_h"])

def gap(t,j):
    g = X(t,j) - X(t,j+1)
    assert g == int(data[t,j % 6]["gap_over_h"])
    return g

W = {(t,j):sp.Symbol(f"W{j}_{t}") for t in range(4) for j in range(6)}
def step(t,j):
    return 2*X(t,j)-X(t-1,j)-(W[t,j]*gap(t,j)-W[t,(j-1)%6]*gap(t,j-1))/3

def work(t,j):
    return (W[t,j]-W[t-1,j])*gap(t-1,j)*gap(t,j)/6

for offset in (0,6):
    assert [gap(t+offset,5) for t in (1,2,3)] == [0,3,3]
    assert gap(2+offset,0) == gap(3+offset,4) == 0
assert sp.expand(step(2,0)-X(3,0)) == W[2,5]-1
assert sp.expand(step(3,5)-X(4,5)) == 1-W[3,5]
assert work(1,5) == work(2,5) == 0
for j in (5,0):
    assert (work(3,j)+work(3,(j-1)%6))/2 == 3*(W[3,5]-W[2,5])/4
print("PASS edge 5. W[2] = W[3] = 1 from saved fields. Held-out site 5 response at 4 = -delta W[3].")
print("PASS graph work. Zero at 1 and 2. Both site residuals at 3 equal 3(W[3]-W[2])/4.")

x,y,z = sp.symbols("x y z", positive=True)
A = 2/x+y*x**2
C = (A-y-1-x)/9
assert sp.expand((A-y-9*C)-z) == 1+x-z
assert sp.expand(x*((A-y*z**2)*z-2)-(x-z)*(x*y*z**2+x**2*y*z-2)) == 0
root = x*(sp.sqrt(1+8/(x**3*y))-1)/2
assert sp.simplify((x*y*z**2+x**2*y*z-2).subs(z,root)) == 0
print("PASS positive weak precursor. R[3] = 1+x-R[1]. Alternative local root verified.")

a,p,q,r,s,b,c,d,e,f,alpha,beta = sp.symbols("a p q r s b c d e f alpha beta")
def raw(a,p,q,r):
    return a+p*(1-a)-q*a+r
assert sp.expand(raw(a,p+d,q+e,r+f)-raw(a,p,q,r)-((1-a)*d-a*e+f)) == 0
assert sp.expand(raw(a+b,p,q,r)-raw(a,p,q,r)-(1-p-q)*b) == 0
assert sp.expand(raw(raw(a,p,q,r),s,b,c)-raw(raw(a,s,b,c),p,q,r)
                 -((p+q)*(s+c)-(s+b)*(p+r))) == 0
def evolve(a,decay,stationary):
    return stationary+(a-stationary)*decay
assert sp.expand(evolve(evolve(a,alpha,p),beta,q)-evolve(evolve(a,beta,q),alpha,p)
                 -(1-alpha)*(1-beta)*(q-p)) == 0
time = sp.symbols("time", positive=True)
u = evolve(a,sp.exp(-(p+q)*time),p/(p+q))
assert sp.simplify(sp.diff(u,time)-p*(1-u)+q*u) == 0
print("PASS discrete proposal, common step, unclipped order difference and conditional binary order difference.")
assert sp.expand(step(2,3)-X(3,3))==W[2,2]-1
assert sp.expand(step(3,2)-X(4,2))==1-W[3,2]
print('PASS opposite edge 2 also has W[2] = W[3] = 1 under the saved D2 field constraints.')
