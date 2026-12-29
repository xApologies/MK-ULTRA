"""ER101. Alternative simultaneous lifts of the full-diagonal pattern.

Python 3.10+, standard library only. Use a fixed xyz chart. A site is encoded
as 4*x + 2*y + z, and a column as 2*x + y. These are bit addresses. None
of the integers below is a physical coefficient, probability or rate.

Only the closure PATTERN of a full diagonal and complementary layers is
imposed here. This does not license any flip in the R sequence, alter the
protected chirality or existence occupancy in Nature section N.14, or
identify movement of occupants with relational traversal. Section 34.897
of r19 has a scaffold involution. It does not specify occupant transport.
We conditionally test a number-preserving, collision-free one-bit matching
at each step, considered before any additional spectral or history tests.
"""

from collections import Counter, defaultdict
from itertools import permutations, product


def check(test, label):
    if not test:
        raise AssertionError(label)
    print("PASS |", label)


U = tuple(i for i in range(8) if i.bit_count() % 2 == 0)
V = tuple(i for i in range(8) if i not in U)


def chirality(sites):
    """Labels under (7.10) only. No historical R/L byte name is presumed."""
    bottom = {i >> 1 for i in sites if i % 2 == 0}
    top = {i >> 1 for i in sites if i % 2 == 1}
    if set(range(4)) - bottom == top:
        if bottom == {0, 3}:
            return 1
        if bottom == {1, 2}:
            return -1
    return None


def neighbor(i, j):
    return (i ^ j) in (4, 2, 1)


def matchings(starts, ends):
    return [dict(zip(starts, p)) for p in permutations(ends)
            if all(neighbor(i, j) for i, j in zip(starts, p))]


def trace(word):
    current = U
    paths = [current]
    history = [chirality(current)]
    for m in word:
        if set(current) != m.keys() or not all(neighbor(i, m[i]) for i in current):
            raise AssertionError("incompatible move")
        current = tuple(m[i] for i in current)
        if len(set(current)) != 4 or chirality(current) is None:
            raise AssertionError("collision or forbidden occupancy pattern")
        history.append(chirality(current))
        paths.append(current)
    return tuple(paths), tuple(history)


def vertical(paths):
    """Four individual records, followed by totals. Orient z from 0 to 1."""
    entries = [[0] * 4 for _ in U]
    for before, after in zip(paths, paths[1:]):
        for row, (i, j) in zip(entries, zip(before, after)):
            if i ^ j == 1:
                row[i >> 1] += (j & 1) - (i & 1)
    return tuple(map(tuple, entries)), tuple(map(sum, zip(*entries)))


def cycles(p):
    f = dict(zip(U, p))
    todo = set(U)
    parts = []
    while todo:
        i = min(todo)
        length = 0
        while i in todo:
            todo.remove(i)
            length += 1
            i = f[i]
        parts.append(length)
    return tuple(sorted(parts))


def decode_vertical(p, total):
    """Two-step individual vertical records given full endpoints and totals."""
    out = []
    for i, j in zip(U, p):
        s = (j & 1) - (i & 1)
        v = [0] * 4
        if s:
            # A final vertical move into j cannot cancel a first-step move
            # out of j in its column. That would collide at the intermediate.
            column = (j if s * total[j >> 1] == 1 else i) >> 1
            v[column] = s
        out.append(tuple(v))
    return tuple(out)


def simultaneous(axes):
    bits = {"x": 4, "y": 2, "z": 1}
    return trace([{i: i ^ bits[axis] for i in (U if k % 2 == 0 else V)}
                  for k, axis in enumerate(axes)])


