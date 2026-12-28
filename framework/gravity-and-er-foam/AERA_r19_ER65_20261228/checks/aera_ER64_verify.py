#!/usr/bin/env python3
"""aera ER64. Exact conditional tests. Python 3.9+ standard library.
No arguments: finite controls. --example: print synthetic input. --case FILE:
analyze two beads. --scan DIR: recheck the 39-file source package at DIR.
The scan makes no network requests and writes no files.

One bead record contains a centered vector of INDEPENDENT pre-R2 CONTENT
amounts (one per site, sum zero), a list of embedded core indices, and a
template of T4 densities times independently known RELATIVE cell sizes.
Unknown positive scale times template must be the original T4 amounts AND
the embedded amounts up to a supplied admissible permutation. This is a
hypothesis to test, NOT a consequence of Core5 or the knot invariant.
Each permutation lists the source index for each successive embedded slot.
Use integers or strings like '3/7'. This example class assumes nonnegative
contents. Specify 'common_scale': true only with an independent reason.
An optional 'known_scale' per bead is external evidence, never a fit.
'joint_total' is optional, and only used if a common scale is certified.
Unconstrained exterior inputs are allowed. The reported net supply is
what the reconstruction would REQUIRE, not verification of formation.

Sources: xApologies/MK-ULTRA commit 155a31e5c530ae09ab2a6542ff984a9f42981370.
See the companion note for assumptions, proof and chapter links.
"""
import argparse
import hashlib
import json
import re
from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path

def require(ok,why):
    if not ok:
        raise ValueError(why)

def exact(x):
    require(type(x) in (int,str,F), "integer or exact rational string required")
    return F(x)

def vec(xs):
    require(isinstance(xs,(list,tuple)) and xs,"empty vector or invalid type")
    return [exact(x) for x in xs]

def valid_ids(ids,n):
    return (isinstance(ids,(list,tuple)) and all(type(i) is int and 0<=i<n for i in ids)
            and len(set(ids))==len(ids))

def from_density(density,volumes):
    c,v=vec(density),vec(volumes)
    require(len(c)==len(v) and min(v)>0,"need matched positive volumes")
    return [a*b for a,b in zip(c,v)]

def gains(n,flows):
    result=[F(0)]*n
    for i,j,w in flows:
        require(valid_ids([i,j],n),"invalid directed edge")
        result[i]-=exact(w)
        result[j]+=exact(w)
    return result

def weighted_drift(volumes,flows):
    v=vec(volumes)
    return sum((v[j]-v[i])*exact(w) for i,j,w in flows)

def moving_core(amounts,flows,old,new):
    """Common carrier, all flows recorded. Return cut, reassignment, total change."""
    x=vec(amounts)
    require(valid_ids(old,len(x)) and valid_ids(new,len(x)),"invalid masks")
    flows=list(flows)
    y=[a+d for a,d in zip(x,gains(len(x),flows))]
    cut=sum((int(j in old)-int(i in old))*exact(w) for i,j,w in flows)
    swap=sum((int(i in new)-int(i in old))*w for i,w in enumerate(y))
    diff=sum(y[i] for i in new)-sum(x[i] for i in old)
    require(cut+swap==diff,"moving region calculation failed")
    return cut,swap,diff

def make_record(b):
    needed={'centered','core','template','permutations'}
    require(isinstance(b,dict) and needed<=set(b)<=needed|{'known_scale'},"bead fields")
    z=vec(b['centered'])
    require(sum(z)==0,"centered amounts must sum to zero")
    ids=b['core']
    d=vec(b['template'])
    k=len(d)
    require(min(d)>=0 and valid_ids(ids,len(z)) and len(ids)==k,"invalid core")
    u=[z[i] for i in ids]
    perms=b['permutations']
    require(isinstance(perms,list) and perms and all(valid_ids(p,k) and len(p)==k for p in perms),
            "explicit set of admitted bijections required")
    ok=list(perms)
    s=exact(b['known_scale']) if 'known_scale' in b else None
    if s is not None:
        require(s>0,"scale must be positive")
    if max(d)!=min(d):
        slope=(max(u)-min(u))/(max(d)-min(d))
        require(slope>0 and (s is None or s==slope),"inconsistent scale or constant readings")
        s=slope
    else:
        require(max(u)==min(u),"flat template with unequal core readings")
    if s is not None:
        ok=[p for p in perms if all(v-min(u)==s*(d[j]-min(d)) for j,v in zip(p,u))]
    require(ok,"no allowed matching of all sites")
    return dict(z=z,ids=ids,d=d,u=u,perms=ok,scale=s,n=len(z))

