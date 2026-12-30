"""Read original frozen SQL, compare two control masks as diagnostics only."""
from pathlib import Path
import itertools, sqlite3, json, hashlib, csv, collections
p = Path(__file__).resolve().parent/"data"

def source(i):
    f = p/f'S{i}'
    b = f.read_bytes()
    m = json.loads(f.with_suffix('.meta').read_text())
    assert hashlib.sha256(b).hexdigest()==m['sha256']
    assert hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==m['blob']
    return f

def query(i,t):
    with sqlite3.connect(source(i).as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        assert c.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
        return c.execute('SELECT * FROM '+t).fetchall()

assert [r[1] for r in query(21981,'watcher_criteria')]==['ancestry','chirality','invariant','typing','operative_admissibility','minimal_extra_structure']
rows = query(22025,'candidates')
assert {r[1:] for r in rows}=={('PASS_EQUAL_GENERIC','PASS_EQUAL_NO_PREFERENCE','NO_DIFFERENCE_SUPPLIED','PASS_LOCAL_T2','UNKNOWN_REQUIRES_INSTANCE','TIE')}
actions = {r[0] for r in rows}
assert actions == {'A+','A-','B+','B-'}
assert len(query(21990,'mask_clauses'))==8
assert [r[2] for r in query(21972, 'mask_clause_status')]==['PARTIAL']*4+['STRONG_PARTIAL']*2+['OPEN','STRONG_PARTIAL']
assert len(query(22015, 'bridge_steps'))==5
masks=[set(subset) for r in range(len(actions)+1) for subset in itertools.combinations(actions, r)]
stats=collections.Counter()
for a,b in itertools.product(masks,repeat=2):
    stats['pairs']+=1
    stats['equal']+=a==b
    stats['common_action_exists']+=bool(a&b)
    stats['unique_intersection']+=len(a&b)==1
    stats['same_local_singleton']+=a==b and len(a)==1
    stats['nonempty_disjoint']+=bool(a and b and not a&b)
    stats['at_least_one_empty']+=not a or not b
assert stats==dict(pairs=256,equal=16,common_action_exists=175,unique_intersection=108,same_local_singleton=4,nonempty_disjoint=50,at_least_one_empty=31)
print('Illustrative mask counts only',stats)
theorem=(p.parent/"qmo"/"HYDROGEN_LIFT_SELECTION_THEOREM.md").read_text()
assert 'for a fixed full operative state' in theorem
with (p.parent/"qmo"/"SIX_SQUARE_WATCHER_CONNECTION_AUDIT.csv").open(newline='') as f:
    checks=list(csv.DictReader(f))
assert len(checks)==12
assert len({(r['square_id'],r['underlying_state']) for r in checks})==12
for r in checks:
    assert r['K_ID']==r['K_PRES']=='0' and r['K_H']=='NONZERO_TYPED_HISTORY_DEFECT'
    assert r['path_ab_history'].split(' ; ')==r['path_ba_history'].split(' ; ')[::-1]
    assert r['same_underlying_payload']==r['same_readout_context']=='True'
    assert r['same_history_record']=='False'
print('Reported E032 Hydrogen witness rows checked:',len(checks))
