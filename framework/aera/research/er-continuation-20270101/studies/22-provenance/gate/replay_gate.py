"""Replay isolated pinned source functions only. Pass checkout root as the argument."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import ast, json, sys
from typing import Dict, List
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(sys.argv[1])
source=root/'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
sup=root/'framework/astraeus-supporting-frameworks/collections'
params=sup/'out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
extension=sup/'out-1a0dc5060b215fc1bbe757942981d320__ebf64b1bb2ae/ASTRAEUS_DM_WIND_TUNNEL_E043_MULTI_HISTORY_HYDROGEN_Q_FIBER/RUN_T_WITH_INHERITED_ENV_EXTENSION.py'
assert sha256(source.read_bytes()).hexdigest()=='639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'
assert sha256(params.read_bytes()).hexdigest()=='bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef'
assert sha256(extension.read_bytes()).hexdigest()=='068bccb1ca076b1384896c538a521b28d440893b04b4a3da0ac1a2e110fb8250'
pipeline=json.loads(params.read_bytes())
fn={n.name:n for f in (source,extension) for n in ast.parse(f.read_bytes()).body if isinstance(n,ast.FunctionDef)}
names='normalize01 clip01 geomean_fields weighted_mean corr boundary_strength conservative_redistribute er_gain new_h new_env run_T run_R run_T_with_env'.split()
def body(name):
    return [ast.dump(n) for n in fn[name].body]
a,b=body('run_T'),body('run_T_with_env')
assert len(a)==len(b) and [i for i in range(len(a)) if a[i]!=b[i]]==[1]
def col(*values):
    return np.array(values,dtype=np.float64).reshape(3,1,1)
off,one,mask=col(0,0,0),col(1,1,1),col(1,1,0)
channels={k:one for k in ['environment_admissibility','redistribution_resistance','open_shell_vacancy_1s1','pair_closure_topology_H2','core_persistence_protium','chirality_abs_admissibility']}
channels.update(closure_topology=mask,occupancy_load_1e=col(5,8,5),shell_occupancy_1s=mask)
X,Y,Z=np.indices(one.shape)%2
ns=dict(np=np,List=List,Dict=Dict,CH=channels,CHI=one,SHAPE=one.shape,P1=pipeline,PX=X,PY=Y,PZ=Z,CIDX=one.astype(np.int8),ER=np.ones((7,2,2,2,2,2)))
exec(compile(ast.Module(body=[fn[n] for n in names],type_ignores=[]),'<pinned definitions>','exec'),ns)
low=(8,5,5,8,5,5)
high=(5,8,8,5,5,5)
merged=(8,5,8,5,5,5)
def run(C,enable,cycles=1,env=None):
    x,y=col(C[1],C[4],C[0]),col(C[2],C[5],C[3])
    assert x.sum()==y.sum()==18
    st=[dict(P=off,C=z,shell=mask,closure=mask,chi=one,label=label) for z,label in [(x,'A'),(y,'B')]]
    return ns['run_R'](st,ns['new_env']() if env is None else env,cycles=cycles,pair_enabled=enable)
def trial(env):
    ts,te,_,trace=ns['run_T_with_env'](initial_env=env)
    rs,re,log,ok,snap=ns['run_R'](ts,te,cycles=1)
    return ts,trace,rs,log,snap['1']['surface']
def metrics(out):
    return {(m['metric'],m['cycle']): m['value'] for m in out[2] if m['stage'] in ('R1','R2')}
def gross(v):
    ab,ba=[m['value'] for m in v[3] if 'gross_exchange_' in m['metric']]
    assert ab==ba>0
    assert np.array_equal(v[2][0]['C'],v[2][1]['C'])
    return ab
eps=256*np.finfo(float).eps
def close(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=eps)
def test_return(L,H):
    l,h=trial(L),trial(H)
    close(l[1]['T4']['P'],h[1]['T4']['P'])
    for z in (l,h):
        assert 0==z[-1].item(0)<z[-1].item(2)<z[-1].item(1)==1
        for stage in ['T5','T6']:
            assert (z[1][stage]['shell']>0).all()
    assert l[-1].item(2)-h[-1].item(2)>eps and gross(l)-gross(h)>eps
    return l,h
for m in (low,high,merged):
    aa,bb=run(m,True,cycles=3),run(m,False,cycles=3)
    assert aa[3] and not bb[3] and metrics(aa)==metrics(bb)
    for case in (aa,bb):
        for i in (1,2,3):
            assert metrics(case)['gross_exchange_A_to_B_fraction',i]>0
            assert metrics(case)['gross_exchange_B_to_A_fraction',i]>0
            assert next(k['value'] for k in case[2] if k['metric']=='selected_pair_corridor' and k['cycle']==i)==case[3]
            assert next(k['value'] for k in case[2] if k['metric']=='stable_pair_edge' and k['cycle']==i)==case[3]
    for x,y in zip(aa[0],bb[0]):close(x['C'],y['C'])
print('PASS pinned H2. Three initial pairs, three cycles each. Opposite selection and survival, identical R1 and R2. Both directions transfer even after rejection.')
a,b=run(low,True)[1],run(low,False)[1]
for key in ('chi','adj_memory'):close(a[key],b[key])
l,h=test_return(a,b)
for i,j in ((a,b),(b,a)):
    close(trial(dict(i,corridor_memory=j['corridor_memory']))[-1],trial(j)[-1])
print('PASS enabled vs disabled on initial low prefix. Fresh E043 with pair enabled on both sides. Exchanging only corridor memory exchanges the R1 result.')
for n in range(1,13):
    lo,hi=[run(merged,True,n,env=run(m,True)[1]) for m in (low,high)]
    assert metrics(lo)==metrics(hi) and lo[3] and hi[3]
    l,h=test_return(lo[1],hi[1])
    for z in (l,h):
        trace=z[1]
        t=trace['T2']['C'].ravel()
        assert abs(t[0]-t[1])<abs(t[1]-t[2])
        p,q,y=trace['T3']['env_corridor_memory'].ravel()
        assert y==0 and F(1,2)<q<=p<1
        close(ns['normalize01'](col(0,F(1,2),1)+trace['T3']['env_corridor_memory']),col(0,1,(1-p)/(q+F(1,2)-p)))
        # Recover the exact stencil coefficients of this source evaluation.
        def stencil(k,j):
            name='shell_mobility_strength' if k==5 else 'shell_circulation_strength'
            scale=pipeline['regions']['T'+str(k)]['environmental_effects'][name]
            m=trace['T'+str(k-1)]['env_adj_memory'].ravel()
            return scale/6*(1+(m[j]+m[j+1])/20)
        a,b,c=stencil(5,1),stencil(6,0),stencil(6,1)
        assert 0<min(a,b,c)<=max(a,b,c)<F(1,3)
        close(trace['T6']['shell'],col(1-a*b,1-a+a*b-c*(1-2*a),a+c*(1-2*a)))
    def difference(k):
        return (l[1][k]['env_adj_memory']-h[1][k]['env_adj_memory']).ravel()
    for tag in ('T4','T5'):
        x,y,z=difference(tag)
        close(x,0)
        assert y>0 and z<0
    assert -z/y<(1-3*a)/(1-2*a)
    diff=(l[1]['T6']['shell']-h[1]['T6']['shell']).ravel()
    assert diff[0]<0 and diff[1]<0 and diff[2]>0
print('PASS matched low vs high prefixes after each of 1 through 12 equal R cycles. Every E043 restart satisfies the sufficient shell inequality, raising right-slot R1 and gross R2 for low. Twin net stays zero.')
print('Fresh preparations were supplied to the reconstructed E043 extension. No actual ER activation or automatic re-entry is inferred.')
