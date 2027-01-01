"""Reproduce D2, its orbit-specific predictor and the activation and inventory tests."""
from collections import Counter, defaultdict
from csv import DictReader
from pathlib import Path

import sympy as S

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

folder = Path(__file__).resolve().parents[1] / "input"


def read(name):
    with (folder / name).open(newline="") as source:
        return list(DictReader(source))


def zero(v):
    assert S.cancel(v) == 0, v


def time(j, n):
    return j % 6, n % 18


records = read("joint_history.csv")
J = {(int(a["j"]), int(a["n"])): a for a in records}
assert len(records) == len(J) == 108
assert set(J) == {time(j, n) for j in range(6) for n in range(18)}


def obs(j, n, key):
    return int(J[time(j, n)][key])


def stock(j, n):
    return obs(j, n, "C_in_units36")


def d(j, n):
    return obs(j, n, "Q")


# x is in (0,1), y>0 and b>0 on the circulating comparison branch.
x, y = S.symbols("x y", positive=True)
b = (1 - x) * (1 + 2/x - y*(1 + x))
beta = x**2 + 2*(1-x)/(x*y)


def H(j, n):
    return S.Integer((-1 if n % 2 else 1) * (2 if (j-n) % 3 == 0 else -1))


def R(j, n):
    return x if (j-n) % 3 == 1 else S.Integer(1)


def K(j, n):
    return R(j, n)**2/3


def gap(j, n):
    return H(j, n) - H(j+1, n)


def v(j, n):
    return (H(j, n+1) - H(j, n-1))/2


def T(j, n):
    return K(j, n)*gap(j, n)*gap(j, n+1)


def energy(j, n):
    return (H(j, n+1) - H(j, n))**2/2 + (T(j, n) + T(j-1, n))/4


def current(j, n):
    return K(j, n)*gap(j, n)*(v(j, n) + v(j+1, n))/2


def rnext(j, n, prev):
    now = R(j, n)
    return 2*now - prev - b*now*gap(j, n)**2/9 - y*now*(now**2 - beta)


masks = Counter()
for (j, n), a in J.items():
    p = (j-n) % 3
    assert int(a["s"]) == p
    assert int(a["Z_angle_mod6"]) == -(2*j+n) % 6
    assert int(a["H_over_h"]) == H(j, n)
    assert int(a["gap_over_h"]) == gap(j, n)
    assert d(j, n) == int(p != 1) == gap(j, n)**2/9
    assert a["bond_to_jplus1"] == ("high" if d(j, n) else "low")
    zero(H(j, n+1)-2*H(j, n)+H(j, n-1) + K(j, n)*gap(j, n)
         - K(j-1, n)*gap(j-1, n))
    zero(rnext(j, n, R(j, n-1)) - R(j, n+1))
    zero((K(j, n)-K(j, n-1))*gap(j, n-1)*gap(j, n))
    assert stock(j, n) == 4*energy(j, n-1) == (5, 8, 5)[p]
    assert int(a["C_out_units36"]) == stock(j, n+1) == 4*energy(j, n)
    assert int(a["F_to_jplus1_units36"]) == 4*current(j, n) == -3*d(j, n)
    sent = int(a["sent_to_jminus1_units36"])
    assert sent == -4*current(j-1, n)
    assert int(a["held_units36"]) == stock(j, n)-sent > 0
    assert stock(j, n+1)-stock(j, n) == 4*(current(j-1, n)-current(j, n))
    delta = stock(j, n)-stock(j+1, n)
    assert delta == stock(j, n)-stock(j, n-1) == (-3, 3, 0)[p]
    assert abs(delta) == 3*d(j, n+1)
    assert abs(stock(j, n+1)-stock(j+1, n+1)) == 3*d(j, n-1)
    assert sum(d(j, n+i) for i in (-1, 0, 1)) == 2
    # Centered energy contrast is proportional to current, not next, Q.
    centered = (energy(j, n-1)+energy(j, n)-energy(j+1, n-1)-energy(j+1, n))/2
    assert 4*abs(centered) == K(j, n)*gap(j, n)**2/2
    masks[(d(j, n), d(j, n+1))] += 1

assert masks == Counter({(1, 1): 36, (0, 1): 36, (1, 0): 36})
for n in range(18):
    assert sum(energy(j, n) for j in range(6)) == 9
    assert sum(stock(j, n) for j in range(6)) == 36
assert sum(int(a["sent_to_jminus1_units36"]) for a in records) == 216
print("PASS D2, 108 site records, 72 high and 36 low, modal energy, current, gradients and Q.")

# Two exact D2 inputs agree on all saved field and current observations at n.
# Replace only r^- on one formerly zero-gap bond. No altered parameter.
j = n = 0
assert R(j, n-1) == x and R(j, n) == R(j, n+1) == 1
assert gap(j, n-1) == 0
diff_K = (1-x**2)/3
zero(diff_K*gap(j, n-1)*gap(j, n)/4)  # E^- at both endpoints
zero(diff_K*gap(j, n-1))               # wave force at n-1
zero(rnext(j, n, x)-1)
zero(rnext(j, n, 1)-x)

