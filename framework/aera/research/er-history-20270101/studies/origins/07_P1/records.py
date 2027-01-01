"""Test structural rows and distinguish a missing operational input from a rejection."""
import sqlite3, json, csv
from pathlib import Path
from itertools import product
if not __debug__:raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parents[1]
er=root/'05_Sources/Repository/framework/gravity-and-er-foam/AERA_r19_ER200_20261230/studies/ER200'
def database(name):
    con=sqlite3.connect((er/'data'/name).as_uri()+'?immutable=1&mode=ro',uri=True)
    assert con.execute('PRAGMA integrity_check').fetchone()==('ok',)
    return con
def table(name):
    with (er/name).open(encoding='utf-8-sig')as f:
        return list(csv.DictReader(f,delimiter='\t'))
c=json.loads((er/'records/contact.json').read_text())
assert c['input_B']['matrix']==[['N','E'],['E','N']]
assert c['construction']['shared_state_label']=='N'
assert [int(a['count']) for a in table('registration.tsv')]==[2,2,1,1]
assert {a['chart']:a['lower_operands'] for a in table('conditional_charts.tsv') if a['contains_u']=='1'}=={'A':'s,t','X':'b1,s','Y':'b0,t'}
assert 'SCHEMA_LEVEL' in json.loads((er/'genesis_query.json').read_text())['available_transforms']['status']
d=database('GENESIS_FIELD_RESOLUTION_BANDWIDTH.sqlite')
colors=dict(d.execute('select code,ordinal from colors'))
assert colors==dict(zip('ROYGBV',range(1,7)))
profiles={name:(colors[x],colors[y]) for name,x,y in d.execute('select qmo_address,left_color,right_color from resolution_profiles where ordered=1')}
assert len(profiles)==36
assert d.execute('select count(*) from structural_transitions').fetchone()==(360,)
arcs={(profiles[x],profiles[y]):name for name,x,y,status in d.execute('select qmo_address,source_profile,target_profile,status from structural_transitions') if status=='STRUCTURALLY_POSSIBLE'}
assert len(arcs)==360
assert set(arcs)=={(p,q) for p,q in product(profiles.values(),repeat=2) if sum(a!=b for a,b in zip(p,q))==1}
assert all(sum(p)!=sum(q) for p,q in arcs)
assert d.execute("select status from laws where qmo_address='@law/bw_filter'").fetchone()==('TYPE_CLOSED_RULE_OPEN',)
assert d.execute("select status from open_debt where qmo_address='@open/operative_bandwidth_rule'").fetchone()==('OPEN',)
assert database('R46.sqlite').execute('select count(*) from mask_clause_status').fetchone()==(8,)
def rows(z):
    s,t,b,j=z
    return dict(A=(s,t),B=(b,j),X=(j,s),Y=(b,t))
source=rows((1,1,2,5))
print('R01 contact and conditional charts checked. One-side structural arcs',len(arcs))
print('Sum-preserving structural arcs',sum(sum(p)==sum(q) for p,q in arcs))
for m in (1,2):
    target=rows((1,1,2+m,5-m))
    before,after=source['B'],target['B']
    assert (before,after) not in arcs
    via=sorted(k for k in profiles.values() if (before,k) in arcs and (k,after) in arcs)
    assert len(via)==2 and [sum(v) for v in via]==[7-m,7+m]
    print('numerator transfer',m,'lower targets',target)
    print('B via',via, 'mixed structural arcs', {e:arcs[source[e],target[e]] for e in ('X','Y')})
    print('primitive B arc absent here. Operative composite, local read, stage maps and physical outputs unknown.')
print('PASS only for stated profile graph and registration. No generic P1 exclusion.')
