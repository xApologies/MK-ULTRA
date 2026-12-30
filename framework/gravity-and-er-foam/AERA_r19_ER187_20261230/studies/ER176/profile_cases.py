"""ER176. Exact finite checks of the ordered profile projection only.
Run in Python 3. The four entries are two seed labels and two profiles.
Each endpoint comparison uses the same anchoring convention.
"""
from collections import Counter
from itertools import product
C = tuple("ROYGBV")
pairs = tuple(product(C, repeat=2))

def lift(p, reverse=False):
    a, b = p
    upper = ((a,b), (b,a))
    return (a, b, *(upper[::-1] if reverse else upper))

def different(p, q):
    return sum(i != j for i, j in zip(p, q))

for reverse in [False, True]:
    rows = [lift(p,reverse) for p in pairs]
    counts = Counter()
    for x, y in product(rows,repeat=2):
        k = different(x[:2],y[:2])
        d = different(x,y)
        counts[d] += 1
        assert d == k + 2*(k > 0)
        assert (x[2] == y[2]) == (x[3] == y[3]) == (x == y)
    assert counts == {0:36,3:360,4:900}
    cases = Counter()
    for x, u_new in product(rows, pairs):
        a, b = x[:2]
        c, d = u_new[::-1] if reverse else u_new
        solutions = [y for y in rows if y[1]==b and y[2]==u_new]
        assert solutions == ([lift((c,b),reverse)] if d == b else [])
        if not solutions: cases['inconsistent'] += 1
        elif solutions[0] == x: cases['unchanged'] += 1
        else: 
            y = solutions[0]
            assert y[0] == c != a and y[3] == u_new[::-1] != x[3]
            cases['changed'] += 1
    assert cases == {'inconsistent':1080,'unchanged':36,'changed':180}
    print('Reversed', reverse, 'discrepancies', sorted(counts.items()),
          'fixed t, proposed exact u output', sorted(cases.items()))

# ER153 §2–4 quartet diagnostic only. The additional charts are not R01 data.
from itertools import combinations
charts = ('stuw', '01vW', '1sux', '0tuy') # w,W,x,y stand for the remaining filled corners
edges = {frozenset(e) for chart in charts for e in combinations(chart,2)}
def star(ds):
    return {e for e in edges if set(ds) & e}
assert len(edges) == 22
assert {i:len(star(i)) for i in ('u','s','su','su0')} == {'u':7,'s':5,'su':11,'su0':16}
assert frozenset('1s') in star('su') and frozenset('0t') not in star('su')
print('Chart quartet, all within-chart diagonals present',len(edges),'rows')
for i in ('u','s','su','su0'):
    print(i,sorted(''.join(sorted(e)) for e in star(i)))

# ER153 single ordered-value comparison at u, labels only.
def matches(a,b,c,d):
    return (a,b)==(a,d)==(c,b)
cuts = [z for z in product(C,repeat=4) if matches(*z)]
assert len(cuts)==36 and all(a==c and b==d for a,b,c,d in cuts)
assert all(z==z1 for z,z1 in product(cuts,repeat=2) if z[2:]==z1[2:])
change_s_alone_in_A = [(z,z1) for z,z1 in product(cuts,repeat=2) if z[0]!=z1[0] and z[1]==z1[1]]
assert len(change_s_alone_in_A)==180
assert all(z[2]!=z1[2] and z[3]==z1[3] for z,z1 in change_s_alone_in_A)
print('Pointwise u requires coordinated s and b0 label changes in all',len(change_s_alone_in_A),'comparisons with s changed and t fixed')

# The common comparison if only the ordered color pair (p,q) is visible.
# The first branch fixes t=q, the second t=p. Do not assume both occur.
for p,q in pairs:
    free_left={(a,q) for a in C}
    free_right={(p,b) for b in C}
    assert free_left & free_right == {(p,q)}
print('PASS Only the old raw pair lies in both fixed-t target sets, for all 36 raw inputs.')

# Check every comparison, with reversed values on each second profile.
# W is the B companion. B need not have an upper occurrence at u.
def decorate(cut):
    a,b,c,d=cut
    assert matches(*cut)
    return dict(zip('st01uwxyvW',(a,b,c,d,(a,b),(b,a),(d,a),(b,c),(c,d),(d,c))))
sets=Counter()
for old,new in change_s_alone_in_A:
    a,b,c,d=old
    e,_,f,_=new
    assert e==f and not matches(e,b,c,d) and not matches(a,b,f,d)
    ini,fin=map(decorate,(old,new))
    changed=frozenset(i for i in ini if ini[i]!=fin[i])
    assert changed==frozenset('s0uwxyvW')
    assert set(ini)-changed=={'t','1'}
    assert len(star('s0'))==11 and len(star('s0u'))==16
    assert star(changed)==edges
    sets[changed]+=1
assert list(sets.values())==[180]
print('PASS Strict quartet, 180 s changes at fixed t. No serial resolved intermediate. 2 lower plus 6 upper records change. The conditional R34 star unions have sizes 11, 16, 22.')

