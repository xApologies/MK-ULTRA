"""Finite conditional controls for the P1 proof. Standard library. No external data."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json

START = (1, 1, 2, 5)
P, Q = (1, 1, 3, 4), (1, 1, 4, 3)
EDGES = {"A": (0, 1), "B": (3, 2), "X": (0, 3), "Y": (1, 2)}


def moves(z, lo, hi, names="ABXY"):
    # Try signed amounts, then test both endpoints directly.
    for name in names:
        i, j = EDGES[name]
        for amount in range(lo - hi, hi - lo + 1):
            dest = list(z)
            dest[i] -= amount
            dest[j] += amount
            if amount and lo <= dest[i] <= hi and lo <= dest[j] <= hi:
                yield name, tuple(dest)


def bucket(z):
    return (z[0] + z[1]) // 2


def fingerprint(z, transitions):
    singles, doubles = set(), set()
    for e, u in transitions[z]:
        if e != "X":
            continue
        r = bucket(u)
        singles.add(r)
        if any(f == "X" and bucket(v) == r for f, v in transitions[u]):
            doubles.add(r)
    result = Counter({bucket(z): 1})
    result.update(singles)
    result.update(doubles - {bucket(z)})
    return singles, doubles, result


def verify_grid(lo, hi):
    states = list(product(range(lo, hi + 1), repeat=4))
    transitions = {z: list(moves(z, lo, hi)) for z in states}
    decoders = defaultdict(dict)
    for z in states:
        s, t, b0, j = z
        _, _, seen = fingerprint(z, transitions)
        expected = Counter((v + t) // 2 for v in range(lo, hi + 1)
                           if lo <= s + j - v <= hi)
        assert seen == expected
        key = tuple(sorted(seen.items()))
        assert decoders[s, t].setdefault(key, j) == j
    assert (P in dict_by_name(START, transitions)["B"]
            and Q in dict_by_name(START, transitions)["B"])
    ordered = [{z[:2] for _, z in transitions[a]} for a in (P, Q)]
    diff = [sorted(ordered[i] - ordered[1-i]) for i in (0, 1)]
    assert diff == [[(5-lo, 1)], [(1, 5-lo)]]
    # Keep all edge names except X merged. No directions or amounts.
    classes = {a: bucket(a) for a in states}
    stats = []
    for depth in range(3):
        comparisons = ties = 0
        for z in states:
            for a, b in combinations([w for e, w in transitions[z] if e == "B"], 2):
                comparisons += 1
                ties += classes[a] == classes[b]
        stats.append([len(set(classes.values())), ties, classes[P] == classes[Q]])
        if depth < 2:
            index = {}
            new = {}
            for z in states:
                key = classes[z], frozenset((e == "X", classes[w]) for e, w in transitions[z])
                new[z] = index.setdefault(key, len(index))
            classes = new
    assert [s[1] for s in stats] == ([37632, 2378, 0] if lo == 0 else [5400, 406, 0])
    assert [s[2] for s in stats] == ([True, False, False] if lo == 0 else [True, True, False])
    if lo == 1:
        assert all((a[0]+a[1])//2 == 1 and (a[0]+a[3])//2 == (a[2]+a[1])//2 == 2
                   for a in (P, Q))
        assert {(e, bucket(y)) for e, y in transitions[P]} == {
            (e, bucket(y)) for e, y in transitions[Q]}
        assert 2 in fingerprint(P, transitions)[1] and 2 not in fingerprint(Q, transitions)[1]
    else:
        assert 3 in fingerprint(P, transitions)[0] and 3 not in fingerprint(Q, transitions)[0]
    return {"states": len(states), "directed_moves": sum(map(len, transitions.values())),
            "B_pairs": comparisons, "exclusive_ordered_A": diff,
            "depth_0_1_2__classes_tied_pairs_challenge_tied": stats,
            "X_histogram_P_Q": [dict(sorted(fingerprint(a, transitions)[2].items()))
                                for a in (P, Q)]}


def dict_by_name(z, transitions):
    rows = defaultdict(list)
    for tag, target in transitions[z]:
        rows[tag].append(target)
    return rows


# The following are logical transport controls. No native map is presumed.
STAGES = ("tile", "refresh", "re_resolution", "closure")
ORIGINALS = ("original_0", "original_1")
# Independent receipt at each role, held fixed in the comparison.
GUARD = ("A[01,1]", "q=N", "A[01,0]", "B[00,0]", "mirror", "residue", "h", "controls")


def trace(example, receiver):
    # A separate full realization for each example and receiver.
    key = (START, receiver, "candidate_B", example)
    tokens = ORIGINALS
    defects = []
    missing = []
    for stage in STAGES:
        step = {v: v for v in ORIGINALS + ("substitute",)}
        if example == "replace_then_restore":
            if stage == "re_resolution":
                step["original_1"] = "substitute"
            if stage == "closure":
                step["substitute"] = "original_1"
        if example == "swap_then_restore" and stage in {"tile", "refresh"}:
            step["original_0"], step["original_1"] = "original_1", "original_0"
        if example == "closure_replacement" and stage == "closure":
            step["original_0"] = "substitute"
        if example == "missing_map" and stage == "re_resolution":
            step.pop("original_1")
        tokens = tuple(step.get(v) for v in tokens)
        # One B receipt for each role, compared with the matching Y and X occurrence.
        B = [(key, stage, GUARD, i, v) for i, v in enumerate(tokens)]
        mixed = [B[0], B[1]]
        if example == "stale_X" and stage == "closure":
            mixed[1] = (key, "refresh", GUARD, 1, tokens[1])
        if example == "other_realization_Y" and stage == "closure":
            mixed[0] = ("other", stage, GUARD, 0, tokens[0])
        for i in (0, 1):
            receipt = (key, stage, GUARD, i, ORIGINALS[i])
            if tokens[i] is None:
                missing.append((stage, i))
            elif B[i] != receipt or mixed[i] != receipt:
                defects.append((stage, i))
    verdict = "failed" if defects else ("unknown" if missing else "preserved")
    endpoint = None if None in tokens else tokens == ORIGINALS
    return {"endpoint_B_matches": endpoint, "prefix_test": verdict, "defects": defects,
            "missing": missing}


def verify_controls():
    cases = {"identity": ("preserved", True), "replace_then_restore": ("failed", True),
             "swap_then_restore": ("failed", True), "closure_replacement": ("failed", False),
             "stale_X": ("failed", True), "other_realization_Y": ("failed", True),
             "missing_map": ("unknown", None)}
    out = {}
    for case, expected in cases.items():
        a, b = (trace(case, receiver) for receiver in (P, Q))
        assert a == b and (a["prefix_test"], a["endpoint_B_matches"]) == expected
        out[case] = a
    return out


if __name__ == "__main__":
    print(json.dumps({"0…7": verify_grid(0, 7), "1…6": verify_grid(1, 6),
                      "witness_controls_each_receiver": verify_controls()},
                     indent=2, ensure_ascii=False))
