"""ER148. Exact interior anchors as a conditional comparison between R16 and R37.
Assumes a fully occupied pair, exact anchors before AND after, no null assigned.
No claim that the coarse labels are the actual fine state. Standard Python.
"""
from itertools import product
from collections import Counter
anchors=range(1,7)
cells=list(product(anchors,repeat=2))
count=Counter()
forward=Counter()
dists=Counter()
forced={}
def dist(a,b):
    d=abs(a-b)
    return min(d,6-d)
def length(x,y):
    return sum(dist(a,b) for a,b in zip(x,y))
primitive={(u,v) for u,v in product(cells,repeat=2) if length(u,v)==1}
assert len(primitive)==144
for i,j in cells:
    x=i,j
    viable={y for y in cells if y!=x and sum(y)==sum(x)}
    M=min(i-1,6-j)
    K=min(j-1,6-i)
    assert viable=={(i-m,j+m) for m in range(-K,M+1) if m}
    assert len(viable)==M+K==min(i+j-2,12-i-j)
    assert all((x,y) not in primitive for y in viable)
    assert sum(y[0]<i for y in viable)==M
    count[M+K]+=1
    forward[M]+=1
    for y in viable:
        m=abs(i-y[0])
        assert length(x,y)==2*min(m,6-m)
        dists[length(x,y)]+=1
    if len(viable)==1:
        forced[x]=next(iter(viable))
assert count=={0:2,1:4,2:6,3:8,4:10,5:6}
assert forward=={0:11,1:9,2:7,3:5,4:3,5:1}
assert dists=={2:52,4:40,6:18}
assert forced=={(1,2):(2,1),(2,1):(1,2),(5,6):(6,5),(6,5):(5,6)}
print("PASS R16 under exact anchor locking. 110 nonzero directed changes, 55 each way. None among the 144 elementary R37 edges.")
print("PASS R37 shortest distances (crossings: count)",dict(sorted(dists.items())))
print("PASS unique nonzero scalar successor for one isolated pair in 4/36 cells, or 9/36 given donor direction.")
