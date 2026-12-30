"""ER174 inherits the ER171 contact and contract controls. These are finite logic checks and exact source-algebra tests.
No choice of a physical coefficient, transaction or state is made here."""
import ast
import json
import runpy
from collections import Counter
from itertools import product
from pathlib import Path

root=Path(__file__).resolve().parent
q=root/'qmo'
rec=root/'records'
def read(f):return f.read_text(encoding='utf-8')
def load(f):return json.loads(read(f))

def seam():
    d=load(rec/'contact.json')
    assert d['construction']['identifications']==['l_12 ~ r_11']
    assert d['input_A']['matrix']==[['E','N'],['N','E']]
    assert d['input_B']['matrix']==[['N','E'],['E','N']]
    X={}
    for h,i,j,z in product('AB',range(2),range(2),range(2)):
        x=(h,i,j,z)
        uid='q' if x in (('A',0,1,0),('B',0,0,0)) else x
        value=(d['input_'+h]['matrix'][i][j]=='E')^bool(z)
        assert X.setdefault(uid,value)==value
    b0,b1,u=('B',0,1,0),('B',1,0,0),('A',0,1,1)
    assert len(X)==15 and not X['q'] and all(X[v] for v in (b0,b1,u))
    A,B=({k for k in X if k=='q' or k[0]==h} for h in 'AB')
    E=set(product(A,A))|set(product(B,B))
    assert len(E)==127 and (b0,u) not in E and (b1,u) not in E
    assert {v for v in X if (b0,v) in E and (v,u) in E}=={'q'}
    # The image is the same host pair with either arm.
    assert (b0[0],u[0])==(b1[0],u[0])
    # Removal-only filters preserve absence, even for complete internal relations.
    print('PASS 15 joined byte addresses. Neither mixed edge is in the maximal internal image. The host-pair projection merges both arms.')


def pipeline():
    p=load(q/'pipeline2_v0_4_phase4_completion.json')
    stages={x['region']:x for x in p['pipeline_regions']}
    assert 'resolved T7' in p['handoff_from']['expected_input']
    assert stages['R0']['outputs']==['identity_baseline','chirality_read_only_baseline',
                                     'artifact_channel_integrity','pre_exposure_reference']
    assert stages['R1']['outputs']==['surface_map','adjacency_map','candidate_exposure_surfaces','compatibility_map']
    assert stages['R2']['outputs']==['transfer_baseline','regulated_exchange_profile','pre_exposure_saturation_reference']
    assert any('record continuity exchange history' in x for x in stages['R2']['five_dimensional_actions'])
    assert p['new_phase3_registers']['continuity_transfer_register']['fields']==[
        'exchange_direction','exchange_symmetry','occupancy_transfer_score','chirality_pressure_delta',
        'shell_influence_score','closure_integrity_score']
    assert stages['R3']['outputs']==['persistent_coupling_map','corridor_memory','shell_sharing_memory','pre_r4_ecology_state']
    assert 'ancestry register' in stages['R4']['domain_inputs']
    products=stages['R4']['domain_outputs']
    assert len(products)==6 and 'ancestry_map' in products
    assert 'preserved ancestry register' in read(q/'R4_DOMAIN_SPEC.md')
    assert 'ancestry preserves original manifold identity' in read(q/'R4_OPERATOR_MODEL.md')
    tree=ast.parse(read(q/'r4_r5_r6_reference_pseudocode.py.txt'))
    calls={ast.unparse(a.func):a for a in ast.walk(tree) if isinstance(a,ast.Call)}
    assert ast.unparse(calls['build_corridor_candidates'].args[-1])=='state.ancestry'
    named=[n.arg for n in calls['state.with_R4_outputs'].keywords]
    assert len(named)==5 and 'ancestry_map' not in named
    assert not any(getattr(n,'name','') in ('build_corridor_candidates','with_R4_outputs') for n in ast.walk(tree))
    checks=load(rec/'pipeline2_v0_4_phase4_test_sequence.json')['prerequisite_tests']
    assert 'identity' in checks[0]['gate'] and 'transfer' in checks[1]['gate']
    print('PASS T7-R4 named handoffs, R2 transfer register, R4 input ancestry, six required domain products and five explicit reference keywords.')

