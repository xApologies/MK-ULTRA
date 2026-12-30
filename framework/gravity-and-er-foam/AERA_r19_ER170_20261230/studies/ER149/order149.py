"""Finite tests of chronology as a necessary domain check on a two-origin relay.
All acts are distinct. No older origin, splitting, return, or FIFO rule.
These comparisons do not license serial motion through an empty-state null.
"""
from itertools import combinations,permutations,product
from collections import Counter
# Inputs 0,1. Outputs 2,3. Edges mean strict precedence when testing a proposal.
E=tuple(range(4))
D={(0,2),(1,3)}
C={(0,3),(1,2)}
def closure(r):
    s=set(r)
    for k in E:
        s.update({(i,j) for i in E for j in E if (i,k) in s and (k,j) in s})
    return frozenset(s)
def acyclic(r):return not any((i,i) in r for i in E)
def precedence(order): return frozenset(combinations(order,2))
whole={precedence(w) for w in permutations(E)}
ans=Counter()
for o in whole:
    ans[D<=o,C<=o]+=1
assert ans=={(False,False):16,(False,True):2,(True,False):2,(True,True):4}
# For partial orders, admission as an extension differs from being attested.
partial=set()
for p in product((-1,0,1),repeat=6):
    raw={pair[::s] for s,pair in zip(p,combinations(E,2)) if s}
    r=closure(raw)
    if acyclic(r):partial.add(r)
assert len(partial)==219
possible=Counter()
entailed=Counter()
for r in partial:
    exts=[o for o in whole if r<=o]
    assert exts
    ext,force=[],[]
    for template in D,C:
        ext.append(acyclic(closure(r|template)))
        force.append(template<=r)
        assert ext[-1]==any(template<=o for o in exts)
        assert force[-1]==all(template<=o for o in exts)
    possible[tuple(ext)]+=1
    entailed[tuple(force)]+=1
print('PASS 24 total orders. Neither, direct only, crossed only, both:',*[ans[k] for k in ((0,0),(1,0),(0,1),(1,1))])
order_keys=((0,0),(1,0),(0,1),(1,1))
assert [possible[k] for k in order_keys]==[83,30,30,76]
assert [entailed[k] for k in order_keys]==[188,11,11,9]
for label,data in [('compatible',possible),('precedence already present',entailed)]:
    print('PASS 219 partial orders.',label+'. Neither, direct only, crossed only, both:',*[data[k] for k in ((0,0),(1,0),(0,1),(1,1))])
# Any total order of n inputs and n outputs, n<=6. Forget their names as labeling
# each side by its occurrence order preserves the matching count.
for n in range(1,7):
    for arrivals in combinations(range(2*n),n):
        departures=tuple(j for j in range(2*n) if j not in arrivals)
        choices=[sum(i<j for i in arrivals)-k for k,j in enumerate(departures)]
        count=1
        for m in choices:count*=max(0,m)
        exact=sum(all(i<j for i,j in zip(P,departures)) for P in permutations(arrivals))
        assert count==exact
        assert (count==1)==(arrivals==tuple(range(0,2*n,2)))
print('PASS matching count and uniqueness for every serial input/output shape through six pairs.')
