"""ER100. Finite Resolution controls for ER99 pp. 1-3. Python 3.10+, offline.

r19, section 17.22 and sections 33.168-175: compare all executable futures
of deterministic partial operations with the chosen observations.
r19 (10.12-14): the quotient must respect the domains of composition.
ER87 p. 2 supplies the finite graph. ER99 p. 3 supplies path conventions.
The initial observation is the labeled site. Each request names the desired
next site. A letter is enabled precisely on an available edge in the current
slot, with no waiting. The word repeats and the slot advances after each
success. These are conditional support tests. No weights, histories or ER
graphs are claimed to be selected by r19. No amplitude quotient is assumed.
"""
from collections import deque
from itertools import combinations, pairwise


def check(condition, label):
    if not condition:
        raise AssertionError(label)
    print("PASS |", label)


BEAD = ([(j, (j + 1) % 9) for j in range(9)]
        + [(0, 9), (2, 10), (4, 11), (9, 10), (10, 11), (11, 9)])
PERMANENT = [(12, 0), (14, 2), (16, 4)]
PARTNER = [(15, 1), (13, 1)]
CLOSED = BEAD + [(i+12, j+12) for i, j in BEAD] + PERMANENT
SUPPORT = {"O": CLOSED, "X": CLOSED + PARTNER[:1], "Y": CLOSED + PARTNER[1:]}
STATES = tuple((i, t) for i in range(24) for t in range(4))


def graph(word):
    """A move requests the next site, conditional on the current slot."""
    out = {state: {} for state in STATES}
    for i, t in STATES:
        for u, v in SUPPORT[word[t]]:
            if i == u or i == v:
                j = u + v - i
                out[i, t][j] = (j, (t + 1) % 4)
    return out


def refinement(out, observe):
    """Keep the old block and all labeled enabled successor blocks."""
    parts = [{v: observe(v) for v in STATES}]
    while True:
        old = parts[-1]
        labels = {}
        new = {}
        for v in STATES:
            signature = old[v], tuple(sorted((j, old[z]) for j, z in out[v].items()))
            new[v] = labels.setdefault(signature, len(labels))
        parts.append(new)
        if len(labels) == len(set(old.values())):
            return parts


def witness(out, u, v):
    """Shortest different availability, from two states of the same site.

    All common successful moves request the same next site, so both current
    sites necessarily agree at every explored pair. Only availability can
    distinguish them. Return None exactly when the search is exhausted.
    """
    if u[0] != v[0]:
        raise ValueError("Use two copies of the same site")
    todo = deque([(u, v, ())])
    seen = set()
    while todo:
        x, y, seq = todo.popleft()
        if (x, y) in seen:
            continue
        seen.add((x, y))
        for k in sorted(out[x].keys() | out[y].keys()):
            if (k in out[x]) != (k in out[y]):
                return seq + (k,)
            todo.append((out[x][k], out[y][k], seq + (k,)))
    return None


def block_sizes(parts):
    return tuple(len(set(p.values())) for p in parts)


def all_futures():
    for word, period, sizes, depth in [
        ("OOOO", 1, (24, 24), 0),
        ("XOXO", 2, (24, 26, 30, 40, 46, 48, 48), 5),
        ("XOYO", 4, (24, 28, 36, 58, 82, 93, 96, 96), 6),
    ]:
        out = graph(word)
        parts = refinement(out, lambda v: v[0])
        check(block_sizes(parts) == sizes, f"{word} site block counts {sizes}")
        last = parts[-1]
        check(all((last[x] == last[y]) ==
                  (x[0] == y[0] and x[1] % period == y[1] % period)
                  for x in STATES for y in STATES),
              f"{word} limiting partition equals site and slot modulo {period}")
        # Test the refinement independently against shortest distinguishing words.
        answers = {}
        for i in range(24):
            for t, s in combinations(range(4), 2):
                u, v = (i, t), (i, s)
                w = witness(out, u, v)
                answers[i, t, s] = w
                split = next((k for k, p in enumerate(parts) if p[u] != p[v]), None)
                if split != (None if w is None else len(w)):
                    raise AssertionError((word, i, t, s, split, w))
        longest = max((len(w) for w in answers.values() if w), default=0)
        check(len(answers) == 144 and longest == depth,
              f"{word} pair search agrees on all 144 same-site pairs, maximum distinguishing length {depth}")
        if word == "XOYO":
            current = refinement(out, lambda v: (v[0], word[v[1]]))
            check(block_sizes(current) == (72, 96, 96),
                  "XOYO site plus current graph splits 72 to 96 to 96")
            check(answers[12, 1, 3] == (13, 1),
                  "XOYO site 12, closed slots 1 and 3, shortest site-only witness 13 1")
            check(answers[17, 1, 3] == (16, 4, 3, 2, 1, 13),
                  "XOYO site 17, closed slots 1 and 3, shortest site-only witness 16 4 3 2 1 13")


def signed(edge, move):
    return int(edge == move) - int(edge[::-1] == move)


def read_path(out, path):
    """Return both the four-count record and the ordered merged increments."""
    state = (path[0], 0)
    labels = []
    for step in pairwise(path):
        state = out[state][step[1]]  # A forbidden move raises KeyError.
        labels.append(tuple(signed(c, step) for c in PERMANENT[1:] + PARTNER))
    total = tuple(map(sum, zip(*labels)))
    series = tuple((t[0], t[1], t[2] + t[3]) for t in labels)
    return state, total, series


def ordered_information():
    out = graph("XOYO")
    # Known initial slot, one merged token for every step, including zero.
    # Exhausting all arcs proves the decoding identity for every finite walk.
    for (i, t), neighbors in out.items():
        for j in neighbors:
            x, y = (signed(c, (i, j)) for c in PARTNER)
            if (x, y) != ((x+y)*int(t == 0), (x+y)*int(t == 2)):
                raise AssertionError((i, t, j))
    check(sum(map(len, out.values())) == 268,
          "all 268 XOYO arcs decode the partner from the slot and merged increment")
    # ER99 p. 3 two positive optional returns, from the same initial state.
    px = (12, 21, 22, 14, 15, 1, 0, 1, 2, 10, 9, 0, 12)
    py = (12, 13, 12, 21, 22, 14, 13, 1, 2, 10, 9, 0, 12)
    ux, x, sx = read_path(out, px)
    uy, y, sy = read_path(out, py)
    check(ux == uy == (12, 0) and x == (0, 0, 1, 0) and y == (0, 0, 0, 1)
          and tuple(map(sum, zip(*sx))) == tuple(map(sum, zip(*sy))) == (0, 0, 1),
          "two equal-length routes have one merged endpoint and different partner counts")
    check(sx != sy and tuple(t for t in sx if any(t)) ==
          tuple(t for t in sy if any(t)) == ((0, 0, 1),),
          "ordered tokens distinguish the partners, deleting zeros can erase the distinction")


if __name__ == "__main__":
    all_futures()
    ordered_information()
