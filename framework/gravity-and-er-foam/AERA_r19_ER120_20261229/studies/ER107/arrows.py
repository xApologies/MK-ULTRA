"""ER107. Source-relative orientation, candidate turns and a conditional planar chart.

Only exact finite comparisons. The monitor does not assume an enabled edge,
a dynamical orientation rule, or physical distances. Run with assertions on.
"""
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("Please run with assertions enabled.")

TL, TR, BR, BL = perimeter = ((0, 0), (0, 1), (1, 1), (1, 0))
nulls = {"L": (TR, BL), "R": (TL, BR)}
# Drawing convention of C65696...PNG. Positive perimeter order here is clockwise.
senses = {"L": -1, "R": 1}


def rotate(p, n):
    return perimeter[(perimeter.index(p) + n) % 4]


def reflect(p):
    r, c = p
    return r, 1 - c


def step(h, p, sign):
    """sign=1 follows the displayed arrow and sign=-1 opposes it."""
    return rotate(p, sign * senses[h])


def chart_test():
    for h, points in nulls.items():
        for i, p in enumerate(points):
            r, c = p
            assert step(h, p, 1) == (r, 1 - c)
            assert step(h, p, -1) == (1 - r, c)
            for sign in (-1, 1):
                a = step(h, p, sign)
                assert a not in points
                assert step(h, a, sign) == points[1 - i]
    assert step("R", TL, 1) == TR and step("R", TL, -1) == BL
    print("PASS  B0: clockwise via TR, opposite via BL. The arrow first flips the inner address.")


def selectors():
    # For this comparison retain the entrance, opposite exit and occupancy.
    # Do not fix a global frame. With arrows, retain the indicated cyclic sense.
    flags = [(h, p) for h in nulls for p in nulls[h]]
    all_maps = []
    oriented = []
    for parity, k in product((1, -1), range(4)):
        g = {p: rotate(p if parity == 1 else reflect(p), k) for p in perimeter}
        target = {}
        for h in nulls:
            (target[h],) = (j for j in nulls
                            if set(nulls[j]) == {g[p] for p in nulls[h]})
        all_maps.append((g, target))
        if all(senses[target[h]] == parity * senses[h] for h in nulls):
            oriented.append((g, target))
    assert (len(all_maps), len(oriented)) == (8, 4)
    for h, p in flags:
        assert {(target[h], g[p]) for g, target in oriented} == set(flags)

    def equivariant(family):
        for choices in product((-1, 1), repeat=4):
            pick = {(h, p): step(h, p, sign) for (h, p), sign in zip(flags, choices)}
            if all(pick[target[h], g[p]] == g[pick[h, p]]
                   for h, p in flags for g, target in family):
                yield choices
    assert list(equivariant(all_maps)) == []
    assert list(equivariant(oriented)) == [(-1,) * 4, (1,) * 4]
    print("PASS  Among 16 branch policies: 0 equivariant without orientation, 2 with arrows.")


# The following order specifies a proposed lap, not a Fusion execution schedule.
seeds = "ABCD"
hands = dict(zip(seeds, "LRLR"))
incoming = dict(zip(seeds, (1, 0, 1, 0)))
pairs = tuple(zip(seeds, "BCDA"))


def turns(signs):
    return {s: (nulls[h][incoming[s]], step(h, nulls[h][incoming[s]], z),
                nulls[h][1 - incoming[s]])
            for (s, h), z in zip(hands.items(), signs)}


def seam_test():
    choices = []
    for signs in product((-1, 1), repeat=4):
        path = turns(signs)
        stays = []
        for s, t in pairs:
            _, anchor, exit_port = path[s]
            enter_port, next_anchor, _ = path[t]
            assert reflect(exit_port) == enter_port
            stays.append(reflect(anchor) == next_anchor)
        assert stays == [x != y for x, y in zip(signs, signs[1:] + signs[:1])]
        if all(stays):
            choices.append(signs)
    assert choices == [(-1, 1, -1, 1), (1, -1, 1, -1)]
    print("PASS  If a single occupied corner is carried through each seed,")
    print("      column-mirror matching at every seam requires alternating local senses.")


def planar_test():
    # Additional comparison only. Four disjoint 2 x 2 integer charts in a 4 x 4
    # square, independently rotated. A contact means neighboring cells before
    # gluing. The abstract Fusion quotient never requires a common planar chart.
    offsets = dict(zip(seeds, ((0, 0), (0, 2), (2, 2), (2, 0))))
    def place(s, x, angle):
        r, c = rotate(x, angle)
        a, b = offsets[s]
        return r + a, c + b
    def distance(x, y):
        return sum(abs(a - b) for a, b in zip(x, y))
    def plan(path, angles):
        return {s: tuple(place(s, p, n) for p in path[s]) for s, n in zip(seeds, angles)}
    valid = []
    for angles in product(range(4), repeat=4):
        points = plan(turns((1,)*4), angles)
        if all(distance(points[s][-1], points[t][0]) == 1 for s, t in pairs):
            valid.append(angles)
    assert valid == [(0, 0, 2, 2)]
    angles = valid[0]
    print("PASS  Exactly 1 of 256 rigid tilings meets all four contacts: turns", angles)
    outer_corner = dict(zip(seeds, ((0, 0), (0, 3), (3, 3), (3, 0))))
    areas = Counter()
    for signs in product((-1, 1), repeat=4):
        points = plan(turns(signs), angles)
        exterior = [s for s in seeds if points[s][1] == outer_corner[s]]
        if signs == (1,)*4:
            assert exterior == ["B", "D"]
        seq = sum((points[s] for s in seeds), ())
        assert len(set(seq)) == 12
        assert all(distance(u, v) == 1 for u, v in zip(seq, seq[1:] + seq[:1]))
        # Every exterior branch continues straight across both incident seams.
        for s, t in pairs:
            assert (distance(points[s][1], points[t][0]) == 2)
            prev, last = points[s][1:]
            first, after = points[t][:2]
            assert (tuple(2*x-y for x,y in zip(last,prev)) == first) == (s in exterior)
            assert (tuple(2*x-y for x,y in zip(first,last)) == after) == (t in exterior)
        # Dimensionless grid area serves only as a check of the planar drawing.
        twice_area = sum(c*u - r*v for (r,c), (u,v) in zip(seq,seq[1:] + seq[:1]))
        assert twice_area == 2 * (5 + len(exterior))
        areas[twice_area // 2] += 1
    assert areas == {5:1, 6:4, 7:6, 8:4, 9:1}
    print("PASS  All arrow-following turns are exterior on B,D and interior on A,C.")
    print("      All 16 planar 12-edge laps checked. No area is a physical valuation.")


if __name__ == "__main__":
    chart_test()
    selectors()
    seam_test()
    planar_test()
