"""Isolated MK-ULTRA source controls. Python 3, NumPy, and the four pinned files."""
from pathlib import Path
from hashlib import sha256
import ast, json, sys
from typing import Dict, List
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
base=Path(sys.argv[1])
here=Path(__file__).resolve().parent
root='framework/astraeus-supporting-frameworks/collections/'
runner='framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
inp=root+'out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
e43=root+'out-1a0dc5060b215fc1bbe757942981d320__ebf64b1bb2ae/ASTRAEUS_DM_WIND_TUNNEL_E043_MULTI_HISTORY_HYDROGEN_Q_FIBER/RUN_T_WITH_INHERITED_ENV_EXTENSION.py'
e50=root+'out-78e5d92931dc53db9ba6fb27398cd91c__8e66e9f33cc7/ASTRAEUS_DM_WIND_TUNNEL_E050_LOCAL_CORRIDOR_STRESS_COMPOSITION/RUN_R_WITH_LOCAL_CORRIDOR_STRESS.py'
for path,signature in [(runner,'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'),(inp,'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef'),(e43,'068bccb1ca076b1384896c538a521b28d440893b04b4a3da0ac1a2e110fb8250'),(e50,'0f95d65e1a19011aca518f4568f2733882202e3d952d52bbc9072bd97a154c46')]:
    assert sha256((base/path).read_bytes()).hexdigest()==signature,path
fn={n.name:n for path in [runner,e43,e50] for n in ast.parse((base/path).read_bytes()).body if isinstance(n,ast.FunctionDef)}
# Verify the two extensions against the reviewed AST. Ignore comments and line numbers.
def body(name):return [ast.dump(n) for n in fn[name].body]
a,b=body('run_T'),body('run_T_with_env')
assert len(a)==len(b) and [i for i in range(len(a)) if a[i]!=b[i]]==[1]
a,b=body('run_R'),body('run_R_with_corridor_stress')
assert len(a)==len(b) and [i for i in range(len(a)) if a[i]!=b[i]]==[7]
def cycle(name):
    return [ast.dump(n) for n in fn[name].body[7].body if n.lineno!=68]
assert cycle('run_R')==cycle('run_R_with_corridor_stress')
print('PASS original H2 and both extensions pinned. E043 changes environment intake, E050 inserts only a post-R1/R2 corridor stress.')
# A six-cell open strip is an algebraic control. It is not a periodic Helicon carrier.
shape=(6,1,1)
def col(seq):return np.array(seq,dtype=np.float64).reshape(shape)
one=np.ones(shape);zero=np.zeros(shape)
pulse=col([1,0,0,0,0,0])
chi=col([1,-1,1,-1,1,-1])
ch={k:one for k in ['environment_admissibility','redistribution_resistance','core_persistence_protium','open_shell_vacancy_1s1','chirality_abs_admissibility','pair_closure_topology_H2']}
ch.update(occupancy_load_1e=col([1,0,1,0,0,1]),closure_topology=col([1,1,0,1,1,1]),shell_occupancy_1s=col([0,1,0,0,1,0]))
X,Y,Z=np.indices(shape)%2
ns=dict(np=np,List=List,Dict=Dict,CH=ch,CHI=chi,P1=json.loads((base/inp).read_bytes()),PX=X,PY=Y,PZ=Z,CIDX=(chi>=0).astype(np.int8),SHAPE=shape,ER=np.ones((7,2,2,2,2,2)))
names='normalize01 clip01 geomean_fields weighted_mean corr boundary_strength conservative_redistribute er_gain new_h new_env run_T run_R run_T_with_env run_R_with_corridor_stress'.split()
exec(compile(ast.Module(body=[fn[n] for n in names],type_ignores=[]),'<verified helper definitions>','exec'),ns)
def trial(env=None):
    ts,te,_,trace=ns['run_T']() if env is None else ns['run_T_with_env'](initial_env=env)
    assert all(np.array_equal(ts[0][k],ts[1][k]) for k in ['P','C','shell','closure','chi'])
    rs,re,log,ok,snap=ns['run_R'](ts,te)
    f=[e['value'] for e in log if 'gross_exchange' in e['metric']]
    assert len(set(f))==1 and len(f)==6
    assert np.array_equal(rs[0]['C'],rs[1]['C'])
    return dict(ts=ts,te=te,trace=trace,re=re,log=log,s=snap['1']['surface'],f=f[0],snap=snap)
def probe(k,field):
    env=ns['new_env']()
    env[k]=field
    return trial(env)
