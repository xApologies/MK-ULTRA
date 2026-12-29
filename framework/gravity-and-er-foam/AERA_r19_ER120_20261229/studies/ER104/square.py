"""ER104. Exact circulation interval for the conditional square in r19 §34.107.
No fitted strengths. All arithmetic in the exhaustive controls uses integer
inventory units for a finite check, not a calibration or a choice of native law.
"""

from itertools import product, permutations
from collections import defaultdict


def square(C, d, forward, reverse):
    """Return the inclusive interval of J_AB, offsets or None (infeasible).

    Orient A to B to C to D to A. J_i = J_AB - p_i. Inputs in that order.
    forward[i] and reverse[i] specify which transfers are allowed, and all
    allowed nonnegative amounts must be free subject to no same-step reuse.
    A missing activation or eligibility input is not an inactive link.
    Use exact real comparisons or exact integers/rationals for certification.
    """
    if not all(len(v) == 4 for v in (C, d, forward, reverse)):
        raise ValueError("Four entries per vector required")
    if not all(type(x) is bool for row in (forward, reverse) for x in row):
        raise ValueError("Complete directed eligibility required")
    if sum(d) != 0 or any(c < 0 or c+q < 0 for c, q in zip(C, d)):
        return None
    p = (0, d[1], d[1]+d[2], -d[0])
    lo = max(p[i-1] - C[i] for i in range(4))
    hi = min(p[i] + C[i] for i in range(4))
    for i in range(4):
        if not forward[i]:
            hi = min(hi, p[i])
        if not reverse[i]:
            lo = max(lo, p[i])
    return (lo, hi, p) if lo <= hi else None


def gross_ab(C, d, forward, reverse):
    """Return the inclusive range of the one-way amount from A to B or None.

    AB is edge zero. Both directions contribute to the same net count.
    All premises of square() apply, including no same-step reuse.
    """
    solution = square(C, d, forward, reverse)
    if solution is None:
        return None
    lo, hi, p = solution
    if not forward[0]:
        return (0, 0)
    if not reverse[0]:
        return (lo, hi)
    # At fixed x reserve the minimum necessary sends from A to D and
    # from B to C. The two upper bounds on gross AB are nondecreasing in x.
    return max(0, lo), min(C[0] - max(0, p[3]-hi), C[1] + min(hi, p[1]))


def witnesses(C, forward, reverse):
    """Enumerate integer gross sends from each site given eligibility."""
    sends = []
    for i, c in enumerate(C):
        sends.append([(a, b) for a in range(c+1) for b in range(c+1-a)
                      if (forward[i] or a == 0) and (reverse[i-1] or b == 0)])
    obtained = defaultdict(set)
    for row in product(*sends):
        d = tuple(row[i-1][0] + row[(i+1) % 4][1] - sum(row[i]) for i in range(4))
        obtained[d].add((row[0][0] - row[1][1], row[0][0]))
    return obtained


def contacts():
    """Build the square with an upper AB witness and distinct null ports."""
    # Rows are upper and lower, using the local q=xy chart then the role tag.
    # A,C use the lower seed type, B,D use the complementary seed type.
    null = (("100", "010"), ("001", "111")) * 2
    edges = [((i, null[i][i % 2]), ((i+1)%4, null[(i+1)%4][i % 2]))
             for i in range(4)]
    ports = {p for edge in edges for p in edge}
    assert len(ports) == 8 and all(q.count('1') % 2 for i, q in ports)
    source = {(i, f'{xy:02b}{i%2}') for i in range(4) for xy in range(4)}
    assert ports.issubset(source)
    outcomes = set()
    histories = set()
    for perm in permutations(range(4)):
        parts = {frozenset([v]) for v in source}
        for i in perm:
            a, b = edges[i]
            parts.remove(frozenset([a]))
            parts.remove(frozenset([b]))
            parts.add(frozenset([a,b]))
        outcomes.add(frozenset(parts))
        histories.add(perm)
    assert len(outcomes) == 1 and len(histories) == 24
    q = outcomes.pop()
    assert len(q) == 12 and sum(bool(s.intersection(ports)) for s in q) == 4
    print("PASS four distinct-port contacts give 12 classes, 4 null, 8 occupied")
    print("PASS 24 static generator orders give one partition, no event permissions inferred")


def tests():
    contacts()
    masks = list(product((False, True), repeat=8))
    examined = feasible = 0
    for C in product((0,1), repeat=4):
        # Every reachable d has entries in [-1, 2] since at most two
        # neighbors can contribute, each with at most one unit.
        candidates = [d for d in product(range(-1,3), repeat=4) if sum(d) == 0]
        for mask in masks:
            f, r = mask[:4], mask[4:]
            known = witnesses(C, f, r)
            for d in candidates:
                out = square(C, d, f, r)
                examined += 1
                if out is None:
                    assert d not in known
                    continue
                feasible += 1
                lo, hi, p = out
                xs = {x for x,t in known[d]}
                assert xs == set(range(lo, hi+1))
                first, last = gross_ab(C,d,f,r)
                assert {t for x,t in known[d]} == set(range(first,last+1))
                for x in xs:
                    J = [x-a for a in p]
                    assert all(J[i-1]-J[i] == d[i] for i in range(4))
                    assert all(max(0,J[i])+max(0,-J[i-1]) <= C[i] for i in range(4))
                    assert all((f[i] or J[i] <= 0) and (r[i] or J[i] >= 0) for i in range(4))
                if d == (0,0,0,0):
                    assert (hi>0) == (all(f) and all(C))
                    assert (lo<0) == (all(r) and all(C))
    print("PASS signed AB range matches direct enumeration,", examined, "cases,", feasible, "feasible")
    print("PASS gross AB range matches direct enumeration on the same cases")
    print("PASS zero-change circulation signs agree for every directed mask and binary inventory")
    for flags in product((False,True),repeat=8):
        f, r = flags[:4], flags[4:]
        C = (2,)*4
        for d, pairs in witnesses(C,f,r).items():
            lo, hi, _ = square(C,d,f,r)
            assert {x for x,t in pairs} == set(range(lo,hi+1))
            first, last = gross_ab(C,d,f,r)
            assert {t for x,t in pairs} == set(range(first,last+1))
    print("PASS square intervals include all integer outcomes with simultaneous gross sends")
    try:
        square((1,)*4,(0,)*4,(None,)*4,(False,)*4)
    except ValueError:
        print("PASS unknown eligibility rejected as incomplete information")
    else:
        raise AssertionError("Unknown eligibility must not be coerced")


if __name__ == "__main__":
    tests()
