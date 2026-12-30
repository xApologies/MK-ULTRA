"""R29 representative source test and R35/R37 restricted-profile checks."""
from collections import Counter
from itertools import product
import json
from pathlib import Path

def run(qmo):
    # The source prints eight representative forks, not all twenty.
    source = next(Path(qmo).glob('*_MODULI_R29_*.md')).read_text(encoding='utf-8').splitlines()
    rows = json.loads('\n'.join(source[66:1060]))
    assert len(rows) == 8 and len({tuple(x['state']) for x in rows}) == 8
    corners = ('q00','q01','q10','q11')
    edges = {frozenset((a,b)) for a,b in ((0,1),(0,2),(1,3),(2,3))}
    counts = Counter()
    for row in rows:
        assert row['best_count'] == 8 and list(map(len,row['equivalence_classes'])) == [4,4]
        pre = row['state']
        signatures = []
        for group in row['equivalence_classes']:
            sigs = set()
            for action in group:
                i,j = [corners.index(p) for p in action['edge']]
                e = frozenset((i,j))
                assert e in edges
                delta = action['delta']
                after = pre.copy()
                after[i] -= delta
                after[j] += delta
                assert action['to'] == after and delta == 1
                for watch in edges:
                    changed = {a for a in watch if pre[a]!=after[a]}
                    assert changed == e.intersection(watch)
                    counts[len(changed)] += 1
                sigs.add((tuple(pre),tuple(after),i,j,delta))
            signatures.append(sigs)
        assert len(signatures[0]) == len(signatures[1]) == 4
        assert signatures[0].isdisjoint(signatures[1])
        for watch in edges:
            left,right=[tuple(a for a in g if set(a[2:4]).isdisjoint(watch)) for g in signatures]
            assert len(left)==len(right)==1
            a,b=left[0],right[0]
            assert a[2:4]==b[2:4][::-1] and a[1]!=b[1]
            assert all(a[1][i]==b[1][i]==pre[i] for i in watch)
    print('PASS R29. In all 32 fork and monitored-edge cases the two inequivalent classes include opposite transfers elsewhere with identical monitored values.')
    assert counts == {0:64,1:128,2:64}
    print("PASS R29. Eight archived representative forks, 64 transfers. Both endpoints change on the selected edge every time. Among 256 edge comparisons only the 64 disjoint observations keep both values.")
    profiles = set(product(range(6),repeat=2))
    moves = [(-1,0),(1,0),(0,-1),(0,1)]
    edges = [(x,tuple((i+j)%6 for i,j in zip(x,d))) for x in profiles for d in moves]
    assert len(profiles)==36 and len(set(edges))==144
    assert all(sum(i!=j for i,j in zip(x,y))==1 for x,y in edges)
    for mask in product((False,True),repeat=4):
        assert not any(x==y for k,(x,y) in enumerate(edges) if mask[k%4])
    print("PASS R35 and R37. No coarse primitive preserves both exact profile slots, including under all 16 local masks.")
if __name__ == '__main__':
    run(Path(__file__).parent)
