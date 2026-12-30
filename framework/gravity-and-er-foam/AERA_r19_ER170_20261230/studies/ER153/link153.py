"""Conditional word recovery for the six filled neighbors of q.
One distinct earlier occurrence per arm. Each chart sees the subword on
its arms, deleting all others. Comparisons of actual profiles do not
establish any such event. No physical timing or partial maps assumed.
"""
from collections import Counter,defaultdict
from itertools import combinations,product,permutations
arms=(('s','b0'),('t','b1'),('u','v'))
V=tuple(x for e in arms for x in e)
E=tuple(e for e in combinations(V,2) if e not in arms)
tri=tuple(product(*arms))
assert len(tri)==8 and len(E)==12
for q in product((1,2),repeat=3):
    sites={name:tuple(v+(1 if j else -1)*(i==axis) for i,v in enumerate(q))
           for axis,pair in enumerate(arms) for j,name in enumerate(pair)}
    # Exchange u and v to make u the +z neighbor.
    sites['u'],sites['v']=sites['v'],sites['u']
    cover=[]
    for origin in product(range(3),repeat=3):
        def contains(x):
            return all(0<=a-b<=1 for a,b in zip(x,origin))
        subset=tuple(x for x in V if contains(sites[x]))
        if contains(q):cover.append(subset)
        assert any(set(subset)<=set(t) for t in tri)
    assert set(cover)==set(tri)
print('PASS Full cover, all eight placements. No byte sees opposite arms. The eight central bytes see exactly the eight triples of the six-vertex octahedron.')

def bits(w,pairs):
    return tuple(w.index(l)>w.index(r) for l,r in pairs)
words=tuple(permutations(V))
fibers=defaultdict(list)
for w in words:
    fibers[bits(w,E)].append(w)
orders=Counter()
for pattern in product((False,True),repeat=len(E)):
    directed={e[::-1] if flip else e for e,flip in zip(E,pattern)}
    def check(T):
        return any(all((a,b) in directed for a,b in combinations(w,2)) for w in permutations(T))
    if not all(check(T) for T in tri):continue
    # Each chart order is forced by its comparisons. Repeated comparisons agree.
    W=fibers.get(pattern,[])
    orders[len(W)]+=1
    # A directed four-cycle on any two complete opposite pairs obstructs extension.
    cyclic=[]
    for a,b in combinations(arms,2):
        v=a+b
        if all(sum((x,y) in directed for y in v)==1 for x in v):
            cyclic.append(v)
    assert len(cyclic)==int(not W)
    for w in W:
        k=sum(abs(w.index(i)-w.index(j))==1 for i,j in arms)
        assert len(W)==2**k
assert orders=={0:24,1:240,2:144,4:36,8:6}
assert sum(len(w) for w in fibers.values())==720
print('PASS 4096 comparison patterns, 450 locally consistent. Counts by global word multiplicity:',dict(sorted(orders.items())))
print('PASS Each of 24 obstructed patterns has one cyclic opposite-pair square. All 720 words are recovered up to adjacent swaps of opposite-arm neighbors.')
for k in range(4):
    for R in combinations(arms,k):
        counts=Counter(bits(w,E+R) for w in words)
        assert max(counts.values())==2**(3-k)
    print('PASS',k,'extra opposite-arm comparisons give',len(counts),'distinct observations, largest fiber',max(counts.values()))

