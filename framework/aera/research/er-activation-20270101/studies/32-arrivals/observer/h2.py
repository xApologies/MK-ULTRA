"""Test the archived H2 implementation on supplied six-site histories. No rate law.""" 
import sys,io,runpy,contextlib,ast,hashlib,json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
if not __debug__: raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):g=runpy.run_path(str(root/'observer/matched.py'))
assert len(sys.argv)==2, 'Give the local source root'
kx=F(3,25);m=F(11,100)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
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
    # Compare every returned solver field byte for byte, for both vacancy
    # endpoints. Reapply the observed stocks. Only the environment is propagated.
    def frozen(x):
        if isinstance(x,np.ndarray):return x.shape,x.dtype.str,x.tobytes()
        if isinstance(x,dict):return tuple((k,frozen(v)) for k,v in sorted(x.items()))
        if isinstance(x,(list,tuple)):return tuple(map(frozen,x))
        if isinstance(x,(float,np.floating)):return float(x).hex()
        return x
    # Inspect the preexisting R5 and R6 code as a separate structural check.
    run=next(n for n in defs if n.name=='run_R')
    expr={n.targets[0].id:n.value for n in ast.walk(run) if isinstance(n,ast.Assign)
           and isinstance(n.targets[0],ast.Name)}
    reads=lambda k:{n.id for n in ast.walk(expr[k]) if isinstance(n,ast.Name)}
    assert reads('burden')=={'strain','overload','chiover'}
    assert reads('margin')=={'recover','burden'}
    assert reads('pair_recoverable')=={'bool','wsum','margin'}
    assert reads('selected_pair')=={'pair_recoverable'}
    gates=next(n for n in ast.walk(run) if isinstance(n,ast.Dict) and n.keys and
               isinstance(n.keys[0],ast.Constant) and n.keys[0].value=='ancestry')
    assert ast.literal_eval(gates.values[0]) is True
    print('PASS archived selected-arm ancestry flag is a constant. Inspected all R5 expressions.')
    for vacancy in (one,off):
        fields['open_shell_vacancy_1s1']=vacancy
        baseline={}
        for key,series in g['series'].items():
            if key=='X000':continue # same as route 5
            env=ns['new_env']()
            for n,c in enumerate(series,1):
                st=[dict(P=off,C=col(z+(0,)),shell=mask,closure=mask,chi=one) for z in (c,c[1:]+c[:1])]
                result=ns['run_R'](st,env,cycles=1)
                st,env,log,edge,snap=result
                metrics={r['metric']:r['value'] for r in log}
                assert edge and metrics['selected_pair_corridor']==metrics['pair_corridor_survives']==1
                assert metrics['gate_ancestry']==1 and metrics['recoverability_margin']>0
                assert np.array_equal(snap['1']['surface'],mask)
                out=frozen(result)
                assert baseline.setdefault(n,out)==out
        assert len(baseline)==108
        print('PASS H2 at',('zero' if vacancy is off else 'unit'),'vacancy. All outputs identical over 14 histories at every one of 108 marks. R5 and R6 accept.')
    # Demonstrate that the observer can see a genuine change of the stock path.
    fields['open_shell_vacancy_1s1']=one
    def observe(w):
        env=ns['new_env']()
        seq=g['g']['old']['trace'](w)[1]
        for c in seq:
            st=[dict(P=off,C=col(z+(0,)),shell=mask,closure=mask,chi=one) for z in (c,c[1:]+c[:1])]
            st,env,log,edge,snap=ns['run_R'](st,env,cycles=1)
        return seq,env['corridor_memory']
    a,x=observe('14');b,y=observe('41')
    assert a[0]!=b[0] and a[-1]==b[-1] and not np.array_equal(x,y)
    print('PASS positive control. Reversing 14 to 41 changes the returned corridor register at equal final stocks.')
