"""ER175 inherits the ER171 contact and contract controls. These are finite logic checks and exact source-algebra tests.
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


def relation_controls():
    from contextlib import redirect_stdout
    from io import StringIO
    # R08 distinguishes source orders. The same assignment to a different
    # invocation carries no invocation index in the R08 view.
    with redirect_stdout(StringIO()):
        model=runpy.run_path(str(q/'R08_RESOLUTION_READOUT_VERIFIER.py.txt'))
    a,b=model['F_AB'],model['F_BA']
    assert model['R2'](a)==model['R2'](b) and model['R3'](a)!=model['R3'](b)
    assert model['R3'](a)==model['R3'](a.copy())
    assert a['seam']==b['seam']=='q' and a['witness']!=b['witness']
    print('PASS R08 original verifier. The seam aliases AB and BA while the full order and witness separate them.')
    p=load(q/'pipeline2_v0_4_phase4_completion.json')
    stages={d['region']:d for d in p['pipeline_regions']}
    assert 'resolved T7' in p['handoff_from']['expected_input']
    assert 'pre_exposure_reference' in stages['R0']['outputs']
    assert 'candidate_exposure_surfaces' in stages['R1']['outputs']
    assert stages['R2']['outputs']==['transfer_baseline','regulated_exchange_profile','pre_exposure_saturation_reference']
    assert 'ancestry register' in stages['R4']['domain_inputs']
    assert 'ancestry_map' in stages['R4']['domain_outputs']
    assert any('record continuity exchange history' in w for w in stages['R2']['five_dimensional_actions'])
    print('PASS T7 handoff, R0 reference, R1 exposure, R2 register and History, R4 ancestry.')
    # The diagnostic uses a pair of uses of one role, with two evidence
    # paths to the first use. A separate edge binds the role consumed.
    abstract=[('one',1,'B'),('one',2,'B')]
    a,b=abstract
    def possible(paths):return {e for path,e in paths}
    assert possible([('first',a),('second',a)])=={a}
    assert possible([('first',a),('second',b)])==set(abstract)
    # A full word may give both uses when the input-role binding is absent.
    assert len({(tuple(abstract),'B') for e in abstract})==1
    assert len({(tuple(abstract),'B',e) for e in abstract})==2
    print('PASS Diagnostic role records. Duplicate evidence for one use differs from two completed uses of one role.')

def pairs():
    from itertools import combinations
    nsets=0
    for n in range(1,5):
        subsets=[set(t) for k in range(n+1) for t in combinations(range(n),k)]
        for a,b in product(subsets,repeat=2):
            assignments={(x,y) for x in a for y in b if x!=y}
            assert bool(assignments)==bool(a and b and len(a|b)>=2)
            nsets+=1
    assert nsets==340
    print('PASS All 340 pairs of receiving sets on one to four possible occurrences, under distinctness alone.')
    # Two possible assignments of two distinct roles. Compare the propagation
    # of compatible assignments with exhaustive enumeration of full paths.
    slots=((0,1),(1,0))
    edges=list(product(slots,repeat=2))
    rels=[{e for e,t in zip(edges,bits) if t} for bits in product([0,1],repeat=len(edges))]
    def forward(x,r):return {b for a,b in r if a in x}
    nb=0
    for r,s,t in product(rels,repeat=3):
        ends=forward(forward(forward({slots[0]},r),s),t)
        brute={z for x,y,z in product(slots,repeat=3)
               if (slots[0],x) in r and (x,y) in s and (y,z) in t}
        assert ends==brute
        if r and s and t and not ends:nb+=1
    assert nb>0
    print('PASS 4,096 three-stage transition tests. Ordered pair propagation agrees with full enumeration.',nb,'triples have nonempty individual relations and no full path from the specified start.')

def recurrence():
    # Check representative independence for deterministic partial updates
    # on a finite carrier. The definedness test includes failure. These
    # operations are logical alternatives, not a proposed Genesis update.
    X=(0,1,2); v=(0,0,1); none=None
    hist=Counter()
    for data in product((*X,none),repeat=3):
        output=[none if y is none else v[y] for y in data]
        whole=data[0] is not none and data[1] is not none
        partial=(data[0] is none)!=(data[1] is none)
        quotient=output[0]==output[1]
        assert quotient==((not partial) and (not whole or v[data[0]]==v[data[1]]))
        hist[partial,whole,quotient]+=1
        if quotient:
            for a,b in product(X,repeat=2):
                if v[a]!=v[b]:continue
                for _ in range(5):
                    assert (data[a] is none)==(data[b] is none)
                    if data[a] is none:break
                    a,b=data[a],data[b]
                    assert v[a]==v[b]
    assert sum(hist.values())==64 and hist[False,True,False]>0
    print('PASS 64 finite partial maps. Enabledness can agree while protected successor observations disagree.')

if __name__=='__main__':
    if not __debug__:raise ValueError('Run with assertions enabled')
    seam()
    relation_controls()
    pairs()
    recurrence()
    for name in ['frame175.py','common175.py','receipts175.py']:
        runpy.run_path(str(root/name),run_name='__main__')

