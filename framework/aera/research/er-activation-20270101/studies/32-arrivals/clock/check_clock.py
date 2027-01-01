"""Exhaust all adjacent paid pairs, retaining the intervening silent marks.

No ER rate, update schedule, or selection probability is supplied here.
The finite and periodically extended occurrence comparisons are separated.
"""
from collections import Counter
from csv import DictReader
from hashlib import sha256
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

root = Path(__file__).resolve().parent.parent
language = root / "language" / "periodic.py"
with redirect_stdout(StringIO()):
    data = run_path(str(language))
edges, phase, signed, stock, cyclic, start = (
    data[k] for k in ("edges", "phase", "signed", "stock", "T", "start")
)
finite = {u: {j: (a, v) for j, a, v in row} for u, row in data["g"]["arcs"].items()}


def next_payment(graph, u, receiver, previous=(), silent=()):
    """Stop a branch at its first positive debit, even at a different site."""
    assert u not in previous, "silent cycle"
    for mark, (debit, v) in graph[u].items():
        if debit:
            if mark == receiver:
                yield silent, debit, v
        else:
            yield from next_payment(
                graph, v, receiver, previous + (u,), silent + (mark,)
            )


def pairs(graph):
    for u, row in graph.items():
        for j, (arrival, v) in row.items():
            if arrival:
                for silent, onward, _ in next_payment(graph, v, (j - 1) % 6):
                    yield u, j, silent, arrival, onward


def relative(j, silent):
    return tuple((k - j) % 6 for k in silent)


plain = {(q, j, s) for q, j, s, a, b in pairs(edges)}
patterns = Counter({(): 5, (1,): 1, (3,): 1, (5,): 4, (5, 2): 1, (2, 5): 1})
for j in range(6):
    assert Counter(relative(k, s) for _, k, s in plain if k == j) == patterns
assert len(plain) == 78
print("PASS 78 adjacent phase paths. Per sender, 5 immediate, 2 remote-only,"
      " 4 local-only, 2 both.")


def walk(graph, u, word):
    states, movers = [u], []
    for j in word:
        moved, u = graph[u][j]
        states.append(u)
        movers.append(moved)
    return states, movers


def angle(u, j):
    r = signed(u)
    return (r[j - 1] - r[j]) % 6


half = F(1, 2)
cosine = (1, half, -half, -1, -half, half)


def inspect(graph, label):
    lifted = Counter()
    counts = Counter()
    for u, j, s, a, b in pairs(graph):
        i = (j - 1) % 6
        k, n = len(s), len(a & b)
        assert len(a) == len(b) == 3 and u[j] == u[i]
        assert n == s.count(i) == int(phase(u)[i] == "2")
        assert 0 <= n <= 1
        states, _ = walk(graph, u, (j,) + s)
        # Cut 0 before arrival, cut 1 after arrival, final cut before payment.
        assert (angle(u, j), angle(u, i)) == (2, 2 - n)
        for t, v in enumerate(states[1:], 1):
            local = s[: t - 1].count(i)
            assert (angle(v, j), angle(v, i)) == (3 - local, 2 - n + local)
        for v in states[:2]:
            assert cosine[angle(v, i)] + half == n
        f = states[-1]
        assert cosine[angle(f, i)] == -half
        assert 2 * (1 + cosine[angle(f, j)]) == n
        # Read cut r can affect cut r+1 under a pre-state one-update clock.
        slots = tuple(range(1, len(states) - 1))
        assert len(slots) == k
        if n:
            post_local = [r for r in slots if r >= 2 + s.index(i)]
            assert len(post_local) == int(relative(j, s) == (5, 2))
        lifted[phase(u), j, s] += 1
        counts[n, k] += 1
    assert set(lifted) == plain
    if graph is finite:
        assert counts == {(0, 0): 178, (0, 1): 70, (1, 1): 136, (1, 2): 68}
    else:
        assert counts == {(0, 0): 180, (0, 1): 72, (1, 1): 144, (1, 2): 72}
    print("PASS", label, sum(counts.values()), "adjacent lifted paths."
          " (overlap, silent length)", dict(sorted(counts.items())))
    return lifted


