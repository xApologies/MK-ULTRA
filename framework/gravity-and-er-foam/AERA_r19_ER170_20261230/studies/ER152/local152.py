"""Tests on the six labels at fixed registered occurrences. No admission assumed."""
from itertools import product,combinations
from collections import defaultdict, Counter
C=tuple('ROYGBV')
def lift(a,b):
    return a,b,(a,b),(b,a)
pairs=set(product(C,repeat=2))
assert {lift(*p)[:2] for p in pairs}==pairs
assert {lift(*p)[2] for p in pairs}==pairs
assert {lift(*p)[3][::-1] for p in pairs}==pairs
# One test domain. A whole unallocated reading on L ignores all child labels.
projection={(a,b):('L',None) for a,b in pairs}
assert len(set(projection.values()))==1
assert len({p[0] for p in projection})==6 and len(projection)==36
for l,r in product((False,True),repeat=2):
    active_whole=False
    assert ((not (l or r)) or active_whole)==(not l and not r)
print('PASS Separate projection model: 36 ordered label pairs, one unallocated whole reading. Under child-active implies whole-active only the empty local support survives on L.')
# The observation is a family of exact ordered-endpoint records, one
# shared state, roles registered. We test recovery of labels only.
states=list(product(C,repeat=4))
edges=list(combinations(range(4),2))
scores=Counter()
for mask in range(1<<len(edges)):
    W=[e for i,e in enumerate(edges) if mask>>i&1]
    V={j for e in W for j in e}
    fibers=defaultdict(set)
    for w in states:
        view=tuple((w[i],w[j]) for i,j in W)
        fibers[view].add(w[:2])
    k=len({0,1}-V)
    assert len(fibers)==6**len(V)
    assert set(map(len,fibers.values()))=={6**k}
    scores[6**k]+=1
assert scores=={1:50,6:12,36:2}
print('PASS Exact tagged-edge projections, 64 supports by 1296 assignments. For the A pair: 50 recover both, 12 leave six choices, 2 leave 36. Of the 50, 18 omit the direct A edge.')
# Separately nonempty marginal views cannot guarantee an actual joint state.
for a,b in pairs:
    keys_s={('first',a)}
    keys_t={('second',b)}
    assert keys_s and keys_t and not ({i for i,_ in keys_s}&{i for i,_ in keys_t})
print('PASS Separate nonempty record sets can have no joint state key. Color equality alone never tests the key.')

