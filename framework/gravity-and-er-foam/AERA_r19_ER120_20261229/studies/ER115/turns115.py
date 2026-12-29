"""ER115. Exact local support tests with no assigned transition weights.

Only graph comparisons are made. The eight same-side pairs are kept
in the 256-mask test to isolate what the projection changed. This does
not assert that any graph walk is a physical continuation.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json


def partitions(n):
    """Canonical codes for set partitions of n labeled inputs."""
    if n == 0:
        yield ()
    else:
        for tail in partitions(n - 1):
            for k in range(max(tail, default=-1) + 2):
                yield tail + (k,)


def verify():
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled.')
    r = json.loads(Path(__file__).with_name('contact.json').read_text())
    assert r['construction']['identifications'] == ['l_12 ~ r_11']
    assert r['construction']['shared_state_label'] == 'N'
    corners = []
    for host, q in [('A', (0, 1)), ('B', (0, 0))]:
        square = r['input_' + host]['matrix']
        assert square[q[0]][q[1]] == 'N'
        neighbors = [(host, x, y) for x, y in product((0, 1), repeat=2)
                     if (x != q[0]) + (y != q[1]) == 1 and square[x][y] == 'E']
        assert len(neighbors) == 2
        corners.extend(neighbors)
    assert len(set(corners)) == 4
    H = tuple(v[0] for v in corners)
    I = range(4)
    Isq = list(product(I, repeat=2))
    same = {(i, j) for i, j in Isq if H[i] == H[j]}
    cross = sorted(set(Isq) - same)
    assert len(same) == len(cross) == 8

    # Boolean descent to a single common middle for unaltered supports.
    def supported(s):
        return [frozenset(i for i, present in zip(s, mask) if present)
                for mask in product((0, 1), repeat=2)]
    pairs = list(product(supported((0, 1)), supported((2, 3))))
    assert [(a, b) for a, b in pairs if a == b] == [(frozenset(), frozenset())]
    assert all(a.isdisjoint(b) for a, b in pairs)
    assert sum(bool(a and b) for a, b in pairs) == 9
    print('PASS disjoint corner supports. Only two empty supports agree. No pair of nonempty host-only rows descends.')

    # Number of deterministic retained labels needed to recover next-corner
    # permissions, or those permissions together with the incoming host.
    codes = list(partitions(4))
    assert len(codes) == 15
    count = Counter()
    tagged = Counter()
    fullblocks = []
    single = 0
    for mask in product((0, 1), repeat=8):
        active = {p for p, present in zip(cross, mask) if present}
        R = same | active
        row = [frozenset(j for j in I if (i, j) in R) for i in I]
        def decodes(code, outputs):
            return all(code[i] != code[j] or outputs[i] == outputs[j] for i, j in Isq)
        def minimum(outputs):
            return min(len(set(code)) for code in codes if decodes(code, outputs))
        d = minimum(row)
        h = minimum(list(zip(H, row)))
        assert d == len(set(row))
        assert h == len(set(zip(H, row)))
        assert (d == 1) == (len(active) == 8)
        assert (h == 2) == (row[0] == row[1] and row[2] == row[3])
        # All diagonal entries are true. Hence the only relation of the form
        # incoming(i) AND outgoing(j) has every entry true.
        assert (R == set(product({i for i, j in R}, {j for i, j in R}))) == (d == 1)
        if len(active) == 1:
            single += 1
            assert d == h == 3
        if all(((i, j) in R) == ((i ^ 1, j) in R) == ((i, j ^ 1) in R)
               for i, j in Isq):
            fullblocks.append((sum(i < 2 for i, j in active), sum(i >= 2 for i, j in active)))
        count[d] += 1
        tagged[h] += 1
    assert count == {1: 1, 2: 27, 3: 120, 4: 108}
    assert tagged == {2: 16, 3: 96, 4: 144}
    assert single == 8
    assert sorted(fullblocks) == [(0, 0), (0, 4), (4, 0), (4, 4)]
    print('PASS 256 turn masks and 15 partitions each. Minimum permission-label counts:', sorted(count.items()))
    print('PASS with incoming host retained:', sorted(tagged.items()))
    print('PASS all 8 one-crossing masks require 3 labels. Exactly 4 masks ignore corner choices within both hosts.')


if __name__ == '__main__':
    verify()