def gap(a,b):return np.max(np.abs(a-b))
ref=trial()
def metrics(log,stage):
    return {(e['cycle'],e['metric']):e['value'] for e in log if e['stage']==stage}
assert np.array_equal(trial(ns['new_env']())['s'],ref['s'])
for key in ['chi','adj_memory','corridor_memory','persistent_memory']:
    a=probe(key,pulse)
    assert np.array_equal(a['ts'][0]['P'],ref['ts'][0]['P'])
    d=gap(ref['s'],a['s'])
    assert (d>0)==(key!='persistent_memory')
    assert (abs(a['f']-ref['f'])>0)==(key!='persistent_memory')
    if d>0:assert gap(a['trace']['T5']['shell'],ref['trace']['T5']['shell'])>0
    print('PASS E043',key,'pulse. Surface max change %.8g. Gross fraction change %.8g.'%(d,a['f']-ref['f']))
flat=probe('corridor_memory',one)
assert np.array_equal(flat['s'],ref['s'])
base2=trial(ref['re'])
assert np.array_equal(trial(flat['re'])['s'],base2['s'])
print('PASS uniform corridor shift disappeared from both prepared surfaces.')
def permute(k,op):
    states=[s.copy() for s in ref['ts']]
    states[1][k]=op(states[1][k])
    out=ns['run_R'](states,ref['te'])
    assert gap(out[4]['1']['surface'],ref['s'])<np.finfo(float).eps*shape[0]*shape[0]
    x,y=metrics(out[2],'R2'),metrics(ref['log'],'R2')
    for t in x:assert abs(x[t]-y[t])<np.finfo(float).eps*shape[0]*shape[0]
    return out
per=permute('P',lambda z:1-z)
sgn=permute('chi',lambda z:-z)
assert not sgn[3] and metrics(ref['log'],'R5')[1,'selected_pair_corridor']==1
assert metrics(sgn[2],'R5')[1,'selected_pair_corridor']==0
print('PASS reflecting one prepared persistence field preserved R1. Flipping one chirality field preserved surface and R2, changed R5 selection.')
# Reuse the exact historical R7 scaling factor. It preserves rays by definition.
scaled=trial({k:0.90*a for k,a in ref['re'].items()})
assert gap(scaled['s'],base2['s'])>0 and scaled['f']!=base2['f']
print('PASS re-entry of returned environment and its R7-scaled copy. Surface max change %.8g.'%gap(scaled['s'],base2['s']))
# E050 bounded stress control. Suppress all candidates only during the first R4.
_,re,log,_,snap=ns['run_R_with_corridor_stress'](ref['ts'],ref['te'],stress_mask=one,stress_amplitude=1)
assert all(np.array_equal(snap[str(n)]['surface'],ref['s']) for n in [1,2,3])
assert metrics(log,'R2')==metrics(ref['log'],'R2')
assert gap(snap['1']['candidate'],ref['snap']['1']['candidate'])>0
next_pass=trial(re)
assert gap(next_pass['s'],base2['s'])>0 and next_pass['f']!=base2['f']
print('PASS E050 stress. Same R1/R2 in three cycles. Surface max change %.8g only on fresh E043 re-entry.'%gap(next_pass['s'],base2['s']))
print('PASS every twin preparation and inherited-environment probe above retained equal directed gross transfers, hence zero net.')
# Compare the four-cell algebra with the original T stages and R1 read.
shape=(4,1,1)
one=np.ones(shape)
pulse=col([1,0,0,0])
ch={k:one for k in ch}
ch['shell_occupancy_1s']=pulse
X,Y,Z=np.indices(shape)%2
ns.update(CH=ch,CHI=one,PX=X,PY=Y,PZ=Z,SHAPE=shape,CIDX=one.astype(np.int8))
from fractions import Fraction as F
from contextlib import redirect_stdout
import runpy,io
with redirect_stdout(io.StringIO()):
    calc=runpy.run_path(str(here/'check_surface.py'))['calc']
out=[]
for u in (F(9,10),F(1)):
    v=probe('adj_memory',float(u)*pulse)
    exact=col(list(map(float,calc(u))))
    assert gap(v['ts'][0]['shell'],exact)<shape[0]*np.finfo(float).eps
    assert gap(v['trace']['T3']['env_corridor_memory'],0.11*pulse)<shape[0]*np.finfo(float).eps
    out.append(v)
assert (out[1]['s'][1:3]>out[0]['s'][1:3]).all() and out[1]['f']>out[0]['f']
print('PASS two four-cell original-source replays match both exact shell vectors. The full retained input raises both interior R1 values and gross transfer.')
