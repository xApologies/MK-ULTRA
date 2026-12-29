"""ER106. Exact checks on hand readings along the registered square.

The two itineraries assume traversal in the chosen sense. Counting an
internal leg once, or marking an occupied corner separately, gives two
sampling conventions. Neither assigns physical time or selects a path.
"""
from itertools import product
from math import gcd, lcm

# (seed, marker). 0 and 1 are source port labels, * is an internal visit
# that can hide either occupied anchor. Both walks start at A0.
PORTS = ('A0', 'B0', 'B1', 'C1', 'C0', 'D0', 'D1', 'A1')
EXPANDED = ('A0', 'B0', 'B*', 'B1', 'C1', 'C*',
            'C0', 'D0', 'D*', 'D1', 'A1', 'A*')


def hand(site):
    return int(site[0] in 'BD')  # L=0, R=1


def walk(sites, sense):
    assert sense in (1, -1)
    return tuple(sites[sense*j] for j in range(len(sites)))


def period(word):
    """Least positive shift preserving every entry of a repeated word."""
    n = len(word)
    return next(p for p in range(1, n+1)
                if all(word[j] == word[(j+p) % n] for j in range(n)))


def next_table(word, width):
    """Cyclic hand windows ending just before a prediction, oldest first."""
    table = {}
    for j, h in enumerate(word):
        window = tuple(word[(j-k) % len(word)] for k in range(width, 0, -1))
        table.setdefault(window, set()).add(h)
    return table


def advance(h, k, sense):
    """Read the fixed itinerary on hand and port. This does not select a lift."""
    return (1-k, h) if sense == 1 else (k, 1-h)


def check_itinerary():
    assert tuple(x for x in EXPANDED if x[1] != '*') == PORTS
    for sites, size, depth in ((PORTS, 4, 2), (EXPANDED, 6, 3)):
        by_sense = {}
        for sense in (1, -1):
            path = walk(sites, sense)
            word = tuple(map(hand, path))
            assert period(word) == size
            assert period(path) == 2*size
            # Distinct right-infinite hand futures need distinct states in
            # any autonomous deterministic realization. One period suffices
            # to distinguish futures of these periodic sequences.
            futures = {word[j:]+word[:j] for j in range(len(word))}
            assert len(futures) == size
            pairs = tuple((hand(x), x[1]) for x in path)
            assert len(set(pairs)) == size
            transitions = {}
            for old, new in zip(pairs, pairs[1:]+pairs[:1]):
                assert transitions.setdefault(old, new) == new
                if sites == PORTS:
                    h, k = old[0], int(old[1])
                    nh, nk = advance(h, k, sense)
                    assert (nh, str(nk)) == new
                    assert advance(nh, nk, -sense) == (h, k)
                    assert (nh != h) == ((h == k) == (sense == 1))
                    assert (nh != h) != (nk != k)
            assert set(transitions) == set(transitions.values())
            # All shorter windows fail on this same itinerary. At the
            # sharp depth the oldest hand in the window changes sign.
            for width in range(depth):
                assert any(len(t) > 1 for t in next_table(word, width).values())
            best = next_table(word, depth)
            assert len(best) == size
            assert all(t == {1-w[0]} for w, t in best.items())
            by_sense[sense] = transitions, best
            label = 'clockwise' if sense == 1 else 'counterclockwise'
            print('PASS', label, ''.join('LR'[h] for h in word),
                  'minimum deterministic hand states', size,
                  'minimum hand window', depth)
        plus, minus = by_sense[1][0], by_sense[-1][0]
        assert all(minus[plus[u]] == u and plus[u] != minus[u] for u in plus)
        # Right/left hand sequences differ only by cyclic shift; absent a
        # known starting phase they do not determine the direction.
        assert by_sense[1][1] == by_sense[-1][1]
        assert all(any(hand(x) == hand(y) and x != y for y in sites) for x in sites)
    print('PASS opposite directions invert the marked action and share the same hand predictor')


def iterate(tau, h, n):
    for _ in range(n):
        h = tau[h]
    return h


def check_binary():
    maps = tuple(product((0, 1), repeat=2))
    for readings in ((0,1,1,0), (0,1,1,1,0)):
        assert not any(all(tau[a] == b for a,b in zip(readings, readings[1:]))
                       for tau in maps)
    count = 0
    # Positive and zero step counts between the four prescribed readings.
    # The math also holds beyond the finite controls: a two-state map with
    # both crossings is the exchange. Its even powers fix both labels.
    for left, middle, right in product(range(10), repeat=3):
        options = [tau for tau in maps if iterate(tau, 0, left) == 1
                   and iterate(tau, 1, middle) == 1
                   and iterate(tau, 1, right) == 0]
        expected = [(1,0)] if left % 2 and middle % 2 == 0 and right % 2 else []
        assert options == expected
        count += 1
    print('PASS all four binary maps, two unit-step obstructions and', count,
          'endpoint-length parity controls')


def common_orbit(a, d, b, e):
    """Common integer exponent on two admitted periodic reversible orbits."""
    if d <= 0 or e <= 0:
        raise ValueError('periods must be positive')
    return (a-b) % gcd(d,e) == 0


def check_orbits():
    count = 0
    for d, e in product(range(1,17), repeat=2):
        reached = {(n % d, n % e) for n in range(lcm(d,e))}
        for a, b in product(range(d), range(e)):
            assert common_orbit(a,d,b,e) == ((a,b) in reached)
            if e == 2:
                assert common_orbit(a,d,b,e) == (d % 2 == 1 or a % 2 == b)
            count += 1
    # Existence of some common exponent is weaker than agreement at an
    # already specified actual step count. Residue must be checked separately.
    assert common_orbit(0,3,1,2)
    assert (3 % 3, 3 % 2) == (0,1) and (0 % 3, 0 % 2) != (0,1)
    assert not common_orbit(0,2,1,2)
    print('PASS', count, 'paired periodic orbit tests against direct enumeration')


if __name__ == '__main__':
    check_itinerary()
    check_binary()
    check_orbits()
