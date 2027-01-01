"""Pinned three-cell control only. Run with python -I -B replay_h2.py /path/to/MK-ULTRA."""
from pathlib import Path
from hashlib import sha256
import ast, json, sys
from fractions import Fraction as F
from typing import Dict, List
import numpy as np

if not __debug__: raise RuntimeError("Enable assertions")
root = Path(sys.argv[1])
source = root/'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
params = root/'framework/astraeus-supporting-frameworks/collections/out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
assert sha256(source.read_bytes()).hexdigest()=='639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'
assert sha256(params.read_bytes()).hexdigest()=='bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef'
pipeline=json.loads(params.read_bytes())
assert pipeline['regions']['T6']['environmental_effects']['coupling_interface_exposure']==0.12
assert pipeline['regions']['T3']['environmental_effects']['corridor_memory']==0.11
# Compile only the reviewed function definitions. No import of the top-level traversal.
fn={n.name:n for n in ast.parse(source.read_bytes()).body if isinstance(n,ast.FunctionDef)}
names='normalize01 clip01 geomean_fields weighted_mean corr boundary_strength new_env run_R'.split()
def col(*values): return np.array(values,dtype=np.float64).reshape(3,1,1)
off,one,mask=col(0,0,0),col(1,1,1),col(1,1,0)
channels={k:one for k in ['environment_admissibility','redistribution_resistance','open_shell_vacancy_1s1','pair_closure_topology_H2']}
# Occupancy only normalizes ledger totals. Both inputs to each diagnostic sum to 18.
channels.update(closure_topology=mask,occupancy_load_1e=col(5,8,5))
ns=dict(np=np,List=List,Dict=Dict,CH=channels,CHI=one,SHAPE=one.shape,P1=pipeline)
exec(compile(ast.Module(body=[fn[n] for n in names],type_ignores=[]),str(source),'exec'),ns)

def control(C,env=None,reverse=False,cycles=1):
    if env is None:env=ns['new_env']()
    x,y=col(C[1],C[4],C[0]),col(C[2],C[5],C[3])
    if reverse:x,y=y,x
    assert x.sum()==y.sum()==18
    states=[dict(P=off,C=z,shell=mask,closure=mask,chi=one,label=label) for z,label in [(x,'A'),(y,'B')]]
    states_out,mem,ledger,survived,snap=ns['run_R'](states,env,cycles=cycles)
    L={r['metric']:r['value'] for r in ledger}
    assert survived and np.array_equal(snap['1']['surface'],mask)
    if cycles>1: return states_out,mem,ledger,snap
    return states_out,mem,L,snap['1']['candidate']

def close(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=16*np.finfo(np.float64).eps)

def slot2(result):
    return result[-1].item(1)

print('PASS pinned reconstructed H2 and pipeline. Surfaces (1,1,0) in all tests.')
low=(8,5,5,8,5,5)
high=(5,8,8,5,5,5)
merged=(8,5,8,5,5,5)
u,v=control(low),control(high)
for branch,exchange,gross,k in [(u,col(1,1,0),F(1,15),F(1)),(v,col(1,F(5,8),0),F(13,150),F(51,56))]:
    states_out,mem,L,candidate=branch
    for direction in ['A_to_B','B_to_A']:
        close(L['gross_exchange_'+direction+'_fraction'],float(gross))
    for label in ['A','B']: close(L['net_inventory_change_'+label+'_fraction'],0.)
    close(states_out[0]['C'],states_out[1]['C'])
    close(candidate,col(1,k,0))
    close(mem['adj_memory'],0.09*exchange)
    close(mem['corridor_memory'],0.9*(0.67*0.11*mask+0.33*candidate))
    close(mem['persistent_memory'],0.9*0.33*candidate)
print('PASS prefix controls. Gross fractions per direction 1/15 vs 13/150. Zero net. R4 second slot 1 vs 51/56.')
print('PASS R7 second-slot adjacency contrast 27/800. Both selected and survived.')
# A matched later input is supplied to each run. Only the inherited environment differs.
z=F(9,10)**2*F(1,10)+F(1,10)+F(89,100)*F(9,10)*(F(67,100)*F(11,100)+F(33,100))+F(11,100)
gap=(F(9,10)*F(27,800)+F(89,100)*F(297,11200))/(2*z)
for reverse in (False,True):
    a,b=(control(merged,j[1],reverse) for j in (u,v))
    for key in a[2]:
        if 'exchange' in key or 'inventory' in key: close(a[2][key],b[2][key])
    close(slot2(a)-slot2(b),float(gap))
    for out1,out2 in zip(a[0],b[0]):close(out1['C'],out2['C'])
    swapped=control(merged,{**u[1],'chi':v[1]['chi'],'persistent_memory':v[1]['persistent_memory']},reverse)
    close(swapped[-1],a[-1])
print('PASS matched third-prefix inputs and both pair orders. Same R2, R4 second-slot difference',gap)
# One matched entry per branch. The original function performs every later cycle.
outL,outH=(control(merged,j[1],cycles=12) for j in (u,v))
for s,t in zip(outL[0],outH[0]):close(s['C'],t['C'])
for s,t in zip(outL[2],outH[2]):
    if s['stage'] in ('R1','R2'):close(s['value'],t['value'])
    if s['metric']=='stable_pair_edge':assert s['value']==t['value']==1
first_M,first_L=F(9,100),F(9,10)*(F(67,100)*F(11,100)+F(33,100))
d,l=F(27,800),F(297,11200)
for k in range(12):
    a,b=outL[3][str(k+1)],outH[3][str(k+1)]
    close(a['surface'],mask)
    close(b['surface'],mask)
    denom=F(9,10)*first_M+F(1,10)+F(89,100)*first_L+F(11,100)
    diff=(F(9,10)*d+F(89,100)*l)/(2*denom)
    close(a['candidate']-b['candidate'],col(0,diff,0))
    assert a['candidate'].item(1)>b['candidate'].item(1)
    first_M=F(81,100)*first_M+F(9,100)
    first_L=F(9,10)*(F(67,100)*(F(89,100)*first_L+F(11,100))+F(33,100))
    d=F(81,100)*d
    l=F(9,10)*(F(67,100)*F(89,100)*l+F(33,100)*diff)
    close(a['env_corridor']-b['env_corridor'],col(0,l,0))
close(outL[1]['adj_memory']-outH[1]['adj_memory'],col(0,d,0))
print('PASS 12 consecutive matched cycles in the original routine. All equal R1 and R2, distinct R4 and identical binary survival.')
print('This tests a supplied embedding and timing only. No native order read, LinkAct or D2 correspondence is assumed.')