# Test the raw clipped rule as an affine map with rates held fixed.
U, L, gp, gm, rec = S.symbols("U L gp gm rec", real=True)
raw = lambda z: z+gp*(1-z)-gm*z+rec
zero(raw(U)-raw(L)-(U-L)*(1-gp-gm))
assert S.solve([raw(U)-U, raw(L)-U], [gm, rec]) == {gm: 1-gp, rec: U-gp}
zero((raw(U)-U).subs(gm, 1-gp).subs(rec, L-gp) - (L-U))
for (h, g) in masks:
    now, target = L+(U-L)*h, L+(U-L)*g
    zero(target-now-(U-L)*(g-h))
# Saturated target has arbitrary nonnegative overshoot, low target is interior.
overshoot = S.symbols("overshoot", nonnegative=True)
zero(((1+overshoot)-1)-(L-1) - (1-L+overshoot))
print("PASS hidden bridge memory counterexample, interior reset conditions and cap inequality.")

# Class k is fixed along an occurrence. Its live slot is r=k+n modulo three.
strands = read("strand_history.csv")
assert len(strands) == len({(int(a["label"]),int(a["n"])) for a in strands}) == 648
N, M = defaultdict(Counter), defaultdict(Counter)
for a in strands:
    i, j, n = (int(a[key]) for key in ("label", "j", "n"))
    assert 0 <= i < 36 and (j, n) in J
    k = (i//2) % 3
    N[j,n][k] += 1
    if a["move_or_wait"] == "M":
        M[j,n][k] += 1
    else:
        assert a["move_or_wait"] == "W"
e = S.symbols("e0:3", nonnegative=True)
mean = sum(e)/3


def weighted(j, n):
    return sum(N[time(j,n)][k]*e[k] for k in range(3))


inventory = ((2,2,1), (3,2,3), (1,2,2))
D = S.Matrix([[inventory[p][r]-inventory[(p+1) % 3][r]
               for r in range(3)] for p in range(3)])
assert D == S.Matrix([[-1,0,-2], [2,0,1], [-1,0,1]])
assert [sum(map(abs, D[p,:])) for p in range(3)] == [3,3,2]
assert S.linsolve(list(D*S.Matrix(e) - S.Matrix([-3,3,0]))+[mean-1], e) == {(1,1,1)}
# Weighted, transported classes have one common offset per site, constant in time.
low_eqs = []
for j, n in J:
    p = (j-n) % 3
    z = (-1, 1, 0)[p]
    for k in range(3):
        r = (k+n) % 3
        assert N[j,n][k] == inventory[p][r] == 2-int((k+j)%3==2)+int(p==1)
        assert M[j,n][k] == d(j-1,n)
        assert N[j,n][k]-N[time(j,n-1)][k] == z
        assert M[time(j+1,n-1)][k]-M[time(j,n-1)][k] == z
    assert sum(N[j,n].values()) == stock(j,n)
    zero(weighted(j,n) - mean*stock(j,n) - mean + e[(2-j)%3])
    zero(weighted(j,n) - weighted(j,n-1) - 3*z*mean)
    zero(weighted(j,n) - weighted(j+1,n) - 3*z*mean
         - e[(1-j)%3] + e[(2-j)%3])
    if p == 2 and n < 3:
        low_eqs.append(weighted(j,n) - weighted(j+1,n))
assert S.linsolve(low_eqs+[mean-1], e) == {(1,1,1)}
# Recover e if a distinct weighted stock B is observable.
for n in range(18):
    read_mean = sum(weighted(j,n) for j in range(6))/36
    zero(read_mean-mean)
    for j in range(6):
        zero((stock(j,n)+1)*read_mean-weighted(j,n)-e[(2-j)%3])
h = S.symbols("h", positive=True)
a, c = S.symbols("a c", real=True)
squares = S.Matrix([(h+S.sqrt(2)*(a*S.cos(2*S.pi*k/3)+c*S.sin(2*S.pi*k/3)))**2/h**2
                    for k in range(3)])
offsets = S.Matrix([sum(squares)/3-squares[k] for k in range(2)])
jac = offsets.jacobian([a,c]).subs({a:0,c:0})
zero(jac.det()-4*S.sqrt(3)/h**2)
print("PASS inversion from separate weighted stocks, antipodal copies and angular rank two.")
print("PASS 648 occurrences. Transported class changes give equal weights, spatial offsets force equal squared samples.")

# Clipping the empirical affine continuation separately at normalized e values.
# L in (0,U), U<=1. Only the upper cap can act on L+(U-L)*e.
proposal = [L+(U-L)*v for v in e]
zero(sum(proposal)/3-(L+(U-L)*mean))
# At U=1 and mean=1 all three proposals must be >=1 to achieve average 1.
for idx in range(3):
    zero(proposal[idx].subs(U,1)-1 - (1-L)*(e[idx]-1))
# A nontrivial profile in the sampled space may concentrate at a single slot.
# This is a test input, not a fitted update. At U=1 its slot average is below 1.
assert S.simplify((sum([1,L,L])/3-1) + 2*(1-L)/3) == 0
print("PASS averaging and clipping order, including saturation.")
