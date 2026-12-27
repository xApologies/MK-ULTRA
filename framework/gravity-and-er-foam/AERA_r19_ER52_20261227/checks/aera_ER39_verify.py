#!/usr/bin/env python3
"""Exact finite checks for aera ER39. Python 3.10+, standard library only.

Run with python aera_ER39_verify.py. No network or other files required.
Figure 6.1 in xApologies/MK-ULTRA, 6acaca5811352b8b0cde277e6c9e309421794ed2,
framework/aera/r19/edition/chapters/0006-Mass.md, lines 60-63, supplies
the cycle. Other cases are explicit tests of the logical implications.
They supply no physical source data. See the note for the general proofs.

ancestry() accepts a resolved, witnessed history. The caller must certify
admissibility, actual source contributions, compatible interfaces and any
reconciliation. Use separate event IDs for distinct histories, including
histories at the same site. Each parent edge must forward the contributions
relevant to this query. Split records by history before tracing if only
some sources pass a filter. Keep actual certificates and order separately.
"""
from dataclasses import dataclass
from itertools import product
from collections import defaultdict


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def inherit(state):
    phase, cls = state
    return ((phase + 1) % 6, cls)


def read(state):
    phase, _ = state
    return (phase % 3, (-1)**phase)


def transport(pair):
    time, sign = pair
    return ((time + 1) % 3, -sign)


def figure_6_1():
    views, traces = defaultdict(set), defaultdict(set)
    for x in product(range(6), "AB"):
        z, trace = x, []
        for _ in range(6):
            trace.append(read(z))
            require(read(inherit(z)) == transport(read(z)), "N.2")
            z = inherit(z)
        require(z == x, "exact return")
        views[read(x)].add(x)
        traces[tuple(trace)].add(x)
    require(len(views) == 6, "phase count")
    require(views[1, 1] == {(4, "A"), (4, "B")}, "example")
    require(all(len(g) == 2 and len({x[0] for x in g}) == 1 for g in views.values()), "classes")
    require({frozenset(g) for g in views.values()} ==
            {frozenset(g) for g in traces.values()}, "same partition for all cycles")
    for left, right in product(views.values(), repeat=2):
        joint = list(product(left, right))
        require(len(joint) == 4, "independent copies")
        require(sum(x[1] == y[1] for x,y in joint) == 2, "same-class restriction")
    print("Figure 6.1   12 states, 6 reading pairs, 2 classes per pair. All 36 ordered pairs of readings checked.")


def marked_repeat():
    tested = 0
    for n in range(1, 6):
        identity = tuple(range(n))
        for f in product(range(n), repeat=n):
            tested += 1
            injective = len(set(f)) == n
            idem = all(f[f[u]] == f[u] for u in range(n))
            require((injective and idem) == (f == identity), "marked repeat")
    require(tested == 3413, "map count")
    print(f"T4 repeat    {tested:,} self-maps of 1 through 5 marks checked.")


@dataclass(frozen=True)
class Record:
    event: str
    parents: tuple[str, ...] = ()
    complete: bool = True


@dataclass(frozen=True)
class Answer:
    sources: frozenset[str]
    complete: bool


def ancestry(events, tracked):
    """Compute source sets with flags for incomplete evidence.

    Supply one history in derivation order. Marked sources are roots at
    the chosen cut. Unmarked complete roots are certified unrelated.
    For an unresolved parent list set complete=False. Do not pool alternative
    histories or infer absence from an incomplete negative answer.
    """
    tracked = frozenset(tracked)
    out = {}
    for step in events:
        z = step.event
        if z in out or any(v not in out for v in step.parents):
            raise ValueError("Duplicate event or absent/late parent at " + z)
        if z in tracked:
            if step.parents or not step.complete:
                raise ValueError("A starting mark must be a known root of the selected history.")
            out[z] = Answer(frozenset([z]), True)
        else:
            parents = [out[v] for v in step.parents]
            out[z] = Answer(frozenset().union(*(p.sources for p in parents)),
                            step.complete and all(p.complete for p in parents))
    if tracked.difference(out):
        raise ValueError("Missing starting mark.")
    return out


def graph_checks():
    # Two independent roots and three later events allow nine forward edges.
    nodes = ("u", "v", "a", "b", "z")
    edges = [(x, y) for i, y in enumerate(nodes) if i >= 2 for x in nodes[:i]]
    total = 0
    for mask in product((False, True), repeat=len(edges)):
        chosen = {e for e,b in zip(edges, mask) if b}
        events = [Record(y, tuple(x for x in nodes if (x,y) in chosen)) for y in nodes]
        ans = ancestry(events, nodes[:2])
        # Independent forward search from each marked root.
        reached = defaultdict(set)
        for source in nodes[:2]:
            stack = [source]
            while stack:
                x = stack.pop()
                if source in reached[x]:
                    continue
                reached[x].add(source)
                stack.extend(y for v,y in chosen if v == x)
        for z in nodes:
            require(ans[z] == Answer(frozenset(reached[z]), True), "path mismatch")
        total += 1
    require(total == 512, "graph count")
    print(f"Ancestry     {total} ordered graphs checked against independent reachability.")


def two_beads():
    # Both beads have two local, separately tagged source occurrences.
    # The index chooses a test case, not a physical correspondence law.
    def one(bead, swap):
        u, v, core_u, core_v, left, right = [
            bead+"."+s for s in ("u","v","T4u","T4v","T5left","T5right")]
        a,b = (core_v, core_u) if swap else (core_u, core_v)
        seq = [Record(u),Record(v),Record(core_u,(u,)),Record(core_v,(v,)),
               Record(left,(a,)),Record(right,(b,))]
        answer = ancestry(seq, [u,v])
        return frozenset(z for z in (left,right) if u in answer[z].sources)
    pairs = {(one("i",a),one("j",b)) for a,b in product((False, True),repeat=2)}
    require(len(pairs)==4, "unlinked assignments")
    known_left = [p for p in pairs if "i.T5left" in p[0]]
    require(len(known_left)==2, "one bead does not settle the other")
    require(sum("j.T5right" in p[1] for p in known_left)==1, "both links")
    history = [Record("u"), Record("v"), Record("other"),
               Record("merge",("u","v")), Record("unknown",("u",),False),
               Record("shell",("unknown",)), Record("empty",("other",))]
    ans = ancestry(history, ["u","v"])
    require(ans["merge"] == Answer(frozenset(["u","v"]),True), "merge")
    require(ans["shell"] == Answer(frozenset(["u"]),False), "incomplete history")
    require(ans["empty"] == Answer(frozenset(),True), "known unrelated")
    try:
        ancestry([Record("x",("ghost",))],[])
    except ValueError:
        pass
    else:
        raise AssertionError("phantom parent accepted")
    print("Two beads    4 assignments, then 2 and 1 with the stipulated links. Missing evidence remains unknown.")


if __name__ == "__main__":
    figure_6_1()
    marked_repeat()
    graph_checks()
    two_beads()
    print("Finite checks passed. No physical bead history has been inferred.")
