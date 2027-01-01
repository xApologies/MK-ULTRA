"""Exact local Gram, class-frequency and phase-sum tests on the seven saved D4 rules."""
import csv
from pathlib import Path

import sympy as sp

if not __debug__:
    raise RuntimeError("Use assertions")
root = Path(__file__).resolve().parents[1] / "input"


def read(name):
    with (root / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


S = {(int(r["n"]), int(r["label"])): r for r in read("strand_history")}
J = {(int(r["n"]), int(r["j"])): r for r in read("joint_history")}
D = read("decisions")
N, sites, labels = range(18), range(6), range(36)
assert (len(S), len(J), len(D)) == (648, 108, 126)
e = (2, -1, -1)

# A pair (a,b) is the exact number a+b*eta, eta^2+eta+1=0.
zero = (0, 0)
powers = [(1, 0), (0, 1), (-1, -1)]


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(a, x):
    return a*x[0], a*x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c - b*d


def norm2(x):
    a, b = x
    return a*a - a*b + b*b


def tau(k):
    return scale(-1 if k % 2 else 1, powers[(-k) % 3])


def rank(M):
    return M.to_DM().rank()


def replay(case):
    # Inverting the key permutation at cut 2 fills in the cyclic past for
    # the comparison at cuts 0 and 1. No causal source of this past is assumed.
    f = {(int(r['s']), r['past'], int(r['r'])):
         (int(r['new_s']), r['new_past'], int(r['new_r']))
         for r in D if int(r['row']) == case}
    assert len(f) == 18 and set(f) == set(f.values())
    inv = {b: a for a, b in f.items()}
    initial = []
    for i in labels:
        j2 = int(S[1, i]['arrival_j'])
        k2 = ((j2-2) % 3, S[0, i]['move_or_wait']+S[1, i]['move_or_wait'], (i//2+2) % 3)
        initial.append((int(S[0, i]['j']), inv[inv[k2]]))
    state = initial
    blocks = []
    recorded = True
    for n in N:
        B = sp.zeros(6, 36)
        assert len(set(state)) == 36
        assert {k for j, k in state} == set(f)
        assert all(((j+3) % 6, k) in state for j, k in state)
        following = []
        for i, (j, k) in enumerate(state):
            B[j, i] = 1
            assert k[0] == (j-n) % 3 and k[2] == (i//2+n) % 3
            nxt = f[k]
            move = int(nxt[1][-1] == 'M')
            assert nxt == ((k[0]-1-move) % 3, k[1][1]+nxt[1][-1], (k[2]+1) % 3)
            assert not (k[0] == 2 and move)
            jnew = (j-move) % 6
            same = (j, jnew) == (int(S[n, i]['j']), int(S[n, i]['arrival_j']))
            if n < 2:
                assert same
            recorded &= same
            # F_j=eta^{-j}. A passive doubled phase has exponent -(2*move-1).
            assert (-jnew+1+j) % 3 == (1-2*move) % 3
            following.append((jnew, nxt))
        for j in sites:
            assert sum(B[j, :]) == int(J[n, j]['C_in_units36'])
            assert int(J[n, j]['H_over_h']) == (-1)**n * e[(j-n) % 3]
        blocks.append(B)
        state = following
    assert initial == state and recorded == (case == 5)
    return f, initial, blocks


def local_norm(case, blocks):
    m = next(m for m in range(1, 19) if rank(sp.Matrix.vstack(*blocks[:m])) == 36)
    for n in N:
        B = sp.Matrix.vstack(*(2*blocks)[n:n+m])
        assert rank(B[:-6, :]) == 34 and rank(B) == 36
    if case == 5:
        B = sp.Matrix.vstack(*blocks[:9])
        u = sp.eye(36)
        z = (u[:, 22]-u[:, 12]).row_join(u[:, 23]-u[:, 13])
        assert B*z == sp.zeros(54, 2) and rank(z) == 2
        assert [list(blocks[9][:, i]).index(1) for i in (12, 22, 13, 23)] == [0, 5, 3, 2]
    # No incoming to site 1 at the opening of update 1.
    assert all(blocks[1][1, i] <= blocks[0][1, i] for i in labels)
    assert int(J[1, 1]['H_over_h'])**2 == 4 and int(J[0, 1]['H_over_h'])**2 == 1
    return m


def cycles(f):
    todo = set(f)
    while todo:
        k = min(todo)
        C = []
        while k in todo:
            C.append(k)
            todo.remove(k)
            k = f[k]
        assert k == C[0]
        yield C


def test_profile(case, f, initial, blocks):
    order = sorted(f)
    T = sp.zeros(18)
    for i, key in enumerate(order):
        T[order.index(f[key]), i] = 1
    C = list(cycles(f))
    assert sorted(map(len, C)) == ([9, 9] if case in (4, 6) else [18])
    assert 18-rank(T + sp.eye(18)) == int(len(C) == 1)
    assert 18-rank(T - sp.eye(18)) == len(C)
    parity_diffs = []
    for cyc in C:
        p = [zero]*3
        v = [zero]*3
        for k, (s, h, r) in enumerate(cyc):
            p[s] = add(p[s], powers[r])
            v[s] = add(v[s], tau(-k))
        parity_diffs.append(add(p[1], scale(-1, p[2])))
        if len(cyc) == 9:
            assert tau(9) == (-1, 0)
            continue
        assert p == [(1, 1), (0, -1), (-1, 0)]
        assert v[1] != v[2]
        # One representative occurs at each opposite copy.
        assert all(sum(key == k for j, key in initial) == 2 for k in cyc)
        if case == 5:
            assert v == [(1, 1), (0, 1), (-1, -2)]
            assert sum(norm2(x) for x in v) == 5
            # The least-squares coefficient is -3 eta/5.
            # Numerators have common denominator 5. Test all 108 rows and
            # all 36 complex normal equations, with no floating point.
            a = [mul((0, -3), tau(-cyc.index(k))) for j, k in initial]
            normal = [zero]*36
            error = 0
            target = 0
            for n, B in enumerate(blocks):
                for j in sites:
                    s = (j-n) % 3
                    value = zero
                    ix = [i for i in labels if B[j, i]]
                    for i in ix:
                        value = add(value, mul(powers[n % 3], a[i]))
                    assert value == scale((-1)**n, mul((0, -3), v[s]))
                    target_num = 5*int(J[n, j]['H_over_h'])
                    residual = add(value, (-target_num, 0))
                    for i in ix:
                        normal[i] = add(normal[i], mul(powers[(-n) % 3], residual))
                    error += norm2(residual)
                    target += target_num**2
            assert normal == [zero]*36 and sp.Rational(error, target) == sp.Rational(7, 10)
    assert rank(sp.Matrix(parity_diffs)) == len(C)
    return 18-rank(T+sp.eye(18))


if __name__ == '__main__':
    # A symmetric real two-by-two form invariant under the sampled turn is scalar.
    R = sp.Matrix([[-1, -sp.sqrt(3)], [sp.sqrt(3), -1]])/2
    a, b, c = sp.symbols('a b c')
    G = sp.Matrix([[a, b], [b, c]])
    assert sp.linsolve(list(R.T*G*R-G), (a, b, c)) == {(c, 0, c)}
    lengths = []
    alt = []
    for case in range(1, 8):
        f, initial, blocks = replay(case)
        lengths.append(local_norm(case, blocks))
        alt.append(test_profile(case, f, initial, blocks))
    assert lengths == [10, 10, 12, 9, 10, 9, 13]
    assert alt == [1, 1, 1, 0, 1, 0, 1]
    print("PASS local Gram symmetry, all 18 cyclic starts. First full-rank window lengths", lengths)
    print("PASS saved nine-cut kernel and tenth-cut separation. Direct site-power test fails on first step.")
    print("PASS stationary alternating multiplicities", alt)
    print("PASS passive phase sums exclude exact vector fits on all seven routes, including separate parity test with real strengths.")
    print("PASS saved route complex least squares. Relative squared error exactly 7/10.")
