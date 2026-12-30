"""ER152 | Conditional recovery of the R37 ordered source.
R37 uses the six basin cycle and four slot-labelled oriented crossings.
This finite test fixes the occupied addresses and varies the abstract
coarse labels. It makes no claim that all profiles are realized, that
a particular word is admitted at P1, or that its direction data are
available in inherited History. A difference is a consistency test,
not physical inverse transport. No portal is postulated.
"""
from itertools import product
from collections import Counter
C = tuple(range(6))
P = tuple(product(C, repeat=2))
D = ((1,0),(-1,0),(0,1),(0,-1))
def shift(p,d):
    return tuple((x+y)%6 for x,y in zip(p,d))
def unordered(p):
    return tuple(sorted(p))  # retains multiplicity
def signature(p,d):
    return unordered(p), unordered(shift(p,d))
# A slot-labelled directed R37 word acts by its summed displacement on
# the coarse coordinates only. Its actual order and winding need not be
# recoverable from that displacement. Every residue pair occurs.
assert {shift((0,0),d) for d in P} == set(P)
total, single = Counter(), Counter()
for d in P:
    assert {shift(p,d) for p in P} == set(P)
    # Read slot 0 at the first inspection and slot 1 at a later one.
    assert len({(p[0],shift(p,d)[1]) for p in P}) == 36
    assert set(Counter(shift(p,d)[1] for p in P).values()) == {6}
    counts = Counter(signature(p,d) for p in P)
    for p in P:
        k = counts[signature(p,d)]
        assert k == 1 + int(p[0]!=p[1] and d[0]==d[1])
        total[k] += 1
        if d in {shift((0,0),e) for e in D}:
            single[k] += 1
assert total == {1:1116,2:180}
assert single == {1:144}
# If the moved slot is forgotten, swapping both the start and each
# letter gives the same unordered trace, by induction on the word.
for p,d in product(P,D):
    assert shift(p[::-1],d[::-1]) == shift(p,d)[::-1]
    assert signature(p[::-1],d[::-1]) == signature(p,d)
print('PASS On the full R37 graph a fixed move word acts bijectively on 36 possible starts. A known value for one slot leaves six. Reading each at a known time suffices.')
print('PASS With both inspections unordered, 1116 of 1296 start/displacement cases identify a single ordered start. The other 180 leave two. All 144 single crossings identify their start given the moved slot and sign.')
print('PASS Exchanging slot names throughout preserves all unordered snapshots and signs when the moved slot is hidden.')
