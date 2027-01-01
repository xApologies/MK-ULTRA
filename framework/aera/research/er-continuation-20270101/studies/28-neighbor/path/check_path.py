"""Exact dependency support tests. No measured propensity or assigned probability."""
from collections import Counter
from pathlib import Path
from itertools import combinations, permutations, product
import csv
import hashlib


def incident(e, f):
    return bool(set(e) & set(f))


def forward(e, f):
    return e[1] == f[0]


def reconnect(e, f):
    return e[0] == f[0] and e[1] != f[1]


def advance(reached, writable, relation):
    # All permitted writes in one layer read the old set, including on a cycle.
    return reached | {f for f in writable if any(relation(e, f) for e in reached)}


V = range(6)
E = tuple(((j+1) % 6, j) for j in V)
source, target = E[2], E[5]
all_pairs = set(permutations(V, 2))


def structural_checks():
    anchors = {source}
    for i in range(len(all_pairs)):
        anchors = advance(anchors, all_pairs, reconnect)
    assert anchors == {(3, j) for j in V if j != 3}
    assert target not in anchors
    for r, mids in [(reconnect, {(3,0)}), (forward, {(2,0)})]:
        assert {e for e in all_pairs if r(source, e) and forward(e, target)} == mids
    print("Pure reconnects preserve donor 3. Two-step relays to 0->5 via 3->0 (R then forward) or 2->0 (forward twice)")
    for r, paths in [(incident, {(1,0), (3,4)}), (forward, {(1,0)})]:
        assert {(i,j) for i,j in product(V, repeat=2)
                if r(source,E[i]) and r(E[i],E[j]) and r(E[j],target)} == paths
        live = {source}
        for layer in range(1,4):
            live = advance(live,E,r)
            assert (target in live) == (layer == 3)
    ring = {tuple(sorted(e)) for e in E}
    chords = sorted(set(combinations(V,2)) - ring)
    assert len(chords) == 9
    hist = Counter()
    for bits in product([False,True], repeat=9):
        extra = {e for e,b in zip(chords,bits) if b}
        allowed = ring | extra
        reached = {tuple(sorted(source))}
        for n in range(1,4):
            reached = advance(reached, allowed, incident)
            if target in reached:
                break
        assert target in reached
        joins = {tuple(sorted((x,y))) for x in source for y in target}
        assert n == (2 if extra & joins else 3)
        hist[n] += 1
    assert hist == {2:480,3:32}
    print("Undirected supergraphs by shortest contact path length", dict(sorted(hist.items())))


def schedule_checks():
    p = Path(__file__).resolve().parents[1]/"input"/"all_steps.csv"
    assert hashlib.sha256(p.read_bytes()).hexdigest() == "1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd"
    with p.open() as f:
        D = {(tuple(map(int,row["phase_before"])),int(row["mark"])):int(row["debit"])
             for row in csv.DictReader(f)}
    assert len(D) == 108

    def run(z, word):
        paid = set()
        for j in word:
            if D[z,j]:
                paid.add(j)
            z = tuple((q-int(i==j))%3 for i,q in enumerate(z))
        return z, paid

    start,_ = run((0,1,2,0,1,2), (4,3,2,1,0,5))
    tested, by_mark, by_positive, sender, receiver = [], [], [], [], []
    for w in permutations(V):
        try:
            end, paid = run(start,w)
        except KeyError:
            continue
        assert paid == {1,2,4,5} and D[end,0] == 3
        label = "".join(map(str,w))
        tested.append(label)
        live = {source}
        live_paid = {source}
        sites = set(source)
        for j in w[3:]:
            e = E[(j-1)%6]
            live = advance(live,[e],incident)
            if j in paid:
                live_paid = advance(live_paid,[e],incident)
                if j in sites:
                    sites.add(e[1])
        if target in live:
            by_mark.append(label)
        if target in live_paid:
            by_positive.append(label)
        if 0 in sites:
            sender.append(label)
        if 5 in sites:
            receiver.append(label)
        if label in ("210543","215043"):
            assert sites == {2,3} and {e[1] for e in live} == {2,3}
            assert not {0,4,5}.intersection({e[1] for e in live})
            print(label,"suffix contacts", [((j-1)%6) for j in w[3:]],
                  "boundary contacts", sorted(e[1] for e in live), "sites by debit",sorted(sites))
    assert len(tested) == 20 and {"210543","215043"} <= set(tested)
    assert by_mark == sender == ["543210"] and by_positive == receiver == []
    print("20 synchronized schedules. Marked contacts reaching 5", by_mark,
          "positive-only", by_positive, "debit reach to 0", sender, "to 5", receiver)


if __name__ == "__main__":
    structural_checks()
    schedule_checks()
