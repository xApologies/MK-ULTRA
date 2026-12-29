"""Check source handoff fields, cumulative archive and independent hydrogen record.
Checks the records as deposited. This script does not run the historical simulation.
"""
import csv,json,hashlib
from pathlib import Path
from decimal import Decimal
D=Path(__file__).resolve().parent
R=D/'records'
def tab(p):
    with p.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def read(n):return json.loads((R/n).read_text(encoding='utf-8'))
def verify():
    refs=tab(D/'ER118_sources.tsv')
    names={p.name for p in R.iterdir() if p.is_file()}
    assert len(names)==9
    for n in sorted(names):
        digest=hashlib.sha256((R/n).read_bytes()).hexdigest()
        assert any(Path(row['repository_path']).name==n and row['file_SHA256']==digest for row in refs),n
    p1=read('phase3_ready_pipeline.json')
    p2=read('pipeline2_v0_4_phase4_completion.json')
    ci=p1['coupling_interface']
    assert ci['status']=='exposed, inactive' and len(ci['future_phase3_fields'])==7
    assert 'resolved T7' in p2['handoff_from']['expected_input']
    regs=p2['new_phase3_registers']
    assert 'pair_id' in regs['coupling_class_register']['fields']
    assert 'pair_id' not in regs['continuity_transfer_register']['fields']
    regions=p2['pipeline_regions'][:3]
    assert [r['region'] for r in regions]==['R0','R1','R2']
    assert [len(r['outputs']) for r in regions]==[4,4,3]
    assert all(r['chirality_access']=='read_only' for r in regions)
    assert regions[2]['completion_metric']=='nonzero controlled transfer with high identity preservation'
    handoff=tab(D/'handoff.tsv')
    assert [(r['stage'],r['contract_output']) for r in handoff]==[(z['region'],v) for z in regions for v in z['outputs']]
    print('PASS nine archival file digests, inactive T interface, all 4 + 4 + 3 output names, read-only chirality, pair-id schema and R2 metric.')
    layers=['T'+str(i) for i in range(7)]
    original=None
    for s in ('T7','R0','R1','R2'):
        layers.append(s)
        rec=read(s+'_history_manifold.json')
        assert rec.pop('stage')==s
        env=rec['environment_manifold']
        assert env.pop('occupied_domain')==s
        assert env.pop('environmental_memory_density')==len(layers)
        assert env.pop('history_layers')==env.pop('er_foam_record')==rec['ancestry_topology'].pop('lineage_layers')==layers
        assert sum(rec['manifold_ecology']['inventory'].values())==113
        if original is None:original=rec
        assert rec==original
    print('PASS cumulative archive T7 through R2. Three ordered histories length 8, 9, 10, 11. After the six declared fields all other values agree, inventory 113.')
    with (R/'R0_R7_three_cycle_metrics.csv').open(encoding='utf-8',newline='') as f:
        rows=[r for r in csv.DictReader(f) if r['cycle']=='1' and r['stage']=='R2']
    vals={r['metric']:Decimal(r['value']) for r in rows}
    assert len(rows)==len(vals)==6
    assert vals['gross_exchange_A_to_B_fraction']==vals['gross_exchange_B_to_A_fraction']==Decimal('0.03953317524712755')
    assert vals['net_inventory_change_A_fraction']==vals['net_inventory_change_B_fraction']==0
    code=next(R.glob('*.py.txt')).read_text(encoding='utf-8')
    assert all(x in code for x in ('return np.zeros_like(a)',"F_AB = kx * surface * A['C']","F_BA = kx * surface * B['C']",'exchange_map = normalize01(F_AB + F_BA)'))
    print('PASS independent H+H ledger, cycle 1. Positive equal recorded gross fractions and zero net inventory changes. No value used at P1.')
if __name__=='__main__':verify()
