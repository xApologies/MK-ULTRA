"""Exact six-site D2 tests. The angular laws are conditional comparisons."""
from pathlib import Path
import csv
import sympy as s

if not __debug__:
    raise RuntimeError("Enable Python assertions")
data = Path(__file__).resolve().parents[1] / "input" / "joint_history.csv"
with data.open(newline="") as stream:
    rows = list(csv.DictReader(stream))
J = {(int(a["n"]), int(a["j"])): a for a in rows}
assert len(J) == len(rows) == 108
sites = range(6)
I, O = s.eye(6), s.zeros(6)
D = I - I[[1, 2, 3, 4, 5, 0], :]
ones = s.ones(6, 1)
t = s.symbols("t", real=True)  # squared low-to-high amplitude ratio

def low(n, j):
    return (j - n) % 3 == 1

def q(n):
    return s.Matrix([(-1)**(n % 2) * (2, -1, -1)[(j-n) % 3] for j in sites])

def matrix(n, ratio):
    weights = s.diag(*[ratio if low(n, j) else 1 for j in sites])
    return 2 * I - D.T * weights * D / 3

def steps(ratio):
    B = [I.row_join(O), O.row_join(I)]
    for n in range(1, 5):
        B.append((matrix(n, ratio)*B[n] - B[n-1]).applyfunc(s.expand))
    return B

for n in range(18):
    assert (matrix(n, t)*q(n) - q(n-1) - q(n+1)).applyfunc(s.expand) == s.zeros(6, 1)
    for j in sites:
        rec = J[n, j]
        assert int(rec["H_over_h"]) == q(n)[j]
        assert (rec["bond_to_jplus1"] == "low") == low(n, j)
        assert int(rec["gap_over_h"]) == (D*q(n))[j]
        assert int(rec["gap_over_h"])**2 == (0 if low(n, j) else 9)
        assert int(rec["Z_angle_mod6"]) == (-2*j-n) % 6
print("PASS 108 retained amplitudes, phases and edge gaps. The moving wave holds symbolically.")

# Equality of r and the scalar bridge equation force zero gaps on low edges.
# There the wave equation is unchanged by replacing their weights by high weights.
B = steps(1)
C = s.Matrix.vstack(*[(D*b)[[j for j in sites if low(n, j)], :]
                       for n, b in enumerate(B)])
assert [C[:2*k, :].rank() for k in range(1, 7)] == [2, 4, 6, 7, 8, 9]
assert C.extract([0, 1, 2, 3, 4, 5, 6, 8, 10],
                 [0, 1, 2, 3, 4, 6, 7, 8, 9]).det() == s.Rational(128,729)
uniform = s.Matrix.hstack(ones.col_join(ones), s.zeros(6, 1).col_join(ones))
kernel = uniform.row_join(q(0).col_join(q(1)))
assert kernel.rank() == 3 and C*kernel == s.zeros(12, 3)
print("PASS six low-gap cuts give rank 9 of 12. Only the recorded shape and two uniform modes remain.")

# The scalar first variation instead forces zero high-edge gaps.
B = steps(t)
T = s.Matrix.vstack(*[(D*b)[[j for j in sites if not low(n, j)], :]
                       for n, b in enumerate(B[:3])])
minor = T.extract(range(10), [0, 1, 2, 3, 4, 6, 7, 8, 9, 10]).det(method="domain-ge")
assert s.factor(minor - 2*(t-3)/3) == 0
assert (T*uniform).applyfunc(s.expand) == s.zeros(12, 2)
print("PASS fixed-bridge scalar linearization has rank 10 of 12 on three cuts.")

# A common-frame sample of the real 0 and +/-2 angular harmonics.
# Scale the two angular input columns to use rational-valued trigonometric tables.
samples = []
for n, b in enumerate(B):
    theta = [s.pi*int(J[n,j]["Z_angle_mod6"])/3 for j in sites]
    u = s.diag(*[s.simplify(2*s.cos(2*p)) for p in theta])
    v = s.diag(*[s.simplify(2*s.sin(2*p)/s.sqrt(3)) for p in theta])
    assert u == s.diag(*[(2, -1, -1)[(j-n) % 3] for j in sites])
    assert v == s.diag(*[(0, 1, -1)[(j-n) % 3] for j in sites])
    samples.append(s.Matrix.hstack(u*b, v*b, b))
R = s.Matrix.vstack(*samples)
assert R.shape == (36, 36)
assert (R*s.zeros(24, 1).col_join(q(0)).col_join(q(1)) -
        s.Matrix.vstack(*[q(n) for n in range(6)])).applyfunc(s.expand) == s.zeros(36,1)
quadratic = t**2 - 7*t + 8
cubic = 3*t**3 - 26*t**2 + 72*t - 65
expected = s.Rational(2**40, 3**22)*(t-4)**7*(t-1)**3*quadratic**2*cubic**2
assert s.expand(R.det(method="domain-ge")-expected) == 0
assert quadratic.subs(t,1) == 2 and cubic.subs(t,1) == -16
assert s.expand(s.diff(cubic,t) - (9*t**2 + 52*(1-t) + 20)) == 0
print("PASS common-frame samples have rank 36 on six cuts for 0 < x < 1. Conditional observation law only.")

# Conditional average of the squared angular edge gap.
theta, a, b, scalar, h = s.symbols("theta a b s h", real=True)
modes = s.Matrix([1, s.sqrt(2)*s.cos(2*theta), s.sqrt(2)*s.sin(2*theta)])
gram = (modes*modes.T).applyfunc(lambda z: s.integrate(z, (theta,0,s.pi))/s.pi)
assert gram == s.eye(3)
total = s.Matrix([scalar, a, b])
norm = (total.T*gram*total)[0]
assert norm == scalar**2 + a**2 + b**2
assert s.simplify(norm.subs(scalar, s.sqrt(h*h-a*a-b*b)) - h*h) == 0
assert s.Matrix([norm]).jacobian(total).subs({scalar:h,a:0,b:0}) == s.Matrix([[2*h,0,0]])
print("PASS normalized angular feedback allows both tangents at a pure scalar. Keeping the scalar mean fixed leaves no finite pair.")
