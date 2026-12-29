"""ER106. Labeled-set checks for the A, B, C, D square.

The incidence convention is A0~B0, B1~C1, C0~D0, D1~A1.  These are
comparisons of finite carriers. No candidate map is declared executable.
No physical amounts, rates, or transport coefficients enter the checks.
Run with Python 3, with assertions enabled.
"""
from itertools import permutations, product

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

SEEDS = "ABCD"
HAND = dict(zip(SEEDS, "LRLR"))
CORNERS = tuple(product(range(2), repeat=2))


def mirror(x):
    row, col = x
    return row, 1 - col


def label(s, x):
    diagonal = x[0] == x[1]
    return "E" if diagonal == (HAND[s] == "L") else "N"


def port(s, index):
    """The two null corners are indexed by row."""
    (x,) = (x for x in CORNERS if x[0] == index and label(s, x) == "N")
    return s, x


SEAMS = tuple((port(s, i % 2), port(SEEDS[(i + 1) % 4], i % 2))
              for i, s in enumerate(SEEDS))
assert SEAMS[1] == (("B", (1, 1)), ("C", (1, 0)))


def quotient(seeds, seams):
    """Map each tagged occurrence to its class. Registered pairs are disjoint."""
    q = {(s, x): frozenset([(s, x)]) for s in seeds for x in CORNERS}
    for a, b in seams:
        assert len(q[a]) == len(q[b]) == 1
        assert label(*a) == label(*b) == "N"
        q[a] = q[b] = frozenset([a, b])
    assert len(set(q.values())) == len(q) - len(seams)
    for s in seeds:
        assert len({q[s, x] for x in CORNERS}) == 4
    return q


def comparison(q, s, t):
    """Partial j_t inverse after j_s. Only the actual intersection is read."""
    inverse = {q[t, y]: y for y in CORNERS}
    return {x: inverse[q[s, x]] for x in CORNERS if q[s, x] in inverse}


def descend(q, f):
    """Unique endomap induced by a total label-preserving occurrence map, if any."""
    result = {}
    for a, cls in q.items():
        b = f(*a)
        assert b in q and label(*a) == label(*b)
        if result.setdefault(cls, q[b]) != q[b]:
            return None
    return result


def bijective(action):
    return action is not None and set(action) == set(action.values())


def induced(q, targets):
    """Retain local coordinates within a hand, reflect columns between hands."""
    def f(s, x):
        t = targets.get(s, s)
        return t, x if HAND[s] == HAND[t] else mirror(x)
    return descend(q, f)


def check_fold(action, image):
    assert action is not None and not bijective(action)
    assert set(action.values()) == image
    assert all(action[y] == y for y in image)
    assert all(action[action[x]] == action[x] for x in action)


def seam_and_square():
    pair = quotient("BC", [SEAMS[1]])
    square = quotient(SEEDS, SEAMS)
    for q in (pair, square):
        assert comparison(q, "B", "C") == {(1, 1): (1, 0)}
        assert comparison(q, "C", "B") == {(1, 0): (1, 1)}
    assert comparison(square, "A", "C") == {}
    ab, bc, cd, da = (square[a] for a, b in SEAMS)
    assert all(square[a] == square[b] for a, b in SEAMS)
    assert len({ab, bc, cd, da}) == 4
    assert set(comparison(square, "A", "B").values()).isdisjoint(
        comparison(square, "B", "C"))
    print("PASS  BC intersection is B1~C1 only. AB arrives outside its domain.")

    # All label maps B -> C agreeing with the identity on the shared point.
    # A prescribed map determines one retraction of the pair. No such choice
    # is selected by the pushout universal property itself.
    extensions = []
    for images in product(CORNERS, repeat=4):
        g = dict(zip(CORNERS, images))
        if any(label("B", x) != label("C", g[x]) for x in CORNERS):
            continue
        action = descend(pair, lambda s, x: ("C", g[x] if s == "B" else x))
        if action is not None:
            check_fold(action, {pair["C", x] for x in CORNERS})
            extensions.append(g)
    assert len(extensions) == 8
    assert sum(len(set(g.values())) == 4 for g in extensions) == 2
    assert {x: mirror(x) for x in CORNERS} in extensions
    print("PASS  8 label-preserving BC retractions. 2 restrict to bijections B -> C.")

    flip = {"B": "C", "C": "B"}
    swap = induced(pair, flip)
    assert bijective(swap) and swap[bc] == bc
    assert all(swap[swap[x]] == x for x in swap)
    assert sum(x == y for x, y in swap.items()) == 1
    check_fold(induced(pair, {"B": "C"}), {pair["C", x] for x in CORNERS})
    assert induced(square, flip) is None
    assert induced(square, {"B": "C"}) is None
    fold = induced(square, {"A": "D", "B": "C"})
    check_fold(fold, {square[s, x] for s in "CD" for x in CORNERS})
    assert len(fold) == 12 and len(set(fold.values())) == 7
    assert fold[ab] == cd and all(fold[z] == z for z in (bc, cd, da))
    print("PASS  Pair mirror fixes BC. Pair fold 7 -> 4, extended fold 12 -> 7.")
    return square


