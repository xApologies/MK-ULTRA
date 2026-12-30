"""ER173 inherits the ER171 contact and contract controls. These are finite logic checks and exact source-algebra tests.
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

def contracts():
    u=read(q/'UCM_RECOVERY_CANON_20260818.md')
    assert 'H = ancestry history' in ' '.join(u.split())
    assert 'PossibilitySet=R4(M,ER,Chi,A,W,H)' in ''.join(u.split())
    assert 'candidate coupling paths' in u
    d=load(q/'pipeline2_v0_4_phase4_completion.json')
    by={x['region']:x for x in d['pipeline_regions']}
    assert list(by)==['R'+str(i) for i in range(8)]
    assert 'pre_r4_ecology_state' in by['R3']['outputs']
    assert len(by['R4']['domain_inputs'])==5
    assert 'corridor candidate map' in read(q/'R4_DOMAIN_SPEC.md')
    assert 'corridor candidate map' not in by['R4']['domain_inputs']
    assert 'ancestry register' in by['R4']['domain_inputs']
    assert len(by['R4']['domain_outputs'])==6
    assert {'ancestry_map','corridor_candidates'}<=set(by['R4']['domain_outputs'])
    assert 'ordered_transformation_trace' in by['R5']['domain_outputs']
    assert 'chirality_write' in by['R4']['phase4_forbidden_operations']
    assert d['r4_r5_r6_operator_contract']['forward_sequence']==['R3','R4','R5','R6','R7']
    tree=ast.parse(read(q/'r4_r5_r6_reference_pseudocode.py.txt'))
    assert all(getattr(n,'name',None)!='build_corridor_candidates' for n in ast.walk(tree))
    call,=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='build_corridor_candidates']
    assert [ast.unparse(a) for a in call.args]==['state.manifolds','chi','adjacency','strain','state.ancestry']
    print('PASS UCM ancestry H, five Phase 4 inputs, six R4 outputs, the domain-sheet candidate map and the unimplemented builder call.')

from itertools import combinations
from math import comb


def recorded_ancestry():
    previous = None
    for k in (3, 4):
        doc = load(rec / ('R%d_history_manifold.json' % k))
        a = doc['ancestry_topology']
        fields = ['T'+str(i) for i in range(8)] + ['R'+str(i) for i in range(k+1)]
        assert a == {'preserved': True, 'lineage_layers': fields}
        assert doc['retention_topology']['inventory_retention'] == '113/113'
        assert doc['environment_manifold']['history_layers'] == fields
        assert doc['environment_manifold']['er_foam_record'] == fields
        if previous is not None:
            assert previous + ['R4'] == fields
        previous = fields
    print('PASS R3 and R4 archive. The ancestry lists have 12 and 13 stage labels. Only R4 was added.')



import csv
from fractions import Fraction
from itertools import accumulate


def register_versions():
    v3 = load(rec/'pipeline2_v0_3_phase3_completion_REFERENCE.json')
    v4 = load(q/'pipeline2_v0_4_phase4_completion.json')
    reg = v4['new_phase3_registers']
    assert reg == v3['new_phase3_registers'] and len(reg)==6
    assert sum(len(r['fields']) for r in reg.values())==35
    pair, flow, corridor, shell, composite = [
        reg[name+'_register']['fields'] for name in
        ('coupling_class','continuity_transfer','corridor_memory','shell_sharing_memory','composite_candidate')]
    assert {'pair_id','cycle_count'} <= set(pair)
    assert 'exchange_direction' in flow and 'multi_cycle_retention' in corridor
    assert 'saturation_state' in shell and 'candidate_id' in composite
    assert reg['composite_candidate_register']['purpose'].startswith('Only R5')
    def regions(doc):
        return {row['region']:row for row in doc['pipeline_regions']}
    old,new=regions(v3),regions(v4)
    key='five_dimensional_actions'
    assert old['R3'][key]==new['R3'][key][:5] and len(old['R3'][key])==5
    assert old['R4']['name']!=new['R4']['name']
    assert 'ordered_transformation_trace' in new['R5']['domain_outputs']
    assert 'ancestry register' in new['R5']['domain_inputs']
    assert 'pre_exposure_reference' in new['R0']['outputs']
    assert 'preserved ancestry register' in read(q/'R4_DOMAIN_SPEC.md')
    assert 'ancestry preserves original manifold identity' in read(q/'R4_OPERATOR_MODEL.md')
    print('PASS All 6 shared register definitions, 35 fields and first 5 R3 actions agree. R4 role differs. Active register requirements checked.')


def runner_and_ledger():
    def assignments(name):
        t=ast.parse(read(q/name))
        return {node.lineno:ast.dump(node) for node in ast.walk(t) if isinstance(node,ast.Assign)}
    h=assignments('MK43U_H2_concurrent_traversal_reconstructed.py.txt')
    e=assignments('RUN_R_WITH_LOCAL_CORRIDOR_STRESS.py.txt')
    for lineno in (19,20,21,22,35,36,37,38,39,50,52,55,56,57,62,64):
        assert h[lineno+369]==e[lineno],lineno
    def metrics(name):
        with (rec/name).open(encoding='utf-8-sig',newline='') as f:
            rows=list(csv.DictReader(f))
        key={(int(x['cycle']),x['stage'],x['metric']):Fraction(x['value']) for x in rows}
        assert len(rows)==len(key)==108
        return key
    on=metrics('R0_R7_three_cycle_metrics.csv')
    off=metrics('PAIR_CLOSURE_ABLATION_R0_R7.csv')
    assert on.keys()==off.keys()
    for i in (1,2,3):
        key=i,'R3','persistent_coupling_memory_mean'
        assert off[key]>on[key]>0
        for recs,enabled in ((on,True),(off,False)):
            assert recs[i,'R2','gross_exchange_A_to_B_fraction']>0
            assert recs[i,'R2','gross_exchange_B_to_A_fraction']>0
            val=recs[i,'R4','corridor_candidate_mean']
            assert (val>0 if enabled else val==0)
            assert recs[i,'R6','pair_corridor_survives']==int(enabled)
            assert recs[i,'R7','stable_pair_edge']==int(enabled)
            assert recs[i,'R7','ancestry_identity_B_preserved']==1
    print('PASS 15 source assignments match across the H2 and E050 functions. All 216 archived H2 rows indexed. In all 3 pair-disabled cycles R3 mean was higher and R4 pair mean was zero.')


def appended():
    # Full causal provenance of the actual construction: each H_i references
    # the preceding H, and its own typed append with an independent position.
    ncases=0
    for k in range(7):
        for roles in product(('B','other','joint-B'),repeat=k):
            hist=[()]
            premises={('H',0):(),('op',0):()}
            for i,role in enumerate(roles,1):
                hist.append(hist[-1]+((i,role),))
                premises['H',i]=(('H',i-1),('event',i))
                premises['event',i]=()
            premises['op',1]=(('H',k),)
            todo=[('op',1)]
            seen=set()
            while todo:
                v=todo.pop()
                if v not in seen:
                    seen.add(v)
                    todo.extend(premises[v])
            ids=sorted(i for t,i in seen if t=='event')
            assert ids==list(range(1,k+1))
            assert [(i,roles[i-1]) for i in ids if roles[i-1]!='other']==[
                    e for e in hist[-1] if e[1]!='other']
            ncases+=1
    print('PASS',ncases,'resolvable append histories through length 6. Repeated visits kept by position. One joint role per joint event.')


def closed_records():
    # All 2^12 directed graphs on four distinct nodes with no self-arcs.
    # Node i requires node j. Check every nonempty subset of role nodes,
    # in inherited index order. Compare the least-closure condition to the
    # independent direct inventory of all closed sets. Cycles are allowed.
    n=4
    arcs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    total=success=0
    for bits in range(1<<len(arcs)):
        deps=[(i,j) for k,(i,j) in enumerate(arcs) if bits & (1<<k)]
        closed=[a for a in range(1<<n) if all(not a&(1<<i) or a&(1<<j) for i,j in deps)]
        reach=[{i} for i in range(n)]
        for i,j in deps:reach[i].add(j)
        for h in range(n):
            for i in range(n):
                if h in reach[i]: reach[i].update(reach[h])
        for role in range(1,1<<n):
            seq=[i for i in range(n) if role & (1<<i)]
            required=all(i in reach[j] for i,j in zip(seq,seq[1:]))
            prefix={0}
            mask=0
            for i in seq:
                mask|=1<<i
                prefix.add(mask)
            actual=all((a & role) in prefix for a in closed)
            assert actual==required
            if not required:
                i,j=next((i,j) for i,j in zip(seq,seq[1:]) if i not in reach[j])
                counter=sum(1<<v for v in reach[j])
                assert counter in closed and (counter & role) not in prefix
            total+=1
            success+=required
    assert total==61440
    print('PASS',total,'graph and role tests on 4096 four-node dependency graphs.',success,'prefix guarantees and',total-success,'explicit counterexamples to universal prefix retention.')


def counts():
    total=0
    for k in range(1,8):
        for v in product(range(3),repeat=k):
            observed=tuple(accumulate(v))
            assert (observed==tuple(range(1,k+1))) == all(x==1 for x in v)
            total+=1
    assert tuple(accumulate([0,2]))[-1]==tuple(accumulate([1,1]))[-1]
    assert tuple(accumulate([0,2]))!=tuple(accumulate([1,1]))
    print('PASS',total,'cycle-count sequences for zero, one or two visits per pass, up to seven passes.')


def information():
    # Equal observations have to imply equal answers. Enumerate actual
    # decoders independently for every small case, with defined empty
    # permissions distinguished from unavailable evaluation.
    def sufficient(view,answer):
        return all(view[i]!=view[j] or answer[i]==answer[j] for i,j in combinations(range(len(view)),2))
    tested=0
    cases=set()
    for view in product(range(2),repeat=3):
        for visits in product(range(2),repeat=3):
            for gates in product(('empty','enabled','unevaluated'),repeat=3):
                f=sufficient(view,visits)
                g=sufficient(view,gates)
                for answer,ok in ((visits,f),(gates,g)):
                    assert ok==any(tuple(d[i] for i in view)==answer for d in product(set(answer),repeat=2))
                cases.add((f,g))
                tested+=1
    assert len(cases)==4
    # A read after departure cannot serve as a local pre-departure observation.
    labels=('first','second')
    def refine(visible,ops):
        relation={(i,j) for i,j in product(range(len(visible)),repeat=2) if visible[i]==visible[j]}
        while True:
            keep={(i,j) for i,j in relation if all(
                (i not in t and j not in t) or
                (i in t and j in t and (t[i],t[j]) in relation) for t in ops)}
            if relation==keep:return keep
            relation=keep
    local={0:0,1:1}
    depart={0:2,1:3}
    obs=('same','same',*labels)
    assert (0,1) in refine(obs,[local]) and (0,1) not in refine(obs,[local,depart])
    # Fixed projection merges both visits. Any downstream read then agrees.
    projection=(0,0)
    assert all(f[projection[0]]==f[projection[1]] for f in product(range(2),repeat=2))
    assert sufficient((0,1),labels) and not sufficient(projection,labels)
    print('PASS',tested,'observation, visit and permission combinations. All four sufficiency cases, local vs later distinction and fixed shell projection checked.')


if __name__=='__main__':
    seam()
    contracts()
    register_versions()
    recorded_ancestry()
    runpy.run_path(str(root/'runtime173.py'),run_name='__main__')
    runner_and_ledger()
    runpy.run_path(str(root/'control173.py'),run_name='__main__')
    appended()
    closed_records()
    counts()
    information()

