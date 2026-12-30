"""ER152 | Visibility of candidate R37 moves under the R61 toy mean.
No assertion that R47 uses this quotient as its admission condition.
"""
from collections import Counter
from itertools import product
P=tuple(product(range(1,7), repeat=2))
D=((1,0),(-1,0),(0,1),(0,-1))
def y(p):
    return sum(p)//2
def step(p,d):
    return tuple((x+dx-1)%6+1 for x,dx in zip(p,d))
visible={p:{d for d in D if y(step(p,d))!=y(p)} for p in P}
assert sum(map(len,visible.values()))==84
assert Counter(map(len,visible.values()))=={2:25,3:10,4:1}
for m in range(1,7):
    fiber=[p for p in P if y(p)==m]
    common=set.intersection(*(visible[p] for p in fiber))
    assert common==(set(D) if m==6 else set())
    assert set.union(*(visible[p] for p in fiber))==set(D)
print('PASS R61 mean changes on 84 of 144 R37 crossings. Respectively 25, 10 and 1 starts show 2, 3 and 4 directions.')
print('PASS Every R61 readout permits all four changes somewhere in its fiber. No direction is visible throughout a fiber at 1 through 5. At 6 all four are visible.')
