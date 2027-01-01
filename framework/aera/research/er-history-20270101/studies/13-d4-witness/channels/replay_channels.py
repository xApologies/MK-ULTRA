"""Read the pinned sources, then replay only reviewed functions on diagnostic input arrays."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from typing import Dict,List
import ast,json,sys
import numpy as np
if not __debug__: raise RuntimeError('Enable assertions')
r=Path(sys.argv[1])
p='framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/'
a='framework/astraeus-supporting-frameworks/collections/'
b='framework/rainbow-road/collections/out-cfc476e2c56a5c1eae905802440d8112__55d8fc4dd638/MK43U_Blank_Manifold_Template_v0_1/manifest.json'
run=p+'RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
h=p+'SOURCE_INPUTS/hydrogen_v2_manifest.json'
policy=a+'out-777e0c9677865f1dac79031eeeb0fbb5__f50b1f28f1a9/pipeline2_v0_4_phase4_completion.json'
par=a+'out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
for path,digest in [(b,'28f82f9db5c91ed5592d67bc77aae7de6ce2ac57b8c07ab881e903976e305bea'),(run,'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'),(h,'7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0'),(policy,'7316f4d2aa2fa8cffaa8c3048fc2968044eaf8328cf38b8f482836b1c1d8b508'),(par,'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef')]:
    assert sha256((r/path).read_bytes()).hexdigest()==digest,path
load=lambda path:json.loads((r/path).read_bytes())
template=load(b)['channels']
channels=load(h)['channel_order']
assert len(template)==11 and template['10']=='ancestry / closure reference'
assert load(policy)['dimensional_contract']['manifold_shape_contract']['accepted_primary_shapes'][0]=='(11,32,32,32)'
assert len(channels)==len(set(channels))==13 and channels[10]=='closure_topology'
print('PASS pinned sources. Blank 10 = ancestry / closure reference. H-v2 10 = closure_topology. Pipeline 2 v0.4 declares 11.')
src=ast.parse((r/run).read_bytes())
fn={n.name:n for n in src.body if isinstance(n,ast.FunctionDef)}
def reads(lo,hi):
    nodes=[n for n in ast.walk(src) if isinstance(n,ast.Subscript) and getattr(n.value,'id',None)=='CH' and lo<=n.lineno<=hi]
    return {channels.index(n.slice.value) for n in nodes}
assert reads(175,421)=={0,1,3,5,6,10,11,12}
assert reads(175,532)=={0,1,2,3,5,6,10,11,12}
assert reads(387,408)=={12} and reads(409,421)=={10}
assert reads(1,9999)==reads(175,532)
print('PASS eight named source channels read through R2, nine across the traversal. Within R1 through the R2 field update, only source channel 12 read directly.')
names='normalize01 clip01 geomean_fields weighted_mean corr boundary_strength conservative_redistribute er_gain new_h new_env run_T run_R'.split()
shape=(2,1,1)
def pair(x,y):return np.asarray([x,y],dtype=np.float64).reshape(shape)
on=pair(1,1);off=pair(0,0);right=pair(0,1);left=pair(1,0)
data={s:on for s in channels}
data.update(occupancy_load_1e=pair(0,8),closure_topology=right,shell_occupancy_1s=right)
X,Y,Z=np.indices(shape)%2
env=dict(np=np,P1=load(par),SHAPE=shape,CHI=on,List=List,Dict=Dict,ER=np.ones((7,2,2,2,2,2)),PX=X,PY=Y,PZ=Z,CIDX=on.astype(np.int8))
exec(compile(ast.Module(body=[fn[n] for n in names],type_ignores=[]),'<pinned definitions>','exec'),env)
def controls(mask):
    env['CH']={channels[i]:data[channels[i]] for i in mask}
    states,mem,log,_=env['run_T']()
    rr,mm,ledger,ok,snap=env['run_R'](states,mem)
    return log+ledger,snap
full,reference=controls(range(13))
good=[]
for mask in combinations(range(13),11):
    try:
        log,snap=controls(mask)
    except KeyError as k:
        assert k.args[0] in data and channels.index(k.args[0]) not in mask
        continue
    assert log==full and all(np.array_equal(snap[t][k],v) for t,x in reference.items() for k,v in x.items())
    good.append(mask)
assert good==[m for m in combinations(range(13),11) if reads(175,532)<=set(m)]
assert len(good)==6 and tuple(range(11)) not in good
print('PASS 78 trials deleting two named fields. Six retain all ledger entries and R snapshots. Other 72 encounter missing fields, including naive truncation.')
def prepared(e,cl=right,shell=right,enabled=True):
    env['CH']=dict(data,environment_admissibility=e,closure_topology=cl)
    states=[dict(P=right,C=pair(0,x),closure=right,shell=shell,chi=on,label='AB'[k]) for k,x in enumerate([8,5])]
    out,_,log,_,snap=env['run_R'](states,env['new_env'](),pair_enabled=enabled)
    values={(q['cycle'],q['metric']):q['value'] for q in log}
    return out,values,snap
ref,val,snap=prepared(on)
for e,cl,enabled in [(off,right,True),(off,left,False),(on,left,True)]:
    out,v,s=prepared(e,cl,enabled=enabled)
    for cycle in range(1,4):
        assert np.array_equal(s[str(cycle)]['surface'],right)
        assert v[cycle,'closure_integrity_A_corr']*(1 if cl is right else -1)>0
    assert all(v[k]==val[k] for k in v if 'gross_exchange' in k[1] or 'inventory_change' in k[1])
    assert all(np.array_equal(x['C'],y['C']) for x,y in zip(ref,out))
assert val[1,'gross_exchange_A_to_B_fraction']==0.12
assert prepared(on,shell=left)[1][1,'gross_exchange_A_to_B_fraction']==0
print('PASS fixed prepared data. All-zero and all-one environment input give the same first 3 R2 exchanges. Changing reference closure flips correlation with no flux change. Moving the shell turns that exchange off.')
