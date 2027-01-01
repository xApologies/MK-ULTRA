"""Exact timing test, with optional replay of isolated pinned H2 definitions."""
import ast, csv, hashlib, json, sys
from pathlib import Path
from typing import Dict, List
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError('Enable assertions')

here = Path(__file__).resolve().parents[1]
with (here/'input/all_steps.csv').open() as source:
    rows = {(r['phase_before'], int(r['mark'])):r for r in csv.DictReader(source)}
assert len(rows)==108

def passage(word):
    q = list(map(int,'012012'))
    stocks = [5,8,5,5,8,5]
    out=[]
    for m in map(int,word):
        r=rows[''.join(map(str,q)),m]
        assert stocks==list(map(int,r['stocks_before'].split()))
        d=int(r['debit'])
        stocks[m]-=d
        stocks[m-1]+=d
        q[m]=(q[m]-1)%3
        out.append((tuple(stocks),d,m))
    return out

def gross(c):
    return tuple(c[i]+c[(i+1)%6] for i in range(6))

def normalized(c):
    g=gross(c)
    return tuple(F(z,max(g)) for z in g)

first='432105'
a,b='210543','215043'
tail='054321105432210543321054'
hist=passage(first+a+tail+first+b+tail)
A,B=hist[6:12],hist[42:48]
assert [r for r in A if r[1]]==[r for r in B if r[1]]
assert [i for i,(x,y) in enumerate(zip(A,B),1) if x[0]!=y[0]]==[3]
assert [next((m,d) for c,d,m in reversed(s) if m in (0,5)) for s in (A,B)]==[(5,3),(0,0)]
assert gross(A[2][0])==(13,10,10,10,13,16)
assert gross(B[2][0])==(13,10,10,13,13,13)
EA,EB=([normalized(c) for c,d,m in s] for s in (A,B))
assert all(e[5]==1 for e in EA+EB)
assert all(EA[2][i]<EB[2][i] for i in range(5))
assert EB[2][2]-EA[2][2]==F(15,104)
assert all(c[5]+c[3]+c[4]==c[0]+c[2]+c[1]==18 for c,d,m in A+B)
print('PASS exact stocks, contacts and order. Only the third sample differs. Five normalized contacts change and contact 5 remains maximal.')

if len(sys.argv)<2:
    print('Supply a pinned checkout for the additional H2 source replay.')
    raise SystemExit

import numpy as np
repo=Path(sys.argv[1])
h2=repo/'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt'
params=repo/'framework/astraeus-supporting-frameworks/collections/out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json'
assert hashlib.sha256(h2.read_bytes()).hexdigest()=='639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f'
assert hashlib.sha256(params.read_bytes()).hexdigest()=='bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef'
names='normalize01 clip01 geomean_fields weighted_mean corr boundary_strength new_env run_R'.split()
defs=[n for n in ast.parse(h2.read_bytes()).body if isinstance(n,ast.FunctionDef) and n.name in names]
assert sorted(n.name for n in defs)==sorted(names)
code=compile(ast.Module(body=defs,type_ignores=[]),'<H2 functions>','exec')

def control(s,mode=6):
    def col(v):return np.array(v,dtype=float).reshape(-1,1,1)
    mask=col({2:[1,1,0],6:[1]*6+[0],0:[1]*6}[mode])
    one=np.ones_like(mask)
    off=np.zeros_like(mask)
    fields={k:one for k in ('environment_admissibility','redistribution_resistance','open_shell_vacancy_1s1','pair_closure_topology_H2')}
    fields.update(closure_topology=mask,occupancy_load_1e=col([5,5,8] if mode==2 else [5,8,5,5,8,5]+[0]*(mode==6)))
    ns=dict(np=np,List=List,Dict=Dict,CH=fields,SHAPE=one.shape,CHI=one,P1=json.loads(params.read_bytes()))
    exec(code,ns)
    env=ns['new_env']()
    out=[]
    for c,d,m in s:
        x,y=([c[i] for i in (5,3,4)],[c[i] for i in (0,2,1)]) if mode==2 else (list(c),list(c[1:]+c[:1]))
        if mode==6:
            x.append(0)
            y.append(0)
        assert sum(x)==sum(y)==sum(fields['occupancy_load_1e'].flatten())
        st=[dict(P=off,C=col(z),shell=mask,closure=mask,chi=one) for z in (x,y)]
        _,env,log,edge,snap=ns['run_R'](st,env,cycles=1)
        assert bool(edge)==bool(mode)
        assert bool(next(z['value'] for z in log if z['metric']=='selected_pair_corridor'))==bool(mode)
        assert np.array_equal(snap['1']['surface'],mask if mode else off)
        out.append({**{k:v.flatten() for k,v in env.items()},'candidate':snap['1']['candidate'].flatten(),
                    'ledger':np.array([v['value'] for v in log])})
    return out

for n in (2,6):
    U,V=control(A,n),control(B,n)
    t=0 if n==2 else 5
    other=[i for i in range(n) if i!=t]
    for h,k in zip(U[2:],V[2:]):
        for key in ('adj_memory','candidate','corridor_memory','persistent_memory'):
            assert h[key][t]==k[key][t]
            assert (h[key][other]<k[key][other]).all()
        assert h['candidate'][t]==1
    pos=lambda r:control([u for u in r if u[1]],n)
    assert all(np.array_equal(x[key],y[key]) for x,y in zip(pos(A),pos(B)) for key in x)
    print('PASS',n,'contacts. R4 and returned memories split away from 5. Both survive. Positive-only ledgers coincide.')
for s in [A,B]:
    assert all((out['candidate']==0).all() for out in control(s,0))
print('PASS uniform six-slot control without a zero slot. The source normalizer gives zero surface and no surviving pair.')
out=control(hist)
for k in [12,48]:
    assert np.flatnonzero(out[k-1]['candidate']==1).tolist()==[5]
assert np.all(out[11]['candidate'][:5]<out[47]['candidate'][:5])
print('PASS continuous 72 samples. Contact 5 alone is maximal after 12 and 48 marks.')
for word,delay in ((first,2),(first+a+tail+first,3)):
    U,V=control(passage(word+a+tail)),control(passage(word+b+tail))
    offset=len(word)+6
    for h,k in zip(U[offset-4:offset+delay-1],V[offset-4:offset+delay-1]):
        for key in ('adj_memory','candidate','corridor_memory','persistent_memory'):
            assert h[key][5]==k[key][5]
            assert (h[key][:5]<k[key][:5]).all()
        assert h['candidate'][5]==1
    h,k=U[offset+delay-1],V[offset+delay-1]
    assert h['adj_memory'][5]==k['adj_memory'][5]
    assert h['candidate'][5]>k['candidate'][5]
    assert h['corridor_memory'][5]>k['corridor_memory'][5]
    assert k['candidate'][5]<1
    print('PASS matched prefix',len(word),'R4 and returned corridor at contact 5 first separate',delay,'marks after the comparison boundary.')