def verify():
    check({frozenset(i for i in range(8) if mask >> i & 1)
           for mask in range(256)
           if chirality({i for i in range(8) if mask >> i & 1}) is not None}
          == {frozenset(U), frozenset(V)},
          "full-diagonal pattern with complementary layers gives exactly two supports")
    check(all(chirality(set(U) - {i} | {j}) is None
              for i in U for j in V if neighbor(i, j)),
          "all twelve isolated one-bit hops violate the closed pattern")
    A, B = matchings(U, V), matchings(V, U)
    check(len(A) == len(B) == 9 and all({j: i for i, j in a.items()} in B for a in A),
          "nine perfect matchings each way, closed under reversal")
    # This only restricts an individually equivariant matching. An invariant
    # set of choices may include non-invariant matchings in the same orbit.
    def exchange(i):
        return (i & 1) | ((i & 2) << 1) | ((i & 4) >> 1)

    def turn(i):
        return i ^ 6

    def equivariant(M, g):
        return [a for a in M if all(a[g(i)] == g(a[i]) for i in a)]

    check(all(equivariant(M, exchange) == [{i: i ^ 1 for i in starts}]
              for starts, M in ((U, A), (V, B))),
          "exchange-equivariant individual matching is uniquely vertical at both steps")
    fwd, rev = equivariant(A, turn), equivariant(B, turn)
    check(len(fwd) == len(rev) == 5 and
          Counter(a[0] for a, b in product(fwd, rev) if b[a[0]] == 5) == {1: 2, 4: 2},
          "half-turn individually permits five matchings each way and two pairs per target route")
    # Positive arrows relative to the ORIGINAL full-diagonal chart in
    # ER100 (9) are horizontal U->V and vertical V->U. Reverse for j<0.
    # In the separate test calculating arrows from CURRENT occupancy,
    # the same sign now gives the same kind of exit on both steps.
    def restrict(M, vertical_only):
        return [a for a in M if all(((i ^ j) == 1) == vertical_only
                                    for i, j in a.items())]

    for sign in (+1, -1):
        fwd, rev = restrict(A, sign < 0), restrict(B, sign > 0)
        pairs = list(product(fwd, rev))
        via = [a[0] for a, b in pairs if b[a[0]] == 5]
        delta = tuple(sign*x for x in (-1, 1, 1, -1))
        if len(pairs) != 4 or via != ([4, 4] if sign > 0 else [1, 1]):
            raise AssertionError("incorrect directed histories")
        if any(vertical(trace(m)[0])[1] != delta for m in pairs):
            raise AssertionError("incorrect signed column totals")
        rebuilt = restrict(B, sign < 0)
        if any(b[a[0]] == 5 for a, b in product(fwd, rebuilt)):
            raise AssertionError("recomputed arrows would require a change of kind")
    check(True, "fixed ER100 arrows leave two witnesses via 100 for positive sign and two via 001 for negative")
    check(True, "redefining the same sign by current occupancy at each step excludes both target routes")
    ends, lifts = defaultdict(list), defaultdict(set)
    data = defaultdict(set)
    for a, b in product(A, B):
        path, signs = trace((a, b))
        p = path[-1]
        k = tuple(j ^ 7 for j in path[1])
        if signs != (1, -1, 1) or any(t in (i, j) for t, i, j in zip(k, U, p)):
            raise AssertionError("bad signs or forbidden odd site")
        ends[p].append(path[1][0])
        lifts[p].add(k)
        individual, total = vertical(path)
        if decode_vertical(p, total) != individual:
            raise AssertionError("vertical decoder")
        if p[0] == 5 and (total[2] > 0) != (path[1][0] == 4):
            raise AssertionError("target crossing sign")
        data[p].add(individual)
    check(sum(map(len, ends.values())) == 81 and len(ends) == 24,
          "all 81 ordered pairs have sign history +,-,+ and realize 24 final permutations")
    check(all(lifts[p] == {k for k in permutations(U)
                           if all(t not in (i, j) for t, i, j in zip(k, U, p))}
              for p in permutations(U)),
          "independent complement-label exclusion test reproduces every matching lift")
    check(Counter((cycles(p), len(v)) for p, v in ends.items())
          == {((1, 1, 1, 1), 9): 1, ((1, 1, 2), 4): 6, ((2, 2), 4): 3,
              ((1, 3), 3): 8, ((4,), 2): 6},
          "identity, swap, double swap, 3-cycle and 4-cycle have 9,4,4,3,2 lifts respectively")
    rows = {p: (v.count(4), v.count(1)) for p, v in ends.items() if p[0] == 5}
    check(rows == {(5, 0, 3, 6): (2, 1), (5, 0, 6, 3): (1, 1),
                   (5, 3, 0, 6): (2, 2), (5, 3, 6, 0): (1, 2),
                   (5, 6, 0, 3): (2, 2), (5, 6, 3, 0): (1, 1)}
          and tuple(map(sum, zip(*rows.values()))) == (9, 9),
          "all six assignments sending 000 to 101 allow both middles, nine witnesses per route")
    check(all(len({k[row] ^ 7 for k in lifts[p]}) == 2
              for p in ends for row, (i, j) in enumerate(zip(U, p)) if i != j),
          "both shortest two-step middles survive every labeled endpoint assignment for distinct sites")
    check(Counter(map(len, data.values())) == {1: 4, 2: 10, 3: 8, 4: 2},
          "individual vertical records recovered on all 81 blocks, up to four records per endpoint assignment")
    xz, sxz = simultaneous("xz")
    zx, szx = simultaneous("zx")
    check(sxz == szx and xz[-1] == zx[-1] == (5, 6, 0, 3)
          and xz[1][0] == 4 and zx[1][0] == 1
          and vertical(xz)[1] == (-1, 1, 1, -1) and vertical(zx)[1] == (1, -1, -1, 1),
          "two commuting coordinate flips give equal labeled endpoints and opposite vertical totals")
    a, sa = simultaneous("xzxz")
    b, sb = simultaneous("zxzx")
    c, sc = simultaneous("zyzy")
    check(sa == sb == sc == (1, -1, 1, -1, 1) and a[-1] == b[-1] == c[-1] == U
          and vertical(a)[1] == (-2, 2, 2, -2) and vertical(b)[1] == (2, -2, -2, 2),
          "four flips restore every identity with opposite nonzero signed traversal records")
    check(all(vertical(b[k:k+2])[1] == vertical(c[k:k+2])[1] for k in range(4))
          and vertical(b)[0][0] == (1, 0, -1, 0) and vertical(c)[0][0] == (1, -1, 0, 0),
          "even stepwise totals and final labels may lose a marked route if intermediate endpoints are dropped")


if __name__ == "__main__":
    verify()