def finish(rec,s):
    n,d,z,u=rec['n'], rec['d'],rec['z'],rec['u']
    out={'allowed_matches':rec['perms'],'scale':s}
    if s is None and min(d)>0:
        out.update(status='uniform positive template; scale undetermined',
                   lower_bound_from_nonnegativity=(min(u)-min(z))/min(d))
        return out
    template_amounts=[s*t if s is not None else F(0) for t in d]
    mu=min(template_amounts)-min(u)
    c=[x+mu for x in z]
    require(min(c)>=0,"negative site content")
    for p in rec['perms']:
        require([template_amounts[j] for j in p]==[c[i] for i in rec['ids']],"transport mismatch")
    core=sum(template_amounts)
    out.update(status='conditional recovery',mean=mu,entry=c,bead_total=n*mu,
               original_core=core,embedded_core=core,shell_total=n*mu-core,
               net_exterior_supply_required=n*mu-core)
    return out

def analyze(obj):
    require(isinstance(obj,dict) and {'A','B','common_scale'}<=set(obj)
            <= {'A','B','common_scale','joint_total'} and type(obj['common_scale']) is bool,"pair fields")
    records={k:make_record(obj[k]) for k in ('A','B')}
    shared=obj['common_scale']
    require(shared or 'joint_total' not in obj, "this joint-total test requires a common scale")
    if shared:
        scales={b['scale'] for b in records.values() if b['scale'] is not None}
        if 'joint_total' in obj:
            denom=sum(b['n']*min(b['d']) for b in records.values())
            rhs=exact(obj['joint_total'])+sum(b['n']*min(b['u']) for b in records.values())
            if denom:
                require(rhs>0,"nonpositive joint scale")
                scales.add(rhs/denom)
            else:
                require(rhs==0,"joint total conflict")
        require(len(scales)<=1,"conflicting scales")
        if scales:
            for b in records.values():
                b['scale']=next(iter(scales))
    out={k:finish(r,r['scale']) for k,r in records.items()}
    if 'joint_total' in obj:
        require(sum(v['bead_total'] for v in out.values())==exact(obj['joint_total']),"total mismatch")
    return out

def example():
    def bead(z,d):
        return dict(centered=[-1]*3+[0]*6+z,core=[9,10,11],template=d,
                    permutations=[[0,1,2],[2,1,0]])
    return dict(A=bead([3,1,-1],[1,2,3]),B=bead([1,1,1],[2,2,2]),common_scale=True)

def scan(root):
    """Verify the pinned inventory. Only the exact listed paths are scanned."""
    pattern=re.compile(r'pre[_ -]exposure[_ -]reference',re.I)
    hits=[]
    for name,expected in FILES.items():
        f=root/name
        raw=f.read_bytes()
        require(hashlib.sha256(raw).hexdigest()==expected,"different source bytes for "+name)
        for i,line in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            hits.extend((name,i) for _ in pattern.finditer(line))
    print(len(FILES),"verified source files. Matches:",hits)
    require(hits==[('pipeline2_v0_4_phase4_completion.json',191)],"check snapshot")

