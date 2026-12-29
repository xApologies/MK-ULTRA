"""ER118. A conditional surface-pairing check. Does not posit a physical surface."""
from collections import Counter, defaultdict
from itertools import product, permutations
from pathlib import Path
import json

def verify():
    r = json.loads((Path(__file__).parent/'contact.json').read_text(encoding='utf-8'))
    assert r['interface']['map_A']=='j -> l_12' and r['interface']['map_B']=='j -> r_11'
    def occupied(h):
        return tuple(str(i)+str(j) for i,row in enumerate(r['input_'+h]['matrix']) for j,z in enumerate(row) if z=='E')
    a,b=occupied('A'),occupied('B')
    assert a==('00','11') and b==('01','10')
    def adjacent(u,v):return sum(x!=y for x,y in zip(u,v))==1
    assert all(adjacent('01',x) for x in a) and all(adjacent('00',x) for x in b)
    # Extensions preserving only seed graph adjacency, the binary label and the one port.
    sites=('00','01','10','11'); charts=[]
    for assignment in permutations(sites):
        f=dict(zip(sites,assignment))
        if f['01']!='00' or {f[x] for x in a}!=set(b):continue
        if all(adjacent(i,j)==adjacent(f[i],f[j]) for i,j in product(sites,repeat=2)):
            charts.append(frozenset((x,f[x]) for x in a))
    assert len(charts)==2 and charts[0].isdisjoint(charts[1])
    U=frozenset(product(a,b))
    def supports(F):
        return frozenset(x for x,y in F),frozenset(y for x,y in F)
    def subsets(s):
        for bits in product((False,True),repeat=len(s)):
            yield frozenset(e for keep,e in zip(bits,s) if keep)
    family=defaultdict(list)
    for F in subsets(U):
        family[supports(F)].append(F)
    assert len(family)==10 and Counter(map(len,family.values()))=={1:9,7:1}
    full=family[supports(U)]
    assert set(charts)=={F for F in full if len(F)==2}
    assert all(any(chart<=F for chart in charts) for F in full)
    assert frozenset.intersection(*full)==frozenset() and frozenset.union(*full)==U
    print('PASS 16 conditional pair relations give 10 endpoint support records. Full support admits 7, including both square chart extensions.')
    # G is a common, independently given pair test. No joint execution assumed.
    verdict=Counter()
    for G in subsets(U):
        robust=all(F&G for F in full)
        covers=any(all((x,y) in G for y in b) for x in a) or any(all((x,y) in G for x in a) for y in b)
        assert robust==covers==all(chart&G for chart in charts)
        assert robust==((U-G) not in full)
        assert not frozenset.intersection(*(F&G for F in full))
        verdict['each' if robust else 'some' if G else 'none']+=1
    assert verdict=={'each':9,'some':6,'none':1}
    print('PASS fixed directed gate comparisons. 9 masks leave at least one candidate in each full-support pairing, 6 in some, 1 in none. No named pair is forced across all 7.')
if __name__=='__main__':verify()
