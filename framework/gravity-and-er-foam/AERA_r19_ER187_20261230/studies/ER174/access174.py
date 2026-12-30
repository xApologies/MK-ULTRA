"""ER174. Audit E032 feature-reveal order from the recorded words.

No assumption is made that the fixture is a Genesis contact or that these
reads are available at a specific u. The audit compares the archived traces.
"""
import csv
from itertools import combinations
from pathlib import Path


def check():
    path, = Path(__file__).resolve().parent.rglob('SIX_SQUARE_WATCHER_CONNECTION_AUDIT.csv')
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    features = ('chi_history', 'adjacency_memory', 'corridor_memory', 'persistent_memory')
    expected = {(background, frozenset(pair))
                for background in ('fresh', 'H2_conditioned')
                for pair in combinations(features, 2)}
    seen = set()
    for row in rows:
        a, b = row['feature_a'], row['feature_b']
        key = row['underlying_state'], frozenset((a,b))
        assert key in expected and key not in seen
        seen.add(key)
        left, right = (tuple(s.strip() for s in row[k].split(';'))
                       for k in ('path_ab_history','path_ba_history'))
        assert left == (f'refine(+{a})', f'refine(+{b})')
        assert left == right[::-1] and left != right and set(left) == set(right)
        assert row['same_underlying_payload'] == row['same_readout_context'] == 'True'
        assert row['same_history_record'] == 'False'
        assert row['history_mismatch'] == 'True'
        for k in ('ancestry', 'chirality', 'invariant_residue', 'presentation'):
            assert row[k+'_mismatch'] == 'False'
        assert row['K_ID'] == row['K_PRES'] == row['K_Conn_identity_quotient'] == '0'
        assert row['K_Conn_full_history_sensitive'] == 'NONZERO'
    assert seen == expected
    print('PASS E032. All six feature pairs on both backgrounds have equal final feature sets and unequal ordered reveal words.')


if __name__ == '__main__':
    check()
