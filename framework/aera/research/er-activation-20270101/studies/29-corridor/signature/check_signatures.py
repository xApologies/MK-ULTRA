"""Six-slot diagnostic, exact sign checks and optional archived source replay."""
from fractions import Fraction as F
from pathlib import Path
import ast, csv, hashlib, json, sys

if not __debug__:
    raise SystemExit('Enable assertions')
root = Path(__file__).resolve().parents[1]
graph = root/'input'/'all_steps.csv'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(graph) == '1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd'
with graph.open(encoding='utf-8', newline='') as f:
    rows = {(r['phase_before'], r['mark']): r for r in csv.DictReader(f)}
assert len(rows) == 108

def trace(word):
    q = '012012'
    c = [5,8,5,5,8,5]
    answer = []
    for mark in word:
        row = rows[q,mark]
        assert list(map(int,row['stocks_before'].split())) == c
        i,d = int(mark),int(row['debit'])
        c[i] -= d
        c[i-1] += d
        q = q[:i]+str((int(q[i])-1)%3)+q[i+1:]
        answer.append((tuple(c),mark,d))
    assert q == '120120' and int(rows[q,'0']['debit']) == 3 and c == [8,5,5,8,5,5]
    return answer

# Pairs use the identical archived graph. The last tuple is the expected sign
# of candidate, returned corridor and persistent memory at contact 5.
pairs = [('P/Q','410352254103','410532254103',(1,-1,-1)),
         ('X/Y','431025521043','431025521403',(1,1,-1)),
         ('U/V','140352254103','140532254103',(-1,-1,-1))]
def gross(c):
    return tuple(c[i]+c[(i+1)%6] for i in range(6))
def expose(c):
    g = gross(c)
    return tuple(F(a,max(g)) for a in g)
def payments(s):
    return [item for item in s if item[2]]

# Settings of the archived implementation. Outward rounding is only for
# computational enclosure. No rounding is part of the exact recurrence.
p,u,m = F(81,100),F(1,10),F(11,100)
v,l,b = 1-m,F(9,10)*F(67,100),F(9,10)*F(33,100)
kx = F(3,25)
scale = 2**128
def down(x):
    return F((x*scale)//1,scale)
def up(x):
    return -down(-x)
def intervals(s, extra=0):
    J = Hlo = Hhi = Plo = Phi = [F(0)]*6
    # During a closed R continuation each pair sum is conserved. The last
    # exposure is repeated mathematically without supplying new stocks.
    exposures = [expose(c) for c,_,_ in s]
    for e in exposures+[exposures[-1]]*extra:
        J = [p*j+u*x for j,x in zip(J,e)]
        vlo = [m+v*h for h in Hlo]
        vhi = [m+v*h for h in Hhi]
        z = [j+a for j,a in zip(J,vlo)]
        t = [j+a for j,a in zip(J,vhi)]
        klo = [(1+x/max(t))/2 for x in z]
        khi = [min(F(1),(1+x/max(z))/2) for x in t]
        leader = None
        for i in range(6):
            if z[i] > max(t[:i]+t[i+1:]):
                leader = i
                klo[i]=khi[i]=F(1)
        Hlo = [down(l*h+b*k) for h,k in zip(vlo,klo)]
        Hhi = [up(l*h+b*k) for h,k in zip(vhi,khi)]
        Plo = [down(l*h+b*k) for h,k in zip(Plo,klo)]
        Phi = [up(l*h+b*k) for h,k in zip(Phi,khi)]
        yield ((klo,khi),(Hlo,Hhi),(Plo,Phi),J,leader)

def contrast(a,d):
    signs = []
    for j in range(3):
        lo,hi = a[j][0][5]-d[j][1][5],a[j][1][5]-d[j][0][5]
        assert lo<=hi and not (lo<=0<=hi)
        signs.append(1 if lo>0 else -1)
    return tuple(signs)

for label,x,y,expected in pairs:
    a,d = map(trace,(x,y))
    assert payments(a) == payments(d)
    differences = [i for i in range(12) if a[i][0]!=d[i][0]]
    assert differences == ([9] if label=='X/Y' else [3])
    for (c,_,_),(j,_,_) in zip(a,d):
        assert (c[5],c[0]) == (j[5],j[0])
        for k in ((5,) if label=='X/Y' else (0,2,4,5)):
            assert gross(c)[k] == gross(j)[k] and expose(c)[k] == expose(j)[k]
    assert list(intervals(payments(a))) == list(intervals(payments(d)))
    A,D = (list(intervals(s,76))[11:] for s in (a,d))
    assert A[0][3][5] == D[0][3][5]
    assert (A[0][4],D[0][4]) == ((5,2) if label=='X/Y' else (2,2))
    assert contrast(A[0],D[0]) == expected
    print('PASS',label,'pre-donor signs K,H,P',expected,'and positive-only equality')
    if label=='P/Q':
        for k,(i,j) in enumerate(zip(A,D)):
            assert i[4]==j[4]==2
            assert contrast(i,j)==(1, 1 if k>=29 else -1, 1 if k>=76 else -1)
        print('PASS P/Q first sign changes in 76 further closed R cycles: H at 29, P at 76')
    if label=='X/Y':
        assert contrast(A[1],D[1]) == (1,1,1)
        print('PASS X/Y first additional closed cycle reverses the persistent order')
columns = list(zip(*(row[3] for row in pairs)))
assert len(set(columns+[tuple(-v for v in col) for col in columns]))==6
assert (kx*8/36,kx*5/36,kx*(8-5)/36)==(F(2,75),F(1,60),F(1,100))
assert (1-2*kx)/100 == F(19,2500) < F(1,100) < F(3,36)
print('PASS six distinct strict monotone signatures. H2 net at sample 12 is 1/100, next closed R net is 19/2500.')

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
    def replay(s):
        env=ns['new_env']()
        observed=[]
        refs=list(intervals(s,1))
        for k in range(len(s)+1):
            if k<len(s):
                c=s[k][0]
                st=[dict(P=off,C=col(z+(0,)),shell=mask,closure=mask,chi=one) for z in (c,c[1:]+c[:1])]
            before=st[0]['C'].ravel()[5]
            st,env,log,edge,snap=ns['run_R'](st,env,cycles=1)
            net=(st[0]['C'].ravel()[5]-before)/36
            if k>=len(s)-1:
                assert abs(net-float([F(1,100),F(19,2500)][k-len(s)+1]))<64*sys.float_info.epsilon
            assert edge and np.array_equal(snap['1']['surface'],mask)
            metrics={r['metric']:r['value'] for r in log}
            assert metrics['selected_pair_corridor']==1 and metrics['pair_corridor_survives']==1
            result=[t.ravel()[5] for t in (snap['1']['candidate'],env['corridor_memory'],env['persistent_memory'])]
            for j,w in enumerate(result):
                assert abs(w-float(refs[k][j][0][5]))<128*sys.float_info.epsilon
            observed.append((np.array(result),np.array([r['value'] for r in log]),st))
        return observed
    for label,x,y,expected in pairs:
        a,d=map(trace,(x,y))
        A,D=map(replay,(a,d))
        assert tuple(np.sign(A[-2][0]-D[-2][0]))==expected
        for i,j in zip(A[-2:],D[-2:]):
            for k in (0,1):
                for field in i[2][k]:
                    assert np.array_equal(i[2][k][field],j[2][k][field])
        for i,j in zip(*[replay(payments(u)) for u in (a,d)]):
            assert np.array_equal(i[0],j[0]) and np.array_equal(i[1],j[1])
        print('PASS source replay',label,'terminal and one genuinely closed R cycle. Paid-only controls agree.')
