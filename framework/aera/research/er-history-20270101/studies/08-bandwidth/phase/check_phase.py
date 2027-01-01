"""Exact traveling-sector and path-kernel comparisons. No selected wave amplitude."""
import sympy as S
from fractions import Fraction as F
from collections import defaultdict
a,b=S.symbols('a b',real=True)
def zero(expr):
    if isinstance(expr,S.MatrixBase):
        for val in expr:zero(val)
    else:assert S.simplify(S.expand(expr))==0,expr
def den(a,b):return 7*a*a-10*a*b+7*b*b
def num(a,b):return (2*a-b)**2
def advance(u):a,b=u;return (a-b,a)
def right(u):a,b=u;return (-b,a-b)
def left(u):return right(right(u))
u=(a,b)
assert all(S.expand(q)==0 for q in S.Matrix(right(left(u)))-S.Matrix(u))
zero(S.Matrix(right(advance(u)))-S.Matrix(advance(right(u))))
zero(S.Matrix(right(u))+S.Matrix(left(u))+S.Matrix(u))
zero(S.Matrix(advance(advance(u)))-S.Matrix(right(u)))
def gap(v):return v[0]-right(v)[0]
def old_gap(v):return v[1]-right(v)[1]
def vel(v):return (advance(v)[0]-v[1])/2
def current(v):return gap(v)*(vel(v)+vel(right(v)))/6
def energy(v):
    return (v[0]-v[1])**2/2+sum(old_gap(t)*gap(t) for t in (v,left(v)))/12
zero(current(left(u))+num(a,b)/12)
zero(current(u)+(a+b)**2/12)
zero(energy(u)-den(a,b)/12)
zero(energy(advance(u))-energy(u)+current(u)-current(left(u)))
zero(den(a,b)-6*(a-b)**2-(a+b)**2)
zero(5*den(a,b)-8*num(a,b)-3*(a-3*b)**2)
G=a*a-a*b+b*b
zero(2*sum(energy(v) for v in (u,left(u),right(u)))-3*G)
zero(2*sum(current(v) for v in (u,left(u),right(u)))+G)
zero(den(a,b)-num(a,b)-3*((a-b)**2+b*b))
zero(den(a,b).subs({a:3*b})*5-num(a,b).subs({a:3*b})*8)
h2=G/3
xi=(-1+S.I*S.sqrt(3))/2
Y=(a+S.I*(a-2*b)/S.sqrt(3))**2/(4*h2)
zero(Y*S.conjugate(Y)-1)
zero(den(a,b)/(36*G)-(3+S.re(S.conjugate(xi)*Y))/18)
zero(num(a,b)/(36*G)-(1-S.re(xi*Y))/18)
print('PASS two-sample transfer and retention, exact balance, sharp fraction bound, marked phase, all traveling phases')
frac=tuple(F(num(i,j),den(i,j)) for i,j in [(2,1),(-1,1),(-1,-2)])
assert frac==(F(3,5),F(3,8),F(0))
born=tuple(p*p/(p*p+(1-p)**2) for p in frac)
assert born==(F(9,13),F(9,34),F(0))
print('PASS D2 departure fractions and modulus-square mismatch',frac,born)
# Reachable endpoints include absolute step. Track all phase lifts in sixths of a turn.
for j0 in range(6):
    states={j0:{0}}
    for n in range(18):
        nxt=defaultdict(set)
        for j,angles in states.items():
            for move in range(1+int(frac[(j-n)%3]>0)):
                nxt[(j-move)%6].update(r+2*move-1 for r in angles)
        states=nxt
        for j,angles in states.items():
            assert all((r+2*(j-j0)+n+1)%12==0 for r in angles)
assert all((r%6)==0 for r in states[j0])
print('PASS scalar and lifted phase coincidence across all permitted move/wait histories through 18 updates')
# Each column is a sender. Rows are disjoint directed events at the receiver.
for n in range(6):
    events=[(j,(j-m)%6,m) for j in range(6) for m in (0,1) if not m or frac[(j-n)%3]]
    assert len(events)==10
    assert sorted(sum(1 for _,k,_ in events if k==j) for j in range(6))==[1,1,2,2,2,2]
    V=S.zeros(10,6)
    U=S.zeros(6,6)
    for row,(j,k,m) in enumerate(events):
        p=S.Rational(frac[(j-n)%3])
        amp=S.sqrt(p if m else 1-p)*(1+(2*m-1)*S.I*S.sqrt(3))/2
        V[row,j]=amp
        U[k,j]=amp
    zero(V.conjugate().T*V-S.eye(6))
    for j in range(6):
        ov=sum(1 for k in range(6) if U[k,j]!=0 and U[k,(j+1)%6]!=0)
        assert ov==int(bool(frac[(j+1-n)%3]))
    assert any(S.simplify(x)!=0 for x in U.conjugate().T*U-S.eye(6))
print('PASS six-site overlap obstruction and ten-dimensional one-step event isometry for all six updates')
def field(j,n):
    return (-1 if n%2 else 1)*(2,-1,-1)[(j-n)%3]
def data(j,n):
    return (field(j,n),field(j,n-1))
for n in range(18):
    for j in range(6):
        t=data(j,n)
        assert right(t)==data(j+1,n) and advance(t)==data(j,n+1)
        s=(j-n)%3
        assert den(*t)==3*(5,8,5)[s]
        assert num(*t)==3*(3,3,0)[s]
        outgoing=den(*t)-num(*t)+num(*data(j+1,n))
        assert outgoing==den(*data(j,n+1))==3*(5,5,8)[s]
print('PASS target amounts and outgoing equality on all three translates at all 108 site-updates')
