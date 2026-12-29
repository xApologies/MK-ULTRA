"""Finite trials for ER119. Graph counts and logical diagnostics, with no physical phases or parameters."""
from pathlib import Path
from itertools import product,combinations
from math import gcd
from hashlib import sha256
import csv,json
D=Path(__file__).resolve().parent
def verify(r):
    with (D/'ER119_sources.tsv').open(encoding='utf-8') as stream:
        refs=list(csv.DictReader(stream,delimiter='\t'))
    files=[p for p in (D/'records').iterdir() if p.suffix!='.npz']
    assert len(files)==7
    for p in files:
        dig=sha256(p.read_bytes()).hexdigest()
        assert any(x['file_SHA256']==dig and p.name in (Path(x['repository_path']).name,Path(x['repository_path']).name+'.txt') for x in refs),p
    pipeline=json.loads((D/'records/phase3_ready_pipeline.json').read_text())
    assert set(pipeline['regions']['T4']['environmental_effects'])=={'persistence_bias_strength','chirality_gradient_strength','closure_asymmetry_strength','resolution_separation_pressure','knot_admissibility_gain'}
    assert pipeline['coupling_interface']['status']=='exposed, inactive'
    print('PASS seven indexed archive digests, five historical T4 field names, inactive single-manifold interface.')
    vertices=('q11','q12','q22','q21')
    arcs=[(vertices.index(a),vertices.index(b)) for _,a,i,b,j in r['ep']]
    assert arcs==[(0,1),(3,2),(0,3),(1,2)]
    total=exact=0
    for k in range(4):
        for sub in combinations(range(1,4),k):
            ids=(0,)+sub
            for phases in product(range(2),repeat=len(ids)):
                total+=1
                witnesses=[]
                for reorient in product(range(2),repeat=4):
                    if all(reorient[arcs[i][0]]^reorient[arcs[i][1]]==f for i,f in zip(ids,phases)):
                        witnesses.append(reorient)
                assert bool(witnesses)==(len(ids)<4 or sum(phases)%2==0)
                if witnesses:exact+=1
    assert (total,exact)==(54,46)
    print('PASS all 54 graph and formal phase combinations containing P1. Only the 8 odd full-cycle patterns resist the unrestricted C03 equations.')
    for m,n in product(range(1,10),repeat=2):
        first=next(k for k in range(1,m*n+1) if k%m==0 and k%n==0)
        assert first==m*n//gcd(m,n)
    print('PASS 81 test pairs of independent class-return periods. No period assigned to a seed.')
    # Completeness of the four separate port counts for the one-core / two-core comparison.
    active={(2,2),(2,3),(3,2)}
    one={u+v for u,v in product(active|{(3,3)},repeat=2) if (u in active)!=(v in active)}
    two={u+v for u,v in product(active,repeat=2)}
    for k in range(5):
        for indices in combinations(range(4),k):
            obs=lambda X:{tuple(row[i] for i in indices) for row in X}
            assert obs(one).isdisjoint(obs(two))==(k==4)
    print('PASS all 16 coordinate subsets. No proper subset of the four individual neighbor counts always distinguishes the conditional cases.')
    # T5 input A/B occupancy parity. Every external null has exactly 3 shell-facing
    # edges before core removal. The full raw mean bit contrast is identically one.
    rec=json.loads((D/'contact.json').read_text())
    for h in 'AB':
        o={(i,j,k):int((rec['input_'+h]['matrix'][i][j]=='E')^k) for i,j,k in product(range(2),repeat=3)}
        for x in o:
            vals=[abs(o[x]-o[y]) for y in o if sum(i!=j for i,j in zip(x,y))==1]
            assert vals==[1,1,1]
    print('PASS both raw parity cubes have constant mean occupancy contrast at every vertex. This is not a persistence field.')
