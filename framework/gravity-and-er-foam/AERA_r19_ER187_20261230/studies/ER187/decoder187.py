"""ER187. Exact permission tests on the archived R63 graph.

Each mask deletes a subset of named edges. The observations used here are
diagnostic. This program does not assign them to a native tile or reader.
"""

from collections import Counter, defaultdict, deque
from itertools import product
import json
from pathlib import Path


def _partitions(size, labels=(0,)):
    """Restricted growth strings give each source partition exactly once."""
    if len(labels) == size:
        yield labels
        return
    for label in range(max(labels) + 2):
        yield from _partitions(size, labels + (label,))


def check():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the verification assertions.")
    path = Path(__file__).resolve().parent / "records" / "FINITE_RELATIONAL_QUOTIENT_MODEL.json"
    model = json.loads(path.read_text(encoding="utf-8"))
    coarse = model["resolution"]["coarse_example"]
    nodes = tuple(sorted(coarse))
    assert nodes == tuple(f"r{i}" for i in range(6))
    assert tuple(coarse[x] for x in nodes) == (0, 0, 1, 1, 2, 2)
    rows = model["bandwidth"]["bus_edges"]
    edges = {row["portal"]: (row["source"], row["target"]) for row in rows}
    assert len(rows) == len(edges) == 8
    assert edges == {f"p{i}{j}": (f"r{i}", f"r{j}") for i, j in
                     [(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2), (3, 4), (4, 5)]}
    names = tuple(sorted(edges))
    masks = [frozenset(p for p, keep in zip(names, bits) if keep)
             for bits in product((False, True), repeat=len(names))]

    def menu(x, mask):
        return tuple(p for p in names if p in mask and edges[p][0] == x)

    def targets(available):
        return tuple(sorted({coarse[edges[p][1]] for p in available}))

    # For each joint observation (Q, M), record all possible fine sources
    # and their actual menus. Count cases separately from distinct menus.
    observations = defaultdict(dict)
    counts = Counter()
    known = {}
    for x, mask in product(nodes, masks):
        actual = menu(x, mask)
        m = targets(actual)
        decoded = tuple(p for p in names
                        if edges[p][0] == x and coarse[edges[p][1]] in m)
        assert decoded == actual
        assert known.setdefault((x, m), actual) == actual
        reading = (coarse[x], m)
        assert observations[reading].setdefault(x, actual) == actual
        counts[reading] += 1
    assert len(masks) == 256 and sum(counts.values()) == 1536
    assert len(known) == 17
    # The same fine source with nothing else cannot decide whether its
    # outgoing portal is present. The empty and singleton masks suffice.
    for p, (x, _) in edges.items():
        assert menu(x, set()) == () and menu(x, {p}) == (p,)
    print("PASS R63. Six sources and 256 masks give 1,536 cases. All 17 fine-source and target-set readings recover their menus.")

    # Complete table. The key is (current coarse reading, set of coarse
    # targets). A menu is a sorted tuple of the exact available tokens.
    menus = {r: set(by_source.values()) for r, by_source in observations.items()}
    unique = {
        (0, ()): (), (0, (1,)): ("p12",), (0, (0, 1)): ("p10", "p12"),
        (1, ()): (), (1, (0,)): ("p21",), (1, (0, 1)): ("p21", "p23"),
        (1, (2,)): ("p34",), (1, (1, 2)): ("p32", "p34"),
        (2, ()): (), (2, (2,)): ("p45",),
    }
    ambiguous = {
        (0, (0,)): {("p01",), ("p10",)},
        (1, (1,)): {("p23",), ("p32",)},
    }
    assert menus == {r: {a} for r, a in unique.items()} | ambiguous
    assert len(menus) == 12 and len(unique) == 10 and len(ambiguous) == 2
    assert sum(counts[r] for r in unique) == 1216
    assert {r: counts[r] for r in ambiguous} == {(0, (0,)): 192, (1, (1,)): 128}
    always_decidable = {p for p in names
                        if all(len({p in a for a in options}) == 1 for options in menus.values())}
    assert always_decidable == {"p12", "p21", "p34", "p45"}
    print("PASS 12 coarse readings. Ten determine the menu in 1,216 cases. The other 320 split into p01 versus p10 (192) and p23 versus p32 (128).")

    # For arbitrary source labels sigma, the ordered edge labels
    # (sigma(source), Q(target)) must distinguish the tokens. A collision
    # has two singleton-mask witnesses. Compare this lemma to direct
    # observation fibers for each of the 203 partitions, then require
    # sigma to retain the original Q.
    patterns = set(_partitions(len(nodes)))
    assert len(patterns) == 203
    refinements = set()
    sufficient = set()
    for pattern in patterns:
        sigma = dict(zip(nodes, pattern))
        fibers = defaultdict(set)
        for (x, m), a in known.items():
            fibers[sigma[x], m].add(a)
        good = all(len(options) == 1 for options in fibers.values())
        labels = [(sigma[x], coarse[y]) for x, y in edges.values()]
        assert good == (len(set(labels)) == len(names))
        retains_q = all(sigma[x] != sigma[y] or coarse[x] == coarse[y]
                        for x, y in product(nodes, repeat=2))
        if retains_q:
            refinements.add(pattern)
            if good:
                sufficient.add(pattern)
    assert len(refinements) == 8
    assert sufficient == {(0, 1, 2, 3, 4, 4), (0, 1, 2, 3, 4, 5)}
    print("PASS 203 source partitions. Eight retain Q. Exactly two recover all menus, with five or six source classes.")

    # Exact reachable sets for arbitrary finite traces. A reading is taken
    # initially and after every portal. There are no idles or unobserved
    # steps. The next mask can be any subset, independently at each cut.
    # The flag is true iff the entire trace repeats one ambiguous reading.
    pending = deque((r, frozenset(by_source), r in ambiguous)
                    for r, by_source in observations.items())
    visited = set()
    exceptions = set()
    while pending:
        state = pending.popleft()
        if state in visited:
            continue
        visited.add(state)
        r, sources, constant = state
        assert sources and sources.issubset(observations[r])
        possible = {observations[r][x] for x in sources}
        assert (len(possible) > 1) == constant
        if constant:
            assert possible == ambiguous[r]
            exceptions.add(r)
        reached = {edges[p][1] for a in possible for p in a}
        for next_r, by_source in observations.items():
            candidates = frozenset(reached.intersection(by_source))
            if candidates:
                pending.append((next_r, candidates, constant and r == next_r))
    assert exceptions == set(ambiguous)
    # Even a single fixed filter per example supports both starts and
    # an indefinitely alternating trace at the exceptional reading.
    for r, options in ambiguous.items():
        pair = {a[0] for a in options}
        starts = set(observations[r])
        assert len(starts) == 2
        for x in starts:
            a = menu(x, pair)
            assert len(a) == 1 and (coarse[x], targets(a)) == r
            y = edges[a[0]][1]
            assert {x, y} == starts and edges[menu(y, pair)[0]][1] == x
    print(f"PASS Trace closure on {len(visited)} reachable records. Only constant (0, {{0}}) or (1, {{1}}) traces leave two menus. Both alternate under fixed filters.")


if __name__ == "__main__":
    check()
