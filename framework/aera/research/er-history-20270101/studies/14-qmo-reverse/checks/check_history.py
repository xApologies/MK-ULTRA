"""Finite History observability on the saved comparison. No fitted parameters."""
from pathlib import Path
import csv
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1] / "input"
def read(name):
    with (root / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))

S = {(int(r["n"]), int(r["label"])): r for r in read("strand_history")}
J = {(int(r["n"]), int(r["j"])): r for r in read("joint_history")}
D = read("decisions")
N, sites, labels = range(18), range(6), range(36)
assert len(S) == 648 and len(J) == 108 and len(D) == 126
observed = [[int(S[n, i]["j"]) for i in labels] for n in N]
def incidence(pos):
    return sp.Matrix(6, 36, lambda j, i: int(pos[i] == j))

def replay(case):
    # Grant the distinction at update 2 from the archived cyclic offsets.
    rule = {(int(r["s"]), r["past"], int(r["r"])):
            (int(r["new_s"]), r["new_past"], int(r["new_r"]))
            for r in D if int(r["row"]) == case}
    assert len(rule) == 18 and set(rule) == set(rule.values())
    states = []
    for i in labels:
        j = int(S[1, i]["arrival_j"])
        h = S[0, i]["move_or_wait"] + S[1, i]["move_or_wait"]
        states.append((j, ((j-2) % 3, h, (i//2+2) % 3)))
    pos = observed[:2]
    for n in range(2, 18):
        pos.append([j for j, _ in states])
        assert all(k[0] == (j-n) % 3 for j, k in states)
        states = [((j - int(rule[k][1][-1] == "M")) % 6, rule[k]) for j, k in states]
    assert [j for j, _ in states] == pos[0]
    assert (pos == observed) == (case == 5)
    return [incidence(x) for x in pos]

def rank(M):
    return M.to_DM().rank()

R = [replay(i) for i in range(1, 8)]
B = R[4]
T = sp.Matrix.vstack(*B)
assert all(rank(sp.Matrix.vstack(*C)) == 36 for C in R)
assert all(C[n]*C[(n+1) % 18].T == B[n]*B[(n+1) % 18].T for C in R for n in N)
counts = [(C[3]*C[0].T)[3, 3] for C in R]
assert counts == [0, 1, 1, 0, 2, 1, 0]
assert len({tuple(C[4]*C[0].T) for C in R}) == 7
print("PASS equal one-step site counts for all seven routes. K(3,0)[3,3] =", counts)
print("PASS all seven K(4,0) blocks are distinct. All seven 18-cut matrices have rank 36.")

# Projection back to site-constant vectors in the counting inner product.
# The two inputs to receiver j are its residents and the arrivals from j+1.
for n in N:
    A, C = B[n], B[(n+1) % 18]
    P = C.T*(C*C.T).inv()*C
    loss = A*(sp.eye(36)-P)*A.T
    variance = sp.zeros(6)
    for j in sites:
        k = (j+1) % 6
        h = int(J[n, j]["held_units36"])
        m = int(J[n, k]["sent_to_jminus1_units36"])
        assert h > 0 and m in (0, 3)
        d = sp.eye(6)[:, j]-sp.eye(6)[:, k]
        variance += sp.Rational(h*m, h+m)*d*d.T
        if (n, j) == (2, 1):
            assert (h, m) == (5, 3)
        assert m or int(J[(n+1) % 18, k]["sent_to_jminus1_units36"]) > 0
    assert loss == variance
print("PASS 18 projection losses and all two-layer covers. Site 1 at layer 2 has factor 15/8.")

ranks = [rank(T[:6*k, :]) for k in range(1, 11)]
assert ranks == [6, 10, 14, 18, 22, 26, 30, 32, 34, 36]
print("PASS cumulative ranks for the recorded route", ranks)
for start in range(9):
    W = T[6*start:6*(start+10), :]
    # Pivot columns of W^T identify independent rows of W.
    I = list(W.T.to_DM().rref()[1])
    M = W[I, :]
    assert M.shape == (36, 36) and abs(M.to_DM().det()) == 1
    assert M.inv().to_DM().domain == sp.ZZ
    assert W*M.T*(M*M.T).inv() == W*M.inv()
    if start == 0:
        print("PASS first minor determinant", M.to_DM().det(), "zero-based rows", I)
print("PASS every consecutive ten-cut window has a unimodular minor.")
