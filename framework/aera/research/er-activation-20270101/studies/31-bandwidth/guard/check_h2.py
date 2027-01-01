"""Test the archived H2 implementation on supplied six-site histories. No rate law.""" 
import sys,io,runpy,contextlib,ast,hashlib,json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
if not __debug__: raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):g=runpy.run_path(str(root/'language/check_language.py'))
W=g['W']
kx=F(3,25);m=F(11,100)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def probe(stock):
    J=H=[F(0)]*6
    out=[]
    for c in stock:
        G=[c[i]+c[(i+1)%6] for i in range(6)]
        J=[(81*j+10*F(x,max(G)))/100 for j,x in zip(J,G)]
        V=[(11+89*h)/100 for h in H]
        Z=[j+v for j,v in zip(J,V)]
        M=max(Z)
        K=[(1+z/M)/2 for z in Z]
        H=[(603*v+297*k)/1000 for v,k in zip(V,K)]
        score=sum(x*x for x in K)/sum(K)
        assert score<1
        out.append((K[5],H[5],score))
    return out
samples={s:probe(s) for s in set(tuple(h[1]) for h in W.values())}
def look(w):return samples[tuple(W[w][1])]
for t in (6,11,12):
    dist=Counter()
    for mid in g['middles']:
        a=look('14'+mid+'03')[t-1]
        b=look('41'+mid+'03')[t-1]
        assert a[1]>b[1]
        dist[(a[2]>b[2])-(a[2]<b[2])]+=1
    assert dist=={1:18,-1:18}
    print('PASS 36 grouped opening comparisons at mark',t,'weighted candidate score by sign',dict(dist),flush=True)
assert len(samples)==196
print('PASS',len(samples),'distinct supplied stock histories among all 400 orders.')
if len(sys.argv)>1:
    from typing import Dict, List
    import numpy as np
    repo = Path(sys.argv[1])
    h2 = repo/'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
    parms = repo/'framework/astraeus-supporting-frameworks/collections/out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
    assert sha(h2)=='639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'
    assert sha(parms)=='bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef'
    names='normalize01 clip01 geomean_fields weighted_mean corr boundary_strength new_env run_R'.split()
    defs=[n for n in ast.parse(h2.read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert sorted(n.name for n in defs)==sorted(names)
    code=compile(ast.Module(body=defs,type_ignores=[]),'<archived H2 functions>','exec')
    def col(v):
        return np.array(v,dtype=float).reshape(-1,1,1)
    mask=col([1]*6+[0])
    one=np.ones_like(mask)
    off=np.zeros_like(mask)
    fields={k:one for k in ('environment_admissibility','redistribution_resistance','open_shell_vacancy_1s1','pair_closure_topology_H2')}
    fields.update(closure_topology=mask,occupancy_load_1e=col([5,8,5,5,8,5,0]))
    ns=dict(np=np,List=List,Dict=Dict,CH=fields,SHAPE=one.shape,CHI=one,P1=json.loads(parms.read_bytes()))
    exec(code,ns)
    reg=ns['P1']['regions']
    assert reg['T6']['environmental_effects']['coupling_interface_exposure']==float(kx)
    assert reg['T3']['environmental_effects']['corridor_memory']==float(m)
    # The extremes here bound a channel. Neither one is a chosen ER parameter.
    for vacancy in (one,off):
        fields['open_shell_vacancy_1s1']=vacancy
        for series,ref in samples.items():
            env=ns['new_env']()
            for c,(K,H,B) in zip(series,ref):
                st=[dict(P=off,C=col(z+(0,)),shell=mask,closure=mask,chi=one) for z in (c,c[1:]+c[:1])]
                st,env,log,edge,snap=ns['run_R'](st,env,cycles=1)
                metrics={r['metric']:r['value'] for r in log}
                assert edge and metrics['selected_pair_corridor']==metrics['pair_corridor_survives']==1
                assert np.array_equal(snap['1']['surface'],mask)
                floats=[snap['1']['candidate'].ravel()[5],env['corridor_memory'].ravel()[5],
                         metrics['corridor_candidate_weighted_strength'],metrics['bandwidth_overload_weighted']]
                for x,exact in zip(floats,[K,H,B,B if vacancy is off else 0]):
                    assert abs(x-float(exact))<128*sys.float_info.epsilon
        print('PASS H2 source at',('zero' if vacancy is off else 'unit'),'vacancy. All distinct histories pass R5 and R6, and each R4 score agrees with the fraction calculation.')
