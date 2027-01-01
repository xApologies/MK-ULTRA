"""Exact comparison of all 20 exposures, plus optional full H2 branch replay."""
from pathlib import Path
import runpy,sys
from fractions import Fraction as F
from collections import Counter
from itertools import combinations
root=Path(__file__).resolve().parents[1]
g=runpy.run_path(str(root/'marks'/'check_clock.py'))
q=g['replay'](g['base'],g['init'])[0][-1]
def exposures(l):
    out=[]
    z=q
    for j in l:
        z=g['shift'](z,j)
        s=next(v for v in g['rows'] if v['phase_before']==g['frame'](z,0))
        c=list(map(int,s['stocks_before'].split()))
        r=[c[i]+c[(i+1)%6] for i in range(6)]
        out.append(tuple(F(v,max(r)) for v in r))
    return out
def digits(l):return ''.join(map(str,l))
D={digits(l):exposures(l) for l in g['layers'](q)}
assert len(D)==20
for w,i in [('210543',2),('543210',5)]:
    assert [v[i] for v in D[w]]==[F(10,13),F(5,8),F(5,8),F(10,13),1,1]
    assert [t for t,v in D.items() if v[2][i]==F(5,8)]==[w]
    for j in ((i-1)%6,i,(i+1)%6):
        for t,v in D.items():
            if t!=w:
                assert all(a[j]<=b[j] for a,b in zip(D[w],v))
                assert any(a[j]<b[j] for a,b in zip(D[w],v))
    assert all(h[(i+3)%6]==1 for h in D[w])
print('PASS exact componentwise minima and third-mark discriminator at the opposite contact. Both synchronized first donors.')
if len(sys.argv)<2:
    print('Supply pinned checkout to replay the 400 two-round source controls.')
    sys.exit(0)
s=runpy.run_path(str(root/'selection'/'check_selection.py'))
controls=Counter();delays=Counter();hist={}
for l in g['layers'](g['base']):
    pre=digits(l)
    raw={w:s['control'](s['passage'](pre+w+'054321')) for w in D}
    hist[pre]={w:raw[w][11] for w in D}
    for key in ('adj_memory','candidate','corridor_memory','persistent_memory'):
        for w,i in [('210543',2),('543210',5)]:
            assert all(raw[w][11][key][i]<raw[v][11][key][i] for v in D if v!=w)
            controls[key]+=1
    for j in (5,2):
        differing=[m-11 for m in range(8,18) if raw['210543'][m]['candidate'][j]!=raw['215043'][m]['candidate'][j]]
        delays[j,differing[0]]+=1
    assert all(raw['210543'][11][key][5]==raw['215043'][11][key][5] for key in controls)
    assert all(all(raw["210543"][11][key][i]<raw["215043"][11][key][i] for i in range(5)) for key in controls)
    assert all(raw['210543'][11][key][2]<raw['215043'][11][key][2] for key in controls)
    assert all(all(raw["210543"][11][key][i]<raw["215043"][11][key][i] for i in range(5)) for key in controls)
assert delays=={(2,-3):20,(5,2):7,(5,3):13}
assert len(controls)==4 and set(controls.values())=={40}
print('PASS 400 supplied two-round histories. Both first donors have unique opposite minima in adjacency, R4, returned corridor and persistent memories for each matched prefix.')
print('PASS A/B. All 20 opposite candidate entries separate after the third mark. At contact 5 the delay is 2 additional marks in 7 prefixes and 3 in 13.')
for key in sorted(controls):
    y=max(h['210543'][key][2] for h in hist.values())
    z=min(h[w][key][2] for h in hist.values() for w in D if w!='210543')
    assert y>=z
    print('Do all A values rank below every alternative across unmatched prefixes?',key,bool(y<z))