def square_symmetries(q):
    # Require source blocks and label classes to be carried to source blocks
    # and label classes. Do not require fixed coordinate names or placement.
    # In each seed the two nulls and the two occupied corners can independently
    # be exchanged. Row within a label distinguishes the two occurrences.
    lookup = {(s, label(s, x), x[0]): x for s in SEEDS for x in CORNERS}
    assert len(lookup) == 16
    counts = {}
    for perm in permutations(SEEDS):
        target = dict(zip(SEEDS, perm))
        count = 0
        for bits in product(range(2), repeat=8):
            reverse = dict(zip(product(SEEDS, "NE"), bits))

            def f(s, x):
                t, k = target[s], label(s, x)
                return t, lookup[t, k, x[0] ^ reverse[s, k]]

            count += bijective(descend(q, f))
        if count:
            counts["".join(perm)] = count
    assert len(counts) == 8 and set(counts.values()) == {16}
    assert [p for p in counts if p[1:3] == "CB"] == ["DCBA"]
    print("PASS  6144 source/label permutations. 128 descend over 8 seed symmetries.")
    print("PASS  Exchanging B,C forces A,D exchange at the seed level.")

    # Narrow comparison with local maps restricted to identity or column mirror.
    allowed = {"".join(p) for p in permutations(SEEDS)
               if bijective(induced(q, dict(zip(SEEDS, p))))}
    assert allowed == {"ABCD", "BADC", "CDAB", "DCBA"}
    exchange = induced(q, dict(zip(SEEDS, "DCBA")))
    assert all(exchange[exchange[x]] == x for x in exchange)
    assert exchange[q[port("B", 1)]] == q[port("B", 1)]
    # Independently test active changes to the hand labels, leaving edges fixed.
    # This checks the opposite-hand condition only, not placement or admission.
    patterns = []
    for flips in product(range(2), repeat=4):
        h = {s: (HAND[s] == "R") ^ bit for s, bit in zip(SEEDS, flips)}
        if all(h[a[0]] != h[b[0]] for a, b in SEAMS):
            patterns.append(flips)
    assert patterns == [(0,) * 4, (1,) * 4]
    print("PASS  4 identity/column-mirror symmetries. Only all/no flips preserve opposition.")


def tag_projections():
    # The same opaque value at all sources is a test of disjointness even
    # when underlying untagged data agree. No residue value is inferred.
    token = object()
    entries = {s: (s, token) for s in SEEDS}
    ledger = set(entries.values()) | {("Fusion", e) for e in SEAMS}
    bc_ledger = {entries["B"], entries["C"], ("Fusion", SEAMS[1])}
    assert len(ledger) == 8 and len(bc_ledger) == 3
    assert entries["A"] not in bc_ledger
    for s, x in entries.items():
        projection = {(tag, value): value for tag, value in ledger if tag == s}
        assert projection == {x: token}
        assert all((y in projection) == (t == s) for t, y in entries.items())
    # A separate host coordinate can change without changing the origin.
    # This is a type check, not a transport law.
    marks = [(host, entries["A"]) for host in SEEDS]
    assert len({mark for host, mark in marks}) == 1
    assert marks[2][1] != entries["C"]
    print("PASS  Equal untagged data stay distinct. BC alone lacks the A-origin tag.")


if __name__ == "__main__":
    square_symmetries(seam_and_square())
    tag_projections()
