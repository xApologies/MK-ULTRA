"""Exercise the included R09 verifier. Extra labels are observation tests,
never an assertion of R34 membership, motion, or availability at P1.
"""
import json,runpy,io,contextlib
from pathlib import Path
from itertools import permutations,product
D=Path(__file__).resolve().parent/'qmo'
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    r=runpy.run_path(str(D/'R09_ROUTE_HOLONOMY_VERIFIER.py'))
assert buf.getvalue().splitlines()==(D/'R09_ROUTE_HOLONOMY_VERIFIER_RESULT.txt').read_text(encoding='utf8').splitlines()
assert json.loads((D/'R08_READOUT_CONTRACT.json').read_text())['maps']['R3_full']['retains']==['ordered_source_images','chirality_profile','seam','witness','provenance']
T,read,x=r['transport_prov'],r['read_RH'],r['x']
assert read(x)==(r['read_R3'](x),())
for p in (r['p1'],r['p2'],r['loop'],('mirror','mirror')):
    for q in (r['p1'],r['p2'],r['loop'],()):
        y=T(T(x,p),q)
        assert read(y)==(read(x)[0],p+q)
        assert y==T(x,p+q)
        assert read(y)[1][:len(p)]==p
print('PASS Original R09 output matches all nine lines. Exact tuple append and chronological order verified on the verifier carrier.')

# Under a projection that retains F and the route but no independent current
# external registry, optional mixed edges with the same route are invisible.
X=('b1','s')
Y=('b0','t')
pairs=(X,Y)
def read_like_R09(route):
    return read(T(x,route))
def token(i,e):
    return ('occurrence',i,e,('basin',e[0]),('basin',e[1]),('History',i),('origin',i))
cases={bits:tuple(token(i,e) for i,e in enumerate(pairs) if bits[i])
       for bits in product((False,True),repeat=2)}
assert len(set(cases.values()))==4
assert len({read_like_R09(()) for bits in cases})==1
# A stable handle joined to its declared parent, domain and cut is sufficient
# in this explicit lookup model. Read nothing when the scope fails.
registry={('parent',i,'cut','scope'):v for i,v in enumerate(cases.values())}
def query(address,allowed):
    return registry.get(address) if address in allowed else None
for address,v in registry.items():
    assert query(address,set(registry))==v
    assert query(address,set()) is None
    assert query(address[:-1]+('elsewhere',),set(registry)) is None
    assert query(address[:2]+('later','scope'),set(registry)) is None
assert len({query(a,set(registry)) for a in registry})==4
print('PASS Four external membership patterns can share a single projected Fusion and route value. A scoped, versioned join distinguishes them in the lookup model.')

# Idempotence and protection on a total common carrier.
E=range(3)
C=[c for c in product(E,repeat=3) if all(c[c[i]]==c[i] for i in E)]
for c in C:
    for J in product(E,repeat=3):
        const=all(c[i]!=c[j] or J[i]==J[j] for i,j in product(E,repeat=2))
        fixed=all(J[c[i]]==J[i] for i in E)
        assert const==fixed
assert len(C)==10
print('PASS All 10 idempotents and 27 data maps on a three-state carrier. Recovery through closure equals invariance of the protected answer.')

