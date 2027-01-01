"""Optional local replay. Use python3 -I -B replay_runner.py /path/to/MK-ULTRA with NumPy."""
from pathlib import Path
from hashlib import sha256
import ast, csv, json, sys
from typing import Dict, List
from fractions import Fraction as F
import numpy as np
if not __debug__: raise RuntimeError("Assertions must be enabled.")
base=Path(sys.argv[1])
prefix='framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/'
runner=prefix+'RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
inp='framework/astraeus-supporting-frameworks/collections/out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
log=prefix+'LEDGER/R0_R7_three_cycle_metrics.csv'
for path,digest in [(runner,'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'),(inp,'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef'),(log,'89937445406eeec3a7988f2a2a93106d64a172c918ec78f46b64cfb9fefff8de')]:
    assert sha256((base/path).read_bytes()).hexdigest()==digest,path
t=ast.parse((base/runner).read_bytes())
fn={n.name:n for n in t.body if isinstance(n,ast.FunctionDef)}
names=['normalize01','clip01','geomean_fields','weighted_mean','corr','boundary_strength','new_env','run_R']
# Static checks refer to the exact reviewed source, without executing any top-level runner statements.
loop=next(n for n in fn['run_R'].body if isinstance(n,ast.For))
writes=sorted((n.lineno,ast.unparse(n)) for n in ast.walk(loop) if isinstance(n,ast.Subscript) and isinstance(n.ctx,ast.Store) and getattr(n.value,'id',None) in ('A','B'))
assert writes==[(407,"A['C']"),(408,"B['C']")]
terms={}
for n in sorted(ast.walk(loop),key=lambda a:getattr(a,'lineno',0)):
    if not isinstance(n,ast.Assign) or len(n.targets)!=1 or not isinstance(n.targets[0],ast.Name) or not 388<=n.lineno<=406: continue
    inputs=set()
    for a in ast.walk(n.value):
        if isinstance(a,ast.Name):inputs.update(terms.get(a.id,()))
        if isinstance(a,ast.Subscript) and getattr(a.value,'id',None) in ('A','B','env','CH','P1'):
            inputs.add(ast.unparse(a))
    terms[n.targets[0].id]=inputs
surface={"A['P']","B['P']","A['shell']","B['shell']","CH['environment_admissibility']"}
assert terms['surface']==surface
assert terms['F_AB']==surface|{"P1['regions']","A['C']"}
assert terms['F_BA']==surface|{"P1['regions']","B['C']"}
assert not any(isinstance(n,ast.Subscript) and getattr(n.value,'id',None)=='env' and n.lineno<=408 for n in ast.walk(loop))
assert not any(isinstance(n,ast.Subscript) and isinstance(n.slice,ast.Constant) and n.slice.value in ('label','phase','history') for n in ast.walk(loop))
print('PASS pinned runner, inputs and ledger. R1 surface and R2 flux dependencies, only A.C and B.C updated on the two manifolds.')
with (base/log).open(newline='') as fp:
    rows={(int(x['cycle']),x['metric']):F(x['value']) for x in csv.DictReader(fp)}
for i in [1,2,3]:
    assert rows[i,'gross_exchange_A_to_B_fraction']==rows[i,'gross_exchange_B_to_A_fraction']==F('0.03953317524712755')
    assert rows[i,'net_inventory_change_A_fraction']==rows[i,'net_inventory_change_B_fraction']==0
assert len({rows[i,'environment_corridor_memory_mean'] for i in [1,2,3]})==3
print('PASS archived observations. Three distinct final corridor-memory means with identical bidirectional gross amounts and zero net changes.')
# Two-channel algebraic controls. Only the supplied exposure and untouched helper formulas enter the model.
pipeline=json.loads((base/inp).read_bytes())
assert F(str(pipeline['regions']['T6']['environmental_effects']['coupling_interface_exposure']))==F(3,25)
def pair(x,y):return np.array([x,y],dtype=np.float64).reshape(2,1,1)
off=pair(0,0);on=pair(1,1);right=pair(0,1);left=pair(1,0)
channels={s:on for s in ('pair_closure_topology_H2','environment_admissibility','redistribution_resistance','open_shell_vacancy_1s1')}
channels.update(occupancy_load_1e=pair(0,8),closure_topology=right)
ns=dict(np=np,P1=pipeline,CH=channels,SHAPE=on.shape,CHI=on,List=List,Dict=Dict)
exec(compile(ast.Module(body=[fn[n] for n in names],type_ignores=[]),str(base/runner),'exec'),ns)
def trial(memory=off,enabled=True,change=False,shell=right,stocks=(8,5)):
    states=[dict(P=right,C=pair(0,x),closure=right,shell=shell,chi=on,label=('X' if change else 'H')+str(i)) for i,x in enumerate(stocks)]
    # Optional fields are unrecognized probes, not native inputs.
    if change:
        for s in states:s.update(phase=left,history=('M','W'),shares=(12,22,32))
    env={k:memory.copy() for k in ns['new_env']()}
    states2,env2,ledger,edge,snap=ns['run_R'](states,env,3,enabled,True)
    v={(x['cycle'],x['metric']):x['value'] for x in ledger}
    return states2,v,edge,snap
a,u,ok,sn=trial()
assert ok
for i in [1,2,3]: assert np.array_equal(sn[str(i)]['surface'],right)
for memory,enabled,change in [(left,True,False),(off,False,False),(off,True,True)]:
    b,v,active,ss=trial(memory,enabled,change)
    assert all(np.array_equal(x['C'],y['C']) for x,y in zip(a,b))
    assert all(v[key]==u[key] for key in u if 'exchange' in key[1] or 'inventory' in key[1])
    if change:assert v==u
    if not enabled:
        assert not active and all(v[i,'ancestry_identity_A_preserved']==v[i,'ancestry_identity_B_preserved']==1 for i in [1,2,3])
    if memory is left:assert u[1,'corridor_candidate_mean']!=v[1,'corridor_candidate_mean']
z,v,_,_=trial(shell=left)
assert np.array_equal(z[0]['C'],pair(0,8)) and np.array_equal(z[1]['C'],pair(0,5))
assert u[1,'gross_exchange_A_to_B_fraction']==0.12 and v[1,'gross_exchange_A_to_B_fraction']==0
print('PASS three-cycle controls. Changing environment memory changed R4, disabling pair selection changed survival, and metadata probes left the entire ledger unchanged. All three preserved R2 fluxes.')
print('PASS positive control. Swapping shell support changed the first R2 gross fraction from 3/25 to zero with fixed input stocks.')
b,v,active,ss=trial(stocks=(5,8))
assert active==ok
assert all(np.array_equal(x['C'],y['C']) for x,y in zip(a,reversed(b)))
assert all(np.array_equal(ss[i][j],sn[i][j]) for i in ss for j in ss[i])
assert all(u[key]==v[key] for key in u if 'exchange' not in key[1] and 'inventory' not in key[1])
for i in [1,2,3]:
    assert u[i,'gross_exchange_A_to_B_fraction']==v[i,'gross_exchange_B_to_A_fraction']
    assert u[i,'gross_exchange_B_to_A_fraction']==v[i,'gross_exchange_A_to_B_fraction']
    assert u[i,'gross_exchange_A_to_B_fraction']>u[i,'gross_exchange_B_to_A_fraction']
print('PASS opposite net transfers retained identical R3–R7 ledger metrics, corridor choices and all saved spatial snapshots.')