def selftest():
    # Three-cell path. Every independent edge direction and integer volume triple.
    n=0
    for v in product(range(1,5),repeat=3):
        valid=True
        for f in product((-1,0,1),repeat=2):
            flows=[(0,1,f[0]),(1,2,f[1])]
            delta=gains(3,flows)
            change=sum(a*b for a,b in zip(v,delta))
            assert sum(delta)==0 and change==weighted_drift(v,flows)
            valid=valid and change==0
            n+=1
        assert valid==(len(set(v))==1)
    assert n==576
    assert sum(from_density([2,1],[1,2]))==4 and sum(from_density([1,2],[1,2]))==5
    print(n,"weighted conservation checks passed.")
    n=0
    masks=[[i for i,x in enumerate(mask) if x] for mask in product((0,1),repeat=3)]
    for old,new in product(masks,repeat=2):
        for f in product((-1,0,1),repeat=2):
            cut,swap,diff=moving_core([3,4,5],[(0,1,f[0]),(1,2,f[1])],old,new)
            assert cut+swap==diff
            n+=1
    assert n==576
    print(n,"moving boundary checks passed.")
    # Exhaust every ordered nonconstant three-cell template, reordering and scale below.
    n=0
    for d in product((0,1,2),repeat=3):
        if len(set(d))==1:
            continue
        for p in permutations(range(3)):
            for s in (F(1,2),F(2),F(5,3)):
                x=[s*d[i] for i in p]+[F(2),F(1)]
                z=[v-sum(x)/len(x) for v in x]
                rec=make_record(dict(centered=z,template=d,core=[0,1,2],
                                permutations=list(permutations(range(3)))))
                out=finish(rec,rec['scale'])
                assert out['scale']==s and out['entry']==x and p in out['allowed_matches']
                n+=1
    assert n==432
    print(n,"exact contrast and permutation checks passed.")
    ex=example()
    y=analyze(ex)
    assert y['A']['allowed_matches']==[[2,1,0]]
    for b in y.values():
        assert (b['original_core'],b['bead_total'],b['shell_total'])==(12,36,24)
    ex['common_scale']=False
    assert analyze(ex)['B']['scale'] is None
    ex['B']['known_scale']=3
    assert analyze(ex)['B']['bead_total']==60
    ex=example()
    ex['A']=ex['B']
    ex['joint_total']=72
    assert analyze(ex)['A']['scale']==2
    flat=make_record(dict(centered=[-1,1],template=[0],permutations=[[0]],core=[0]))
    assert finish(flat,None)['entry']==[0,2]
    ex=example()
    bad=[]
    for key,v in [('template',[1,'5/2',3]),('known_scale',3),('permutations',[[0,1,2]])]:
        bad.append(dict(ex,A=dict(ex['A'],**{key:v})))
    bad.append(dict(ex,joint_total=73))
    for a in bad:
        try:
            analyze(a)
        except ValueError:
            continue
        raise AssertionError("inconsistent record accepted")
    print("Paired, independent, flat, zero and inconsistency cases passed.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    opts=parser.add_mutually_exclusive_group()
    opts.add_argument('--scan',type=Path,metavar='DIR')
    opts.add_argument('--example',action='store_true')
    opts.add_argument('--case',type=Path,metavar='FILE')
    a=parser.parse_args()
    try:
        if a.example:
            print(json.dumps(example(),indent=2))
        elif a.case:
            print(json.dumps(analyze(json.loads(a.case.read_text(encoding='utf8'))),default=str,indent=2))
        elif a.scan:
            scan(a.scan)
        else:
            require(__debug__,"run self-tests without -O")
            selftest()
    except (OSError,ValueError,TypeError,ZeroDivisionError,KeyError) as exc:
        parser.error(str(exc))

# Source path under framework/astraeus-supporting-frameworks/collections/
# out-777e0c9677865f1dac79031eeeb0fbb5__f50b1f28f1a9
FILES = {
 "AUDIT_REPORT_PIPELINE2D_vs_PIPELINE2_R4_R6.md": "5f3e32dcf586f19efd8ec566d203409be4097ca163963298d94d4a1c8c1e7974",
 "CHIRALITY_IMBALANCE_PROPAGATION_PROTOCOL.md": "7cbe415f2f76b7e5760358cd243c29fe0f7d55873752c5aff881133c7b20ec3a",
 "manifest.json": "d2350ff0f2d62d260f77d31f7578d643a52e05ac35a1dbb0b08cd2b30bd58350",
 "manifests/PACKAGE_MANIFEST_FUNCTIONAL_AUDITED.json": "afa6b25dbaeb0b9b140bbf8c3cf1abe711adb49b5c65840b8e5719f445fcd71f",
 "manifests/PACKAGE_MANIFEST_INCREMENTAL_AUDITED.json": "e715d66c093afc21d6025d5a1e9e4462dd5bc065566bd57e717d93bd60fefd7c",
 "PACKAGE_MANIFEST_PHASE4_COMPLETE.json": "0c5f3b21503757625cb177ab6b64596c4ca827ab7a95f1cdbdd3eb836c8f4fbf",
 "PERTURBATION_EXCITATION_PROTOCOL.md": "108742d024326d90a487afa05951b6ece4998868b8e19f1c7706949e7b649442",
 "PHASE_4_CLOSURE_TEST_MATRIX.json": "d96b269f15d7c555e840b024d37de0deda757f515057b9ff164047a2126e837f",
 "PHASE_4_COMPLETION_AUDIT_PROTOCOL.md": "86239b584e59743416bec35a3ad95b14444df3c1ca9141b7339ef53874cedc57",
 "PHASE_4_COMPLETION_LOCK.md": "4cc4e86f3b4abb83e8372152af4520d73ba120123d77f1eb43a995ce22e2dd02",
 "PHASE_4_COMPLETION_ROADMAP.md": "ad93a351a8ce8a40fe5ae1245742d3158d27374b69d0ae00a472e652e45fab6b",
 "PHASE_4_DIAGNOSTIC_SUITE.md": "5c23d8850b856a6c705344c84e55b9734976b9bcc1ade373fd1368c3200f8ad9",
 "pipeline2_v0_3_phase3_completion_REFERENCE.json": "635d7cbb7a55562935fd5cb577063ea5c1b41bb2432abea66eef8f54f795f372",
 "pipeline2_v0_3_phase3_completion_spec_REFERENCE.md": "7a39e5ecaff85875817863901cb6ddc8dd3ef33850bdf7c972c176010625a102",
 "pipeline2_v0_3_phase3_test_sequence_REFERENCE.json": "056f79375d0233469f0dbb36f8c2f09f84c1534c316784b04d95dcf0ef144232",
 "pipeline2_v0_3_runner_notes_REFERENCE.txt": "e74e0418610bf0b507017fffb8f0301fd1a3d80c021aca972a88b9a6c7b23e61",
 "pipeline2_v0_4_phase4_completion.json": "7316f4d2aa2fa8cffaa8c3048fc2968044eaf8328cf38b8f482836b1c1d8b508",
 "pipeline2_v0_4_phase4_completion_spec.md": "07e7a8def9441c9872da72cb6d579334662a658a167ced293a6cefdb6fcc4ad7",
 "pipeline2_v0_4_phase4_test_sequence.json": "bd3780c066939fe698f4289732ade87a68a163d2c511ea71a716e14f4f814786",
 "pipeline2_v0_4_runner_notes.txt": "ea3f581c13aa4d9749a004b073f08014952bd92e56f43b0e6ad3db335a66fbe3",
 "pipeline2_v0_4_structural_delta_from_pipeline2c.md": "960d10d50db4e2ec1730cbc7551c0877dd3d0ad4b1e15e61c0abfb0622120995",
 "PIPELINE_2_INCREMENTAL_AUDIT_REPORT.md": "36100cde9e3b493d9e99ae1553692c4a43fcaaeb8bad58d686165eaface544c6",
 "PIPELINE_2_PHASE4_COMPLETION_BUILD_AUDIT.md": "7770ea9b7348be3b7268afbcce4f8a82eb67495346492f1bfeb4441da4c14da4",
 "PIPELINE_2_R0_R7_EXECUTION_PROTOCOL.md": "e519f5a0b9a407ef14b976c1e2403bf8f3c0d145e947abdc8565889c06244ef3",
 "r4_r5_r6_reference_pseudocode.py": "c9f7ae5e3322f9d14d49e0bbf7214b9c9324ee0f9b5bedebffae0842014f0d33",
 "R7_OSCILLATORY_PERSISTENCE_DOMAIN.md": "45fa448a3c6cad9156b7e6f5ae615a65d712bdd0b1be8a42cd57131a6aea5169",
 "R_Domains/R4_Corridor_Formation/R4_DOMAIN_SPEC.md": "59e73f1756838365ceb5e120335cbae7053b4f4fbf8928785e8a4f2c05c2b8d5",
 "R_Domains/R4_Corridor_Formation/R4_OPERATOR_MODEL.md": "a2fc14b5e7d2037296588afc64796448874865b3b7881668fddb60d3732f7832",
 "R_Domains/R4_R5_R6_Continuity_Handoff/DOMAIN_BOUNDARY_GUARDS.md": "09421f04e5125853c7281946734c27cb719596940ba4ee159a9db9c5db8cf7a8",
 "R_Domains/R4_R5_R6_Continuity_Handoff/R4_R5_R6_HANDOFF_PROTOCOL.md": "5775605e22712a835ead80808fba75c04a4cba4f1acb9bf493805c01c43ba34c",
 "R_Domains/R5_Ordered_Topology_Resolution/R5_COLLAPSE_CONSTRAINTS.md": "10c28fec5d81aa5056b1f258ecfdbceffb7652f5e8ec646c1842b1fa06cc8c0d",
 "R_Domains/R5_Ordered_Topology_Resolution/R5_DOMAIN_SPEC.md": "951436f8c5577bb13324353312e2fec9fdc1a791649ccacb584e0f0efe48533a",
 "R_Domains/R5_Ordered_Topology_Resolution/R5_ORDERED_TRANSFORMATION_MODEL.md": "0cfd6b3451ddfd7b1c719483a140e53554997e925a6ab567ca066f2e0e28ab97",
 "R_Domains/R6_Constrained_Survivability_Stabilization/R6_DOMAIN_SPEC.md": "bb61b9165fb78e10a184e237247952be36f8f0430b0f43ee1b76728552a6bb6c",
 "R_Domains/R6_Constrained_Survivability_Stabilization/R6_SURVIVABILITY_MODEL.md": "bc78bc2e32d615d921a9e949ec8bbfd0106dd6b818fc721c0fe089ce48788fd4",
 "README.txt": "7489a6d6ea4a8e05f8c506eaf355ffebe47f43c9be49b4d8445e7981b5dceab1",
 "RESONANCE_AND_STRESS_FREQUENCY_PROTOCOL.md": "4420909cffcf15cde90ba862e53479a4e91db68781aca73d14186d5b0b1be585",
 "SECOND_AUDIT_REPORT_CANONICAL.md": "f62da607f64dcdf93a870e1775feda08545ef937c0e2f19f6ab2d32be27c0c13",
 "tests/R4_R6_AUDIT_TEST_PLAN.md": "99ae9cf6ef0630d039a0c268651f3fd0c640f884d1f1e59d1ef25c2793d5a415"
}

if __name__=='__main__':
    main()
