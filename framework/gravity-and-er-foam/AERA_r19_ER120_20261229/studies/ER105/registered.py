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
    roles=('q11','q12','q22','q21')
    assert [g['s2'][pos].chirality for pos in ((0,0),(0,1),(1,1),(1,0))]==list('LRLR')
    label=dict(zip(roles,'ABCD'))
    edges={k:frozenset((label[u]+str(a),label[v]+str(b))) for k,u,a,v,b in g['ep']}
    names=['p1','p4','p2','p3']
    from halfturn import ports
    assert [edges[k] for k in names]==[frozenset(ports[i:i+2]) for i in range(0,8,2)]
    assert len(set(g['pp'].keys()))==3
    for order in permutations(range(4)):
        _,classes,_=g['quotient'](list(g['s2'].values()),g['ep'],order)
        assert g['normalized'](classes)==g['normalized'](g['cp'])
    print('PASS registered R10 contacts in cyclic order p1 p4 p2 p3 and all 24 static union orders')
    w=json.loads((F.parent/'records'/'T6_R01_FUSION_WITNESS.json').read_text())
    assert w['construction']['empty_set_mutated'] is False
    mat=[w['input_'+k]['matrix'] for k in 'AB']
    assert mat==[[['E','N'],['N','E']],[['N','E'],['E','N']]]
    import seed_graph as sg
    for v,xy in product(range(4),sg.corners):
        assert (mat[v%2][xy[0]][xy[1]]=='N')==sg.null(xy,v)
    assert [frozenset('ABCD'[v]+str(x[0]) for v,x in seam) for seam in sg.seams]==[edges[k] for k in names]
    print('PASS R01 occupancy and R10 match the independent square chart, flips, graphs and winding tests')
    # Incidence matrices on the glued 12-vertex graph. No numeric physical weights.
    qedges=[]
    for k in range(4):
        for r in range(2):
            y=4+2*k+r
            qedges += [(k,y),(y,(k+1)%4)]
    B=zeros(12,16)
    for j,(v,w) in enumerate(qedges):
        B[v,j],B[w,j]=-1,1
    paths=[]
    for bits in product(range(2),repeat=4):
        c=zeros(16,1)
        for j,r in enumerate(bits):
            c[4*j+2*r]=c[4*j+2*r+1]=1
        paths.append(c)
    P=Matrix.hstack(*paths)
    Delta=Matrix.hstack(*(p-paths[0] for p in paths))
    assert B*P==zeros(12,16) and B.rank()==11 and P.rank()==5 and Delta.rank()==4
    assert Matrix([[sum(p[4*i+2*r] for r in (0,1)) for p in paths] for i in range(4)]).rank()==1
    print('PASS cycle space rank 5, local differences rank 4, external signed count rank 1')
    # Check every subset of the 16 internal edges, using adjacency search
    # independently from branch products. A through circuit needs all sectors.
    ns=0
    for mask in range(1<<16):
        connected=[]
        multiplicity=[]
        for k in range(4):
            nib=(mask>>(4*k))&15
            candidates=[(v,w) for i,(v,w) in enumerate(qedges[4*k:4*k+4]) if (nib>>i)&1]
            visited={k}
            for j in range(2):
                visited.update([b for a,b in candidates if a in visited])
            connected.append((k+1)%4 in visited)
            multiplicity.append(int((nib&3)==3)+int((nib&12)==12))
        assert all(connected)==all(multiplicity)
        ns+=all(connected)
    assert ns==7**4
    print('PASS all 65536 internal edge subsets, 2401 leave a through route')

if __name__=='__main__':
    run()
