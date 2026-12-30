"""Address-chart tests. No admission of a Resolution boundary or physical event is assumed."""
import json, runpy, sys
from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO

base = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    r7,r10=(runpy.run_path(str(base/'records'/('R'+x+'_verifier.py.txt'))) for x in ('07','10'))
    helper=runpy.run_path(str(base/'contact127.py'))
    data=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    charts=list(helper['build'](data,r7,r10))

def raw(x):
    p,=x
    return p
def host(x):
    return raw(x)[0]
def lower(x):
    return raw(x)[3]==0

for t in charts:
    q=t.q
    d=helper['distances'](t.G,q)
    def common(x,y):
        n=t.G[x]&t.G[y]
        assert n.isdisjoint(t.F)
        return n
    # Count common nulls for every distinct pair of occupied positions.
    totals=Counter()
    for x,y in combinations(t.F,2):
        mids=common(x,y)
        assert len(mids)==(2 if host(x)==host(y) else int(bool(mids)))
        assert (len(mids)==1)==(host(x)!=host(y) and bool(mids&t.S))
        totals[len(mids)]+=1
    assert totals==({0:7,1:9,2:12} if t.hosts=='AB' else {0:60,1:36,2:24})
    print('PASS',t.hosts,'filled pairs by common null count 0/1/2:',*(totals[i] for i in range(3)))
    # Recover the lower occupied diagonals through q as opposite pairs in 4-cycles.
    # Radius counts apply to induced balls with occupancy and a lower-layer filter only.
    ring=t.G[q]
    legs={x for x in ring if lower(x)}
    assert ring<=t.F and (len(ring),len(legs))==(6,4)
    for scope,expected in [(ring,(9,6)),(legs,(4,2))]:
        pairs={frozenset((x,y)) for x,y in combinations(scope,2)}
        squares={pair for pair in pairs if len(common(*pair))==2}
        assert squares=={pair for pair in pairs if len(set(map(host,pair)))==1}
        assert (len(pairs-squares),len(squares))==expected
        assert all(q in common(*p) and all(d[w]<=2 for w in common(*p)) for p in pairs)
    # No other incidence data on the radius-one induced subgraph.
    assert t.G[q]==ring and all(t.G[x]&({q}|ring)=={q} for x in ring)
    orbit={frozenset(frozenset(p) for p in (word[:2],word[2:])) for word in permutations(legs)}
    assert len(orbit)==3
    assert {m for m in orbit if all(len(common(*pair))==2 for pair in m)}=={frozenset(squares)}
    print('PASS',t.hosts,'at q. Lower neighbors: 4 cross pairs and 2 square diagonals. All neighbors: 9 cross pairs and 6 square diagonals. Lower pair partitions at radii 1 and 2: 3 and 1.')
    # Role order is added only here. Each incident lower occupied point is
    # adjacent to its contact by the inner-axis flip or by the outer-axis flip.
    outer={}
    inner={}
    for h in 'AB':
        pair=tuple(sorted((x for x in legs if host(x)==h),key=lambda x:raw(x)[1]))
        outer[h]=pair
        inner[h]=tuple(sorted(pair,key=lambda x:raw(x)[2]))
        contact,=(p for p in q if p[0]==h)
        for i,x in enumerate(pair):
            assert raw(x)==(h,i,i^(h=='B'),0)
            assert [k for k in (1,2,3) if raw(x)[k]!=contact[k]]==[2-i]
    def F(x):
        return t.pi[r7['M_raw'](raw(x)[:3])+(0,)]
    assert tuple(map(F,outer['A']))==outer['B']
    assert tuple(map(F,inner['A']))==inner['B'][::-1]
    assert outer['A']==inner['A'] and outer['B']==inner['B'][::-1]
    # Row-major numbering differs from the abstract R10 null-first indexing.
    assert [2*raw(x)[1]+raw(x)[2] for x in outer['A']+outer['B']]==[0,3,1,2]
    assert all(r10['lp'][(s.name,k)]==('N' if k<2 else 'E') for s in r10['s2'].values() for k in range(4))
    print('PASS',t.hosts,'outer order maps directly and inner order reverses. Each lower role 0 touches q by inner flip and each role 1 by outer flip. R10 labels 0 and 1 are null-port indices.')
    # A true square through a chosen pair of opposite occupied vertices
    # has distinct other vertices. Here its other vertices must be null.
    s0,t0=outer['A']
    c0,d0=outer['B']
    for x,y in ((d0,s0),(c0,t0)):
        assert common(x,y)=={q}
    assert len(common(s0,t0))==len(common(c0,d0))==2
    print('PASS',t.hosts,'X and Y have only q as a common neighbor for each mixed diagonal. No second corner of either lower square.')

