"""ER173. Compare two archived readings of the same E043 orbit.

Exact arithmetic on the printed CSV values. This checks the archived order,
not the original simulation, precision of the fields, access at a Genesis site,
or correspondence of any controlled depth with a specific parent transaction.
"""
import csv
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
from itertools import combinations


def rows(name):
    # Locate the two verified snapshots next to or below this file.
    path, = Path(__file__).resolve().parent.rglob(name)
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def orbit_views():
    top = rows('HISTORY_DEPTH_TO_TOPOGRAPHIC_CLASS.csv')
    fine = rows('CROSS_PROBE_ORDER_COORDINATES.csv')
    assert len(top) == 17 and len(fine) == 119
    ks = tuple(range(17))
    assert tuple(int(r['history_depth_k']) for r in top) == ks
    # The topographic classification refers to whole controlled writes.
    tags = [r['topographic_class'] for r in top]
    assert tags == ['T'+str(min(i, 6)) for i in ks]
    pairs = list(combinations(ks, 2))
    for field in ('topographic_class','topology_only_digest','positioned_topography_digest'):
        equal = [(i,j) for i,j in pairs if top[i][field] == top[j][field]]
        assert equal == list(combinations(range(6,17), 2))
    assert len(equal) == 55 and len(pairs) == 136
    # Compare distances independently of the archived rank column.
    views = defaultdict(dict)
    for r in fine:
        k, view = int(r['history_depth_k']), r['projection']
        assert k in ks and view not in views[k]
        views[k][view] = Fraction(r['normalized_distance_to_E16'])
    assert len(views[0]) == 7
    assert all(views[k].keys() == views[0].keys() for k in ks)
    assert all(min(views[i].values()) > max(views[j].values()) for i,j in pairs)
    print('PASS E044. The 17 depths occupy 7 topographic classes. Exactly 55 pairs agree in the coarse view.')
    print('PASS E046. The 119 recorded values have disjoint envelopes for all 136 depth pairs. This view uses E16.')


if __name__ == '__main__':
    orbit_views()