finite_counts = inspect(finite, "18-layer horizon")
periodic_counts = inspect(cyclic, "cyclic extension")
assert set(periodic_counts.values()) == {6}
assert all(v <= periodic_counts[t] for t, v in finite_counts.items())


def sample(prefix, q, word):
    u = walk(finite, start, map(int, prefix))[0][-1]
    assert phase(u) == q
    path, moves = walk(finite, u, map(int, word))
    assert tuple(map(len, moves)) == (3,) + (0,) * (len(word) - 2) + (3,)
    return path, [stock[phase(v)] for v in path], moves[0], moves[-1]


x, sx, ax, bx = sample("14", "002002", "055")
y, sy, ay, by = sample("10432215054", "120220", "035")
assert sx == sy and len(ax & bx) == 1 and not ay & by
assert (cosine[angle(x[0], 5)], cosine[angle(y[0], 5)]) == (half, -half)
print("PASS equal interval lengths and stock traces, distinct pre-arrival cosines.")

x, sx, ax, bx = sample("143", "002202", "0525")
y, sy, ay, by = sample("143", "002202", "0255")
assert (sx, ax, bx) == (sy, ay, by) and len(ax & bx) == 1
assert [i for i, (u, v) in enumerate(zip(x, y)) if u != v] == [2]
assert phase(x[3]) == "201201"
assert (cosine[angle(x[2], 5)], cosine[angle(y[2], 5)]) == (-half, half)
print("PASS same prefix and mover sets. Order changes only cut 2."
      " Gate state rejoined at 201201.")
assert len(finite[x[2]][5][0]) == 3 and not finite[y[2]][5][0]

# Restrict the comparison to the inherited two-round schedules.
rounds = data["g"]["W"]
segments = {}
for w in rounds:
    states, moves = walk(finite, start, map(int, w))
    paid = [t for t, team in enumerate(moves) if team]
    for t, f in zip(paid, paid[1:]):
        if (w[t], w[f]) == ("0", "5"):
            assert w not in segments and f == 6
            assert len(moves[t] & moves[f]) == 1
            assert phase(states[f]) == "201201"
            segments[w] = w[t:f + 1]
assert Counter(segments.values()) == {"055": 40, "0525": 30, "0255": 30}
for w, segment in segments.items():
    if segment == "0525":
        other = w[:4] + "25" + w[6:]
        assert segments[other] == "0255"
        x, a = walk(finite, start, map(int, w))
        y, b = walk(finite, start, map(int, other))
        assert a == b and x[:5] == y[:5] and x[6:] == y[6:]
        assert x[5] != y[5] and stock[phase(x[5])] == stock[phase(y[5])]
        assert len(finite[x[5]][5][0]) == 3 and not finite[y[5]][5][0]
        assert w[:5] + "5" + w[6:] not in rounds
print("PASS 100 of 400 two-round schedules. All use the gate at mark cut 6."
      " 40 shorter paths and 30 pairs with the same movers and stock traces.")

# Stage 27 field inverse translated to the 5-to-4 contact at round cut 1.
source = language.parent.parent / "input" / "joint_history.csv"
assert sha256(source.read_bytes()).hexdigest() == (
    "34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0"
)
with source.open(encoding="utf8", newline="") as stream:
    field = {(int(r["n"]), int(r["j"])): F(r["H_over_h"]) for r in DictReader(stream)}
for n in range(1, 17, 3):
    g4, g5 = field[n, 4] - field[n, 5], field[n, 5] - field[n, 0]
    sign = (-1) ** ((n - 1) // 3)
    assert (g4, g5) == (-3 * sign, 0)
    assert tuple(sign * field[t, 5] for t in range(n - 1, n + 2)) == (-1, 1, 2)
    weight = 3 * (2 * field[n, 5] - field[n - 1, 5] - field[n + 1, 5]) / (-g4)
    assert weight == 1
print("PASS conditional homogeneous field inverse. W4 = 1 at cuts 1, 4, 7, 10, 13, 16.")
