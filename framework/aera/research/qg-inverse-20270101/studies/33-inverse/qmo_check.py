"""Independent exact checks for qmo_note.md. Requires Python 3 and SymPy.
Run: python -I -B -X utf8 qmo_check.py. No fit, network, or input writes.
"""
import csv
from hashlib import sha256
from pathlib import Path
import sympy as s


def same(a, b=0):
    if s.cancel(s.expand(a - b)) != 0:
        raise AssertionError((a, b))


def zero_vec(v):
    for a in v:
        same(a)


def require(test):
    if not test:
        raise AssertionError("unexpected source data")


# C, A and y are symbols, not adjustable coefficients in the checks.
x, y, C, A = s.symbols("x y C A", positive=True)
g0, rho = s.symbols("g rho", real=True)
V = C*rho**2*g0**2/2 + (2-A)*rho**2/2 + 3*C*y*rho**4/4
amp = s.sqrt(3*C)*rho
same(s.diff(V, g0), amp**2*g0/3)
same(s.sqrt(3*C)*(2*rho - s.diff(V, rho)), (A-y*amp**2-C*g0**2)*amp)
same(s.diff(V, rho, g0), 2*C*rho*g0)
# A general two-coordinate block checks the symplectic and sign conventions.
a, b, c = s.symbols("a b c", real=True)
M = s.Matrix([[a, b], [b, c]])
I, Z = s.eye(2), s.zeros(2)
J0 = Z.row_join(-I).col_join(I.row_join(Z))
T = Z.row_join(I).col_join((-I).row_join(M))
zero_vec(T*J0*T.T-J0)
# On every oriented skew-normal block of the stacked antisymmetric kernel.
sig = s.symbols("sigma", positive=True)
J = sig*s.Matrix([[0, -1], [1, 0]])
W = (sig*I-s.I*J)/2
zero_vec(-2*W.applyfunc(s.im)-J)
zero_vec(W-W.adjoint())
same(W.det())
same(W.trace(), sig)
print("PASS  D2 potential gradient, mixed coupling, step pairing, positive rank-one block")

# One symmetric spectral atom. The complex off-diagonal imaginary part cancels
# in the symmetric response. U_0, U_1, U_2 reconstruct the three moments.
z, h, k, sn, cs = s.symbols("z h k sn cs", real=True)
atom = s.Matrix([[a, h+s.I*k], [h-s.I*k, c]])
ret = -2*((cs-s.I*sn)*atom).applyfunc(s.im)
zero_vec((ret+ret.T)/2-2*sn*atom.applyfunc(s.re))
d1, d2, d3 = [s.chebyshevu(j, z) for j in range(3)]
zero_vec(s.Matrix([[d1, d2/2], [d2/2, (d3+d1)/4]]) -
         s.Matrix([1, z])*s.Matrix([[1, z]]))
print("PASS  symmetric response and first three Chebyshev moments")

src = Path(__file__).resolve().parent / "input" / "joint_history.csv"
digest = sha256(src.read_bytes()).hexdigest()
require(digest == "34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0")
with src.open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
data = {(int(row["n"]), int(row["j"])): row for row in rows}
N, L = 6, 18
require(len(rows) == len(data) == N*L)
B = s.Matrix(N, N, lambda i, j: int(i == j)-int((i+1) % N == j))
X, R, gap, D, F = [], [], [], [], []
for n in range(L):
    cut = [data[n,j] for j in range(N)]
    q = s.Matrix([int(r["H_over_h"]) for r in cut])
    require(q == s.Matrix([(-1)**n*(2,-1,-1)[(j-n)%3] for j in range(N)]))
    g = B*q
    for j,r in enumerate(cut):
        require(g[j] == int(r["gap_over_h"]))
        require(r["bond_to_jplus1"] == ("low" if g[j] == 0 else "high"))
    r = s.Matrix([x if u == 0 else 1 for u in g])
    X.append(q)
    R.append(r)
    gap.append(g)
    D.append(s.diag(*r.multiply_elementwise(g)))
    F.append(2*s.eye(N)-B.T*s.diag(*r)**2*B/3)
Aref = 2/x+y*x**2
Cref = (Aref-y-1-x)/9
for n in range(1,L-1):
    zero_vec(F[n]*X[n]-X[n-1]-X[n+1])
    for j in range(N):
        u = R[n][j]
        same((Aref-y*u**2-Cref*gap[n][j]**2)*u-R[n-1][j]-R[n+1][j])
print("PASS  108 site rows and both synchronized D2 recurrences at 16 interior cuts")
print("SHA256", digest)

