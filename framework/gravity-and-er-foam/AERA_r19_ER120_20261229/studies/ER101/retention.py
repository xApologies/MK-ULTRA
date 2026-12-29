"""ER101. Information in the two-step History of one full-diagonal mote.

Hypotheses for this check only: every reversible cube walk is admitted and
can be concatenated, each occurrence retains its actual occupied/background
addresses, and the observer sees the ordered occupied endpoints only.
A zero return count is different from an absent walk. No physical rate or
admission rule is supplied here. Uses Python 3.10+ standard library only.
"""
from itertools import pairwise, product


def check(ok, msg):
    if not ok:
        raise AssertionError(msg)
    print("PASS", msg)


# Columns around the square, then z such that the occupied site has even parity.
COL = ((0, 0), (1, 0), (1, 1), (0, 1))
OCC = tuple(c + (sum(c) % 2,) for c in COL)
BG = tuple(c + (1 - sum(c) % 2,) for c in COL)
ZERO = (0, 0, 0, 0)


def adjacent(v, w):
    return sum(i != j for i, j in zip(v, w)) == 1


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def fine_inc(v, w):
    """Signed column traversal in cyclic order 00,10,11,01."""
    if not adjacent(v, w):
        raise ValueError("Not a cube edge")
    return tuple((w[2]-v[2])*int(c == v[:2]) for c in COL)


def alternatives(v, w):
    """Enumerate actual two-edge routes, retaining the distinct middle site."""
    return {b: add(fine_inc(v, b), fine_inc(b, w)) for b in BG
            if adjacent(v, b) and adjacent(b, w)}


BLOCKS = {(v, w): alternatives(v, w) for v in OCC for w in OCC}


def raw_counts(word):
    """Enumerate fine block extensions by adding multiplicities at equal sums."""
    counts = {ZERO: 1}
    for step in pairwise(word):
        nxt = {}
        for x, n in counts.items():
            for y in BLOCKS[step].values():
                rec = add(x, y)
                nxt[rec] = nxt.get(rec, 0) + n
        counts = nxt
    return counts


def square_form(word):
    """Coefficients in the integer box on the directed square.

    For an upward crossing take +tail as baseline. For a downward crossing
    take -head as baseline. The alternative always adds e_head - e_tail.
    """
    m = [0]*4
    base = [0]*4
    for v, w in pairwise(word):
        dz = w[2] - v[2]
        if not dz:
            continue
        i, j = OCC.index(v), OCC.index(w)
        tail = i if (i+1) % 4 == j else j
        head = (tail+1) % 4
        base[tail if dz > 0 else head] += dz
        m[tail] += 1
    return tuple(m), tuple(base)


def distinct_size(m):
    from math import prod
    return prod(i+1 for i in m) - prod(m)


def represented(m, base):
    """One representative per orbit of simultaneous integer translation."""
    return {tuple(base[i] + k[i-1]-k[i] for i in range(4))
            for k in product(*(range(n+1) for n in m)) if min(k) == 0}


def side_bits(n):
    if n < 1:
        raise ValueError("A nonempty family is required")
    return (n-1).bit_length()


def test():
    v, w = OCC[:2]
    check(BLOCKS[v, w] == {(1, 0, 0): (0, 1, 0, 0), (0, 0, 1): (1, 0, 0, 0)},
          "000 to 101 has two geometric routes, crossing up at 10 or 00")
    check(all(len(paths) == (3 if a == b else 2)
              for (a, b), paths in BLOCKS.items()),
          "all 16 ordered pairs enumerated, including immediate backtracks")
    check(all(BLOCKS[b, a][mid] == tuple(-x for x in rec)
              for (a, b), routes in BLOCKS.items() for mid, rec in routes.items()),
          "every reversal negates the crossing record")
    check(all(len({v for b, v in paths.items() if b[2] == z}) <= 1
              for paths in BLOCKS.values() for z in (0, 1)),
          "endpoints and intermediate layer determine the signed contribution")
    examined = 0
    for length in range(1, 7):  # one to six observed positions
        for word in product(OCC, repeat=length):
            m, base = square_form(word)
            direct = raw_counts(word)
            repeats = sum(v == w for v, w in pairwise(word))
            if sum(direct.values()) != 3**repeats * 2**(length-1-repeats):
                raise AssertionError(("raw words", word))
            if not all(sum(t) == word[-1][2]-word[0][2] for t in direct):
                raise AssertionError(("layer telescope", word))
            if set(direct) != represented(m, base) or len(direct) != distinct_size(m):
                raise AssertionError(("column image", word))
            examined += 1
    check(examined == 5460,
          "exact square image, route multiplicity and cardinality for all 5460 words of one to six positions")
    for n in range(1, 7):
        word = OCC*n + OCC[:1]
        counts = raw_counts(word)
        size = (n+1)**4 - n**4
        if len(counts) != size or sum(counts.values()) != 2**(4*n):
            raise AssertionError(("closed returns", n))
        bits = side_bits(size)
        if not (2**(bits-1) < size <= 2**bits and side_bits(sum(counts.values())) == 4*n):
            raise AssertionError(("minimal side bits", n))
    check(True, "closed square repetitions 1 through 6 verify the distinct count and exact fixed-length bit bounds")
    # Two distinct middle sequences can both give zero total:
    # choose the even column of every pair, or choose the odd column
    # of every pair. The two visits to each chosen column cancel.
    check(raw_counts(OCC + OCC[:1])[ZERO] == 2,
          "one circuit has 16 raw choices and 15 signed records, with two distinct zero returns")


if __name__ == "__main__":
    test()
