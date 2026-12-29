"""ER100 | Two full updates of one signed real wave. Python 3.10+, offline.

Uses r19 (1.46-48), (2.2-4) with zero GraphForce and a common site frame.
The comparison assumes the same law at each step, 33 fixed positive O
coefficients and two optional contacts with independent nonnegative
coefficients at each step. Each coefficient is GraphSpeed^2 times an
off-diagonal wave weight. No physical profile or coefficient is chosen.

For each fixed schedule and fixed previous wave r, genericity is in the
ambient current wave x. It need not hold in an admitted Helicon sector.
ER77 p. 4 eliminates edges with two supplied profiles on a fixed graph.
Here the second profile is the first output and the optional links can
change. Exact inputs are the four 24-site slices r, x, y, z in that order.
"""
from fractions import Fraction
from itertools import combinations


def check(ok, name):
    if not ok:
        raise AssertionError(name)
    print("PASS |", name)


SITES = set(range(24))
BEAD = ([(i, (i+1) % 9) for i in range(9)]
        + [(0, 9), (2, 10), (4, 11), (9, 10), (10, 11), (11, 9)])
O = BEAD + [(i+12, j+12) for i, j in BEAD] + [(12, 0), (14, 2), (16, 4)]
TIPS = (15, 13)
UNION = O + [(j, 1) for j in TIPS]
RESERVED = {1, *TIPS}


def neighbors(edges, i):
    return {u+v-i for u, v in edges if i == u or i == v}


def layers():
    """Simultaneous deletion. Within a layer process edges once, in site order."""
    left = SITES.copy()
    while left - RESERVED:
        batch = sorted(i for i in left - RESERVED if len(neighbors(O, i) & left) <= 2)
        if not batch:
            raise AssertionError("unsolved interior")
        yield batch
        left.difference_update(batch)


def blocks():
    # Columns 0..32 are shared. The last four are (step, tip) in TIPS order.
    left = set(range(len(O)))
    for batch in layers():
        for i in batch:
            cols = sorted(e for e in left if i in O[e])
            if cols:
                yield [(t, i) for t in range(len(cols))], cols
            left.difference_update(cols)
    if left:
        raise AssertionError("unresolved O edges at reserved sites")
    for t in (0, 1):
        for j, tip in enumerate(TIPS):
            yield [(t, tip)], [33 + 2*t + j]


def equations(t, i):
    """Return column -> neighbor in row (t,i). A row entry is v_i - v_neighbor."""
    row = {e: u+v-i for e, (u, v) in enumerate(O) if i in (u, v)}
    for j, tip in enumerate(TIPS):
        if i in (1, tip):
            row[33 + 2*t + j] = 1 + tip - i
    return row


def recover(r, x, y, z):
    """Exact decoder. Returns the 33 O products, then X,Y at steps 0 and 1.

    A failed pivot is inconclusive. Test the whole system before claiming
    nonuniqueness. A bad residual or sign after full pivots excludes this
    exact fixed-backbone comparison for the supplied data.
    """
    waves = [tuple(map(Fraction, v)) for v in (r, x, y, z)]
    if any(len(v) != 24 for v in waves):
        raise ValueError("expected four labeled 24-site slices")
    matrix, rhs = {}, {}
    for t in (0, 1):
        before, now, after = waves[t:t+3]
        for i in SITES:
            matrix[t, i] = {e: now[i]-now[j] for e, j in equations(t, i).items()}
            rhs[t, i] = 2*now[i]-before[i]-after[i]
    w = {}
    for rows, cols in blocks():
        rem = [rhs[h] - sum(a*w[e] for e, a in matrix[h].items() if e in w)
               for h in rows]
        if len(cols) == 1:
            den = matrix[rows[0]][cols[0]]
            nums = rem
        else:
            a, b, c, d = (matrix[h][e] for h in rows for e in cols)
            den = a*d-b*c
            nums = [d*rem[0]-b*rem[1], a*rem[1]-c*rem[0]]
        if not den:
            raise ValueError("zero pivot, try the complete linear system")
        w.update((e, n/den) for e, n in zip(cols, nums, strict=True))
    if any(sum(a*w[e] for e, a in matrix[h].items()) != rhs[h] for h in rhs):
        raise ValueError("inconsistent wave residual")
    if any(v < 0 or (e < 33 and v == 0) for e, v in w.items()):
        raise ValueError("weight outside the declared support or sign class")
    return tuple(w[e] for e in range(37))


def verify():
    check(len(O) == 33 and len(set(map(frozenset, UNION))) == 35,
          "33 fixed edges plus two distinct optional links")
    batches = list(layers())
    check(batches == [[3, 5, 6, 7, 8, 17, 18, 19, 20], [4], [11, 16],
                      [9, 10, 23], [0, 2, 21, 22], [12, 14]],
          "six removal layers leave only 1, 13 and 15")
    # For y = 2x-r-L_0 x the coefficient of x_l in y_i for l != i is
    # the first effective edge coefficient. An outside l linked to one
    # triple member on O and absent from another even on UNION gives
    # unequal coefficients. The coefficient of x_l in the two-row minor
    # is therefore a nontrivial linear combination of x_i-x_j and x_i-x_k.
    exposed = set()
    for triple in combinations(sorted(SITES), 3):
        outside = SITES - set(triple)
        reaches = set.union(*(neighbors(O, i) for i in triple))
        common = set.intersection(*(neighbors(UNION, i) for i in triple))
        if outside & (reaches - common):
            exposed.add(triple)
    check(len(exposed) == 2024, "outside witness for every unordered site triple")
    check(0 in neighbors(O, 1) and all(0 not in neighbors(UNION, j) for j in TIPS),
          "site 0 certifies both second-slice optional contrasts as nonzero polynomials")
    # Every single first-slice pivot is a difference of distinct coordinates.
    # The square minor consists of diagonal blocks with these nonzero
    # polynomials. Their finite product is nonzero for each fixed schedule.
    seen, used, sizes = set(), set(), []
    for rows, cols in blocks():
        if seen.intersection(cols) or used.intersection(rows):
            raise AssertionError("reused column or equation")
        for t, i in rows:
            row = equations(t, i)
            if set(row)-seen != set(cols) or i in row.values():
                raise AssertionError("unexpected pivot support")
        if len(cols) == 2:
            i = rows[0][1]
            tri = tuple(sorted([i] + [equations(0, i)[e] for e in cols]))
            if rows != [(0, i), (1, i)] or tri not in exposed:
                raise AssertionError("missing two-row witness")
        sizes.append(len(cols))
        seen.update(cols)
        used.update(rows)
    check(sizes.count(2) == 12 and sizes.count(1) == 13,
          "12 two-row blocks, nine fixed single rows and four optional rows")
    check(seen == set(range(37)) and len(used) == 37,
          "full 37-column minor with 11 additional equations for residual checks")
    incidence = []
    for t in (0, 1):
        for e, (i, j) in enumerate(UNION):
            col = e if e < 33 else e + 2*t
            support = {k: equations(t, k)[col] for k in SITES if col in equations(t, k)}
            incidence.append(support == {i: j, j: i})
    check(all(incidence), "each slice uses both endpoint rows with opposite differences")
    try:
        recover(*([[0]*24]*4))
    except ValueError as exc:
        check("zero pivot" in str(exc), "silent wave gives no recovery certificate")
    else:
        raise AssertionError("silent wave was accepted")


if __name__ == "__main__":
    verify()