# Differentiate the full update, including the R response. The impulse and
# observations use the same fixed vector within each window. X_t/sqrt(12)
# is normalized by dividing the final quadratic form by X_t.T X_t.
for t in range(L-3):
    v = X[t]
    norm2 = v.dot(v)
    same(norm2, 12)
    dq0, dq1 = s.zeros(N, 1), v
    dr0, dr1 = s.zeros(N, 1), s.zeros(N, 1)
    obs = [s.Integer(1)]
    for n in (t+1,t+2):
        dq2 = F[n]*dq1-dq0-s.Rational(2,3)*B.T*D[n]*dr1
        H = A*s.eye(N)-3*y*s.diag(*R[n])**2-C*s.diag(*gap[n])**2
        dr2 = H*dr1-dr0-2*C*D[n]*B*dq1
        dq0,dq1,dr0,dr1 = dq1,dq2,dr1,dr2
        obs.append(s.factor(v.dot(dq2)/norm2))
    zero_vec(D[t+2]*D[t+1]*B*v)
    r1,r2,r3 = obs
    same(r2,(3-x**2)/2)
    same(r3,(1-x**2)*(7-x**2)/6)
    test = s.factor(r1*(r3+r1)-r2**2)
    same(test,-(1-x**2)**2/12)
print("PASS  all 15 windows, projected three-lag determinant times four =",test)
print("Negative on 0 < x < 1. Test scope: fixed probe on the moving D2 tangent history.")
# Same absolute source and detector across different starting cuts.
v0 = X[0]
gain = [s.factor(v0.dot(F[t+1]*v0)/v0.dot(v0)) for t in range(L-2)]
for t,val in enumerate(gain):
    same(val, 1 if t % 3 == 2 else (3-x**2)/2)
same(gain[0]-gain[2], (1-x**2)/2)
print("PASS  fixed X0/sqrt(12) lag-two start dependence across 16 windows")

# Independently reproduce the curvature of the synthetic QMO test fixture.
# This does not invoke the repository's full installation-verification suite.
t0, z0, z1, z2 = coords = s.symbols("t z0 z1 z2", real=True)
metric = s.diag(-1, 1, (1+z0**2)**2, 1)
inverse = metric.inv()
idx = range(4)
def deriv(f,j):
    return s.diff(f,coords[j])
Gamma = {(i,j,k):s.cancel(sum(inverse[i,m]*(deriv(metric[m,k],j)
             +deriv(metric[m,j],k)-deriv(metric[j,k],m))/2 for m in idx))
         for i in idx for j in idx for k in idx}
Ric = s.Matrix(4,4,lambda i,j: sum(deriv(Gamma[k,i,j],k)
        -deriv(Gamma[k,k,i],j) + sum(Gamma[k,k,l]*Gamma[l,i,j]
        -Gamma[k,j,l]*Gamma[l,k,i] for l in idx) for k in idx))
scalar = s.cancel((inverse*Ric).trace())
same(scalar, -4/(1+z0**2))
same((Ric-scalar*metric/2)[0,0], -2/(1+z0**2))
print("PASS  synthetic GR check: scalar curvature -4/(1+z0^2), G_tt = -2/(1+z0^2)")

# Signed co-moving field plane. Check full impulse matrices in all 15 windows.
def simplify_matrix(m):
    return m.applyfunc(s.factor)

Tfield = s.Matrix(N, N, lambda i,j: -int((i-j-1)%N == 0))
basis = (X[0]/s.sqrt(12)).row_join((X[1]+X[2])/6)
zero_vec(basis.T*basis-s.eye(2))
frames = [Tfield**t*basis for t in range(L)]
kernels = []
for t in range(L-3):
    q1 = frames[t]
    q2 = F[t+1]*q1
    r2vec = -2*C*D[t+1]*B*q1
    q3 = F[t+2]*q2-q1-s.Rational(2,3)*B.T*D[t+2]*r2vec
    raw = [simplify_matrix(frames[t+j].T*qj) for j,qj in enumerate((q1,q2,q3),1)]
    if t == 0:
        kernels = raw
    else:
        for actual,reference in zip(raw,kernels):
            zero_vec(actual-reference)
H1,H2,H3 = [simplify_matrix((m+m.T)/2) for m in kernels]
zero_vec(H1-s.eye(2)/2)
zero_vec(H2-s.diag((x**2-2)/2,-(x**2+2)/6))
schur = simplify_matrix(H3+H1-H2*H1.inv()*H2)
zero_vec(schur-s.diag(-2*(1-x**2)*(4-x**2)/3,-24*C))
p = s.symbols("p", real=True)
d1,d2,d3 = [p*m[0,0]+(1-p)*m[1,1] for m in (H1,H2,H3)]
same(d1*(d3+d1)-d2**2,
     -p*(1-x**2)*(8+x**2+4*p*(1-x**2))/9-12*C*(1-p))
print("PASS  signed co-moving response, 15 stationary windows, both Schur entries negative")
print("PASS  strict determinant obstruction for every real co-moving field mixture")
