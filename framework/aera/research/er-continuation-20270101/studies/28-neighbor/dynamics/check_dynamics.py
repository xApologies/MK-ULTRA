"""Exact boundary calculations for an unforced comparison. Requires Python and SymPy."""
from csv import DictReader
from pathlib import Path
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")
with (Path(__file__).resolve().parents[1]/"input"/"joint_history.csv").open() as f:
    rows = {(int(r["n"]),int(r["j"])):r for r in DictReader(f)}
assert len(rows)==108
x,y,z,v = s.symbols("x y z v",positive=True)
A = 2/x+y*x**2
C = (A-y-1-x)/9

def X(t,j):
    return s.Integer(rows[t,j%6]["H_over_h"])

def g(t,j):
    return X(t,j)-X(t,j+1)

def R(t,j):
    return x if g(t,j)==0 else s.Integer(1)

def eq(a,b):
    assert s.cancel(a-b)==0, (a,b)

for t in range(1,17):
    for j in range(6):
        assert X(t,j)==X(t,j+3)
        eq(2*X(t,j)-X(t-1,j)-(R(t,j)**2*g(t,j)-R(t,j-1)**2*g(t,j-1))/3,X(t+1,j))
        eq((A-y*R(t,j)**2-C*g(t,j)**2)*R(t,j)-R(t-1,j),R(t+1,j))
    # On the ring the nullspace of the instantaneous inverse is precisely
    # the two zero-gap contacts. Each column is its signed incident flux.
    M = s.zeros(6)
    for j in range(6):
        M[j,j]=g(t,j)
        M[(j+1)%6,j]=-g(t,j)
    assert M.rank()==4 and sum(g(t,j)==0 for j in range(6))==2

# Calculate only the backward cone of the two returned endpoint fields.
from functools import lru_cache
@lru_cache(None)
def field(t,j):
    j %= 6
    if t<=2:
        return X(t,j)
    n=t-1
    def flux(i):
        return amp(n,i%6)**2*(field(n,i%6)-field(n,(i+1)%6))
    return s.cancel(2*field(n,j)-field(n-1,j)-(flux(j)-flux(j-1))/3)

@lru_cache(None)
def amp(t,j):
    if t<=2:
        return z if (t,j)==(2,2) else R(t,j)
    n=t-1
    a=amp(n,j)
    return s.cancel((A-y*a**2-C*(field(n,j)-field(n,(j+1)%6))**2)*a-amp(n-1,j))

delta=z**2-1
d=(1+x**2)*delta/9
for t in (3,4):
    for j in (0,5):
        eq(field(t,j),X(t,j))
for t in (3,4,5):
    eq(amp(t,5),R(t,5))
for t,j,change in [(3,2,-delta),(3,3,delta),(4,1,-x**2*delta/3),(4,4,delta/3),
                   (5,0,-x**2*delta/9),(5,5,delta/9)]:
    eq(field(t,j)-X(t,j),change)
eq(amp(6,5)-R(6,5),C*d*(6-d))
print("PASS ring inverse and D2. First fields (0,5) at 5. First generic amplitude response at 6.")

def proposal(i,j):
    h=s.zeros(6,1)
    h[i]=(X(2,j)-X(2,i))/3
    h[j]=-h[i]
    return h

for i,j,expected in [(2,0,-v),(3,5,-v),(2,5,0),(3,0,0)]:
    change=v*proposal(i,j)-proposal(2,3)
    eq(change[5]-change[0],expected)
    assert change!=s.zeros(6,1)
eq(-C*((3-v)**2-9),C*v*(6-v))
M=s.Matrix.hstack(*(proposal(i,j) for i,j in ((2,3),(2,0),(5,3),(5,0))))
assert M.rank()==3 and M*s.Matrix([-1,1,1,-1])==s.zeros(6,1)
chord=s.sqrt((A-2)/y)
eq((A-y*chord**2)*chord-chord,chord)
print("PASS four anchored replacements, balanced two-by-two exchange, opposite chord equilibrium.")

U,p,q,r=s.symbols("U p q r")
a=U*x**2
expected=U*(1-x**2)-(1-a)*p+a*q
eq(a+p*(1-a)-q*a+expected,U)
print("PASS unique unsaturated activation remainder for the weak-to-strong step.")
