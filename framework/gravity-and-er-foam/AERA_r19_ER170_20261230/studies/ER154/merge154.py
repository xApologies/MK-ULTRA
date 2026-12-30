"""Finite endpoint replay. Complete subword assumption on five known events.
All synthetic endpoint order reports are tried, including reports on no
global path. No report here is an assertion about an actual P1 occurrence.
"""
from itertools import product, permutations
from collections import Counter
from functools import lru_cache

def compatible_orders(site_of, records):
    # Require a complete event list per declared log, known event slots
    # and one occurrence per distinct ID, including repeated visits.
    predecessors={i:set() for i in site_of}
    for edge,w in records.items():
        required={i for i,x in site_of.items() if x in edge}
        if required!=set(w) or len(w)!=len(required):
            return 0
        for i,j in zip(w,w[1:]):
            predecessors[j].add(i)
    @lru_cache(None)
    def ways(left):
        if not left:return 1
        return sum(ways(left-{i}) for i in left if left.isdisjoint(predecessors[i]))
    return ways(frozenset(site_of))

slots=('s','t','b0','b1','u')
one=dict(enumerate(slots))
spokes=tuple(('u',x) for x in slots if x!='u')
mixed=(('b1','s'),('b0','t'))
hosts=(('s','t'),('b0','b1'))
for E in (spokes,spokes+mixed,spokes+mixed+hosts):
    def report(w):
        return tuple(tuple(i for i in w if one[i] in e) for e in E)
    empirical=Counter(report(w) for w in permutations(one))
    possible=[tuple(permutations(i for i,x in one.items() if x in e)) for e in E]
    sizes=Counter()
    for obs in product(*possible):
        k=compatible_orders(one,dict(zip(E,obs)))
        assert k==empirical[obs]
        sizes[k]+=1
    print('PASS',len(E),'logs. Possible report families grouped by number of global words:',dict(sorted(sizes.items())))
# Exhaustive realizability check with repeated visits on attained reports.
sites=dict(enumerate(slots+('s','u')))
for E in (spokes,spokes+mixed,spokes+mixed+hosts):
    expected=Counter(tuple(tuple(i for i in w if sites[i] in e) for e in E)
                     for w in permutations(sites))
    for obs,k in expected.items():assert compatible_orders(sites,dict(zip(E,obs)))==k
    logs=dict(zip(E,next(iter(expected))))
    first=E[0]
    assert not compatible_orders(sites,{**logs,first:logs[first][1:]})
    assert not compatible_orders(sites,{**logs,first:logs[first][:1]+logs[first]})
print('PASS Acyclicity decoder on repeated visits matches every attained report. Missing and duplicated IDs are rejected.')