def pointers():
    # Read the saved state and archived rows. Do not invoke traversal or commit.
    road=[json.loads(x) for x in read(rec/'ROAD_HISTORY.jsonl').splitlines()]
    live=load(rec/'LIVE_RUNTIME_STATE.json')
    assert len(road)==2
    tokens=[e['history_token'] for e in road]
    assert tokens==['RRH-e59b42536985','RRH-bc7705935863']
    assert [i for i,e in enumerate(road,1) if e['history_token']==live['road_history_token']]==[2]
    assert road[0]['from_presentation']==live['road_orientation']==road[1]['to_presentation']=='WHITE_SUPERPOSE'
    assert road[1]['from_presentation']==road[0]['to_presentation']=='BLACK_NEON'
    assert road[0]['semantic_state_hash']==road[1]['semantic_state_hash']
    print('PASS Road archive. Live orientation returns. Live token selects exactly row two among the two stored rows.')
    runtime=runpy.run_path(str(q/'transduction_runtime_v0_1.py.txt'))['TransductionRuntime'](rec)
    ledgers={d['ledger_id']:d for d in load(rec/'QMO_LEDGER_REGISTRY.json')['entries']}
    refs=['QMO_LEDGER_REGISTRY.json#L-226','QMO_LEDGER_REGISTRY.json#L-234']
    assert 'H_total' in ledgers['L-226']['body_markdown'] and 'History = path' in ledgers['L-234']['body_markdown']
    assert runtime.view('@history')['history'] is None
    for h in [None,*tokens]:
        row=runtime.view('@history',history=h)
        assert row['provenance']==refs and row['history']==h
    hist=runtime.history('@history')
    assert hist=={'handle':'@history','model':load(rec/'HISTORY_HOLONOMY_MODEL.json')}
    info=runtime.transport('@history',[])
    assert info['status']=='VALIDATION_REQUIRED' and info['mutation_performed'] is False
    print('PASS Independent query runtime. Both supplied strings echoed, same documentary references, no History argument gives None, model returned and no transport performed.')
    layers=['T'+str(i) for i in range(8)]
    words={}
    for stage in ['T7','R0','R1','R2','R3','R4']:
        doc=load(rec/(stage+'_history_manifold.json'))
        if stage!='T7': layers.append(stage)
        assert doc['ancestry_topology']=={'preserved':True,'lineage_layers':layers}
        assert doc['environment_manifold']['history_layers']==doc['environment_manifold']['er_foam_record']==layers
        words[stage]=tuple(layers)
    assert words['R2']==words['R0']+('R1','R2')
    print('PASS Separate history manifolds T7, R0, R1, R2, R3, R4. Lineage layers have lengths 8 to 13. R0 to R2 appends the stage names R1 and R2.')

def formal():
    # Logical examples only. No example is offered as an admitted physical visit.
    events=('completed B','failed B','joint B','read')
    cases=0
    for n in range(5):
        for w in product(events,repeat=n):
            for cut in range(n+1):
                head=w[:cut]
                tail=w[cut:]
                assert head+tail==w
                assert [k for k in range(n+1) if head+w[k:]==w]==[cut]
                uses=[j for j,token in enumerate(w,1) if j>cut and token in ('completed B','joint B')]
                assert uses==[j+cut for j,token in enumerate(tail,1) if token in ('completed B','joint B')]
                cases+=1
    print('PASS',cases,'prefix cuts over diagnostic words of length zero through four, including repetitions, failed attempts and joint roles.')
    from itertools import combinations
    candidates=frozenset((1,2,3))
    power=[frozenset(x) for n in range(4) for x in combinations(candidates,n)]
    direct={1,2}&{2,3}
    assert direct=={2}
    # If both records refer to one use, the actual solutions must lie in
    # their intersection. Otherwise the two roles can vary independently.
    assert (1,3) in set(product((1,2),(2,3))) and 3 not in direct
    cases=0
    for a,b,joint in product(power,repeat=3):
        if joint and joint<=a&b:
            cases+=1
            if len(a&b)==1:assert joint==a&b
    print('PASS',cases,'nonempty correlated parent sets within compatible R0 and R2 constraints on three possible uses. Unwitnessed independent uses need not agree.')
    # A permission can be common even if whole families differ.
    for answers in [('e1','e2'),('e1','absent'),('absent','undefined')]:
        assert len(set(answers))>1
    families=[{'s','t'},{'s'}]
    assert set.intersection(*families)=={'s'} and families[0]!=families[1]
    for a,b in product(power,repeat=2):
        for token in candidates:
            assert (token in a&b)==all(token in x for x in (a,b))
            assert ((token in a)==(token in b))==(token not in a^b)
    print('PASS Parent, domain, common step and agreement of whole families are separate tests.')

if __name__=='__main__':
    if not __debug__:raise ValueError('Run with assertions enabled')
    seam()
    pipeline()
    pointers()
    formal()
    for f in ('ledger174.py','access174.py'):
        runpy.run_path(str(root/f),run_name='__main__')

