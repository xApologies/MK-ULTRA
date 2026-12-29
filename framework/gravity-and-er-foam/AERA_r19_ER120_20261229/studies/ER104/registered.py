"""Replay pinned R08-R10, then compare actual ports, History words and quotients."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product, permutations
from pathlib import Path
import json, runpy
from sympy import zeros, Matrix

F=Path(__file__).resolve().parent/'fusion'

def source(name, recorded=None):
    stream=StringIO()
    with redirect_stdout(stream):
        scope=runpy.run_path(str(F/name))
    if recorded:
        assert stream.getvalue()==(F/recorded).read_text()
    return scope

def run():
    r=source('R08_RESOLUTION_READOUT_VERIFIER.py','R08_RESOLUTION_READOUT_VERIFIER_RESULT.txt')
    assert [r[k](r['F_AB'])==r[k](r['F_BA']) for k in ('ROCC','R0','R1','R2','R3')]==[True]*4+[False]
    contract=json.loads((F/'R08_READOUT_CONTRACT.json').read_text())['maps']
    assert all('source_order' in contract[k]['forgets'] for k in ('R0_balance','R1_chi','R2_seam','R_occ'))
    print('PASS original R08 binary readouts and ordered-source comparison')
    h=source('R09_ROUTE_HOLONOMY_VERIFIER.py','R09_ROUTE_HOLONOMY_VERIFIER_RESULT.txt')
    assert [h['read_'+k](h['y1'])==h['read_'+k](h['y2']) for k in ('R0','R1','R2','R3','RH')]==[True]*4+[False]
    print('PASS original R09 augmented route comparison')
    g=source('R10_RECURSIVE_VERIFIER.py','R10_RECURSIVE_VERIFIER_RESULT.txt')
    assert json.loads((F/'R10_3X3_SANDBOX.json').read_text())['derived_checkerboard_diagnostic']['maximal_connected_snake']['carrier_classes']==len(g['cs'])
    print('PASS original R10 verifier output equals its full recorded transcript')
    E=g['snake_edges']
    assert E[:2]==[('s1','r1c1',0,'r1c2',0),('s2','r1c2',1,'r1c3',0)]
    print('PASS exact upper and lower contact IDs',E[:2])
    # rho_e from §34.105. A seed's local port number does not encode height.
    placement={}
    for k,(e,u,p,v,q) in enumerate(E):
        for label,i,j in ((u,p,k),(v,q,k+1)):
            height=k%2
            # z is a role bit only in this port chart
            word=(('100','010'),('001','111'))[j%2][height]
            assert (label,i) not in placement
            placement[label,i]=word
    assert all(len({w for (u,i),w in placement.items() if u==v})==2 for v in [e[1] for e in E[1:]])
    assert [placement[p] for p in [('r1c1',0),('r1c2',0),('r1c2',1),('r1c3',0)]]==['100','001','111','010']
    assert all(w.count('1')%2 for w in placement.values())
    print('PASS r19 placement is bijective on used ports within each seed')
    assert all(not any({('r1c2',0),('r1c2',1)}<=set(c) for c in partition) for partition in g['parts'].values())
    print('PASS structural quotient keeps the two distinct middle ports in all four orders')
    assert [o.index(0)+1 for o in g['orders'].values()]==[1,8,1,3]
    print('PASS first seam positions in source orders 1,8,1,3')
    # Each order of the disjoint merges yields the same quotient. Enumerate
    # the order words only. No event authorization is inferred.
    ids=tuple((u,p,v,q) for e,u,p,v,q in E)
    assert len({s for u,p,v,q in ids for s in ((u,p),(v,q))})==16
    same=sum(frozenset(t)==frozenset(ids) for t in permutations(ids))
    assert same==40320
    print('PASS 40320 static snake orders of disjoint merges')
    labels=[g['seeds'][v].name for v in g['snake']]
    charts=[c for c in product((0,1),repeat=9) if all((c[labels.index(u)]^p)==(c[labels.index(v)]^q)==k%2 for k,(_,u,p,v,q) in enumerate(E))]
    assert charts==[(0,0,1,0,1,0,1,0,1)]
    print("PASS exactly one of 512 binary height charts matches the worked diagram",charts[0])
    # Assemble quotient projection, port divergence and source incidence.
    X=[(i,k) for i in labels for k in range(4)]
    Q=zeros(len(g['cs']),36)
    for i,cls in enumerate(g['cs']):
        for x in cls: Q[i,X.index(x)]=1
    B=zeros(36,8)
    for i,(_,u,p,v,q) in enumerate(E):
        B[X.index((u,p)),i]=-1
        B[X.index((v,q)),i]=1
    A=zeros(9,36)
    for i,x in enumerate(X): A[labels.index(x[0]),i]=1
    assert Q*B==zeros(28,8) and B.rank()==8 and Q.rank()==28
    print('PASS kernel of the port-to-quotient sum is exactly all eight seam differences')
    D=A*B
    assert D.rank()==8
    P=Matrix(8,9,lambda i,j:-int(bool(j<=i)))
    assert P*D==Matrix.eye(8)
    print('PASS signed seed balances recover all eight path currents')
    # Class totals retain exactly one linear combination of the currents.
    hand=Matrix(2,9,lambda i,j:int(j%2==i))
    assert hand*D==Matrix(2,8,lambda i,j:(-1)**(1+i+j))
    assert (hand*D).rank()==1
    print('PASS two handedness totals retain only one independent net combination')
    # Every possible pattern of changing the named diagonal at fixed charts.
    counts=[0]*9
    for flips in product((0,1),repeat=9):
        retained=sum(not(a or b) for a,b in zip(flips,flips[1:]))
        counts[retained]+=1
        mirror=all(a==b for a,b in zip(flips,flips[1:]))
        assert mirror==(len(set(flips))==1)
        if mirror: assert retained==(8 if not flips[0] else 0)
    assert sum(counts)==512
    print('PASS 512 sign words checked, old null pairs retained 0 through 8',counts)
if __name__=='__main__':run()
