"""Finite comparison of immediate and delayed A readings. Python 3.9+, standard library."""
from itertools import combinations, product
import json

if not __debug__:
    raise SystemExit('Run Python without -O.')

states = list(product(range(8), repeat=4))  # (s, t, b0, b1)


def moves(z):
    # Move positive units, allowing each edge in either direction.
    for i, j in ((0, 1), (3, 2), (0, 3), (1, 2)):
        for a, b in ((i, j), (j, i)):
            for n in range(1, 1 + min(z[a], 7 - z[b])):
                w = list(z)
                w[a] -= n
                w[b] += n
                yield tuple(w)


def closure(start, step):
    reached, todo = {start}, [start]
    while todo:
        for w in step[todo.pop()]:
            if w not in reached:
                reached.add(w)
                todo.append(w)
    return reached


def quotient(z):
    return z[:2] + (sum(z[2:]),)


def decode(A, immediate):
    chosen = []
    for k in (1, 0):   # t touches b0, s touches b1
        deltas = {v[k] - A[k] for v in immediate if v[1-k] == A[1-k]} | {0}
        chosen.append(A[k] + max(deltas) + min(deltas))
    return A + tuple(chosen)


def run():
    silent, visible = {}, {}
    for z in states:
        silent[z], visible[z] = set(), set()
        for w in moves(z):
            assert sum(w) == sum(z)
            (silent if w[:2] == z[:2] else visible)[z].add(w)

    direct, delayed, qgraph = {}, {}, {}
    marked = set()
    for z in states:
        s, t, H = quotient(z)
        same = closure(z, silent)
        assert same == {z} | silent[z]  # every split accessible within one hidden step
        assert same == {(s, t, b, H-b) for b in range(8) if 0 <= H-b <= 7}
        direct[z] = frozenset(w[:2] for w in visible[z])
        # A positive number of silent steps can end anywhere in a nonsingleton
        # split class, including at z by going out and back.
        some = same if silent[z] else set()
        tagged = frozenset((v, False) for v in direct[z]) | frozenset(
            (w[:2], True) for y in some for w in visible[y])
        delayed[z] = frozenset(v for v, _ in tagged)
        assert decode((s, t), [v for v, flag in tagged if not flag]) == z
        marked.add(((s, t), tagged))
        targets = {quotient(w) for y in same for w in visible[y]}
        assert qgraph.setdefault(quotient(z), targets) == targets
        assert delayed[z] == {w[:2] for w in targets}

    # Unrestricted finite trace distinctions via reachable visible extrema.
    signatures, rows, clips = set(), {}, {}
    for node in qgraph:
        s, t, H = node
        T = sum(node)
        row = frozenset(v[:2] for v in qgraph[node])
        clip = H
        if 7-min(s,t) <= H <= 14-max(s,t):
            clip = 7-min(s,t)
        assert rows.setdefault((s, t, row), clip) == clip
        assert clips.setdefault((s, t, clip), row) == row
        two = {node} | qgraph[node] | {u for v in qgraph[node] for u in qgraph[v]}
        totals = {v[0] + v[1] for v in closure(node, qgraph)}
        lo, hi = max(0, T-14), min(14, T)
        assert totals == set(range(lo, hi+1))
        assert {u[0]+u[1] for u in two} == totals
        assert min(totals) + max(totals) == T
        signatures.add((node[:2], min(totals), max(totals)))
    assert len(signatures) == len(qgraph) == 960
    assert len(rows) == len(clips) == sum(8+abs(s-t) for s,t in product(range(8),repeat=2)) == 680
    assert len(marked) == 4096

    forks = immediate_overlap = 0
    for z in states:
        for a, b in combinations(silent[z], 2):
            forks += 1
            immediate_overlap += bool(direct[a] & direct[b])
            assert direct[a] != direct[b]
            assert delayed[a] == delayed[b] and delayed[a]
            # Incomparable prefixes can reveal the same first visible symbol.
            assert (direct[a] | direct[b]) and b in silent[a] and a in silent[b]
    assert (forks, immediate_overlap) == (37632, 37590)
    z, a, b = (1,1,2,5), (1,1,3,4), (1,1,4,3)
    assert {a,b} <= silent[z]
    assert direct[a] - direct[b] == {(5,1)}
    assert direct[b] - direct[a] == {(1,5)}
    assert {(5,1),(1,5)} <= delayed[a] == delayed[b]
    assert (2,1) in direct[a] & direct[b]
    for y in (a,b):
        w = (0,2) + y[2:]
        assert w in visible[y] and y in visible[w]  # common clocked infinite A trace
    return {
        'states': len(states),
        'silent_B_proposal_pairs': forks,
        'pairs_sharing_an_immediate_visible_outcome': immediate_overlap,
        'pairs_sharing_some_first_visible_outcome_with_at_most_one_more_B': forks,
        'classes_by_A_and_next_visible_outcome_set_allowing_B': len(
            {(z[:2], delayed[z]) for z in states}),
        'classes_by_A_and_up_to_two_visible_steps': len(signatures),
        'classes_by_A_and_all_weak_finite_traces': len(signatures),
        'classes_by_A_and_complete_next_visible_row_with_intervention_flag': len(marked),
        'immediate_only_at_first_receiver': sorted(direct[a] - direct[b]),
        'immediate_only_at_second_receiver': sorted(direct[b] - direct[a]),
        'possible_first_visible_outcomes_at_either_receiver_allowing_B': sorted(delayed[a]),
    }


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
