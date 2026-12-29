"""Finite ER105 comparison under the R13 / Q2 address identification.
No transport rule, physical sector, or symmetry quotient is assumed.
The reference graph is the 1-skeleton, without filling its four cycles.
"""
from collections import Counter, defaultdict
from itertools import combinations, product

def perimeter(q):
    row,col=q
    return ((0,1),(3,2))[row][col]

def adj(a,b): return sum(u!=v for u,v in zip(a,b))==1
def outer(q):return (1-q[0],q[1])
def inner(q):return (q[0],1-q[1])
def local(q,v): return inner(q) if v%2 else q # R -> common L chart
def null(q,v): return sum(q)%2!=v%2
def port(v,k):return (v,local((k,1-k),v)) # same upper/lower convention for L/R

corners=set(product(range(2),repeat=2))
for v,q in product(range(4),corners):
    assert outer(inner(q))==inner(outer(q))
    assert null(q,v)==null(outer(inner(q)),v)
    assert null(q,v)!=null(outer(q),v)
    assert null(q,v)!=null(inner(q),v)
    if null(q,v):
        assert (v,q)==port(v,q[0])
        assert (v,outer(inner(q)))==port(v,1-q[0])

seams=[(port(v,v%2),port((v+1)%4,v%2)) for v in range(4)] # A B C D
assert len(set(sum(seams,())))==8
edges=[((v,a),(v,b)) for v in range(4) for a,b in combinations(sorted(corners),2) if adj(a,b)]
assert len(edges)==16 and all(null(a,v)!=null(b,w) for (v,a),(w,b) in edges)
# Both endpoints would need realized states for a two-tile kernel.
assert not any(not null(a,v) and not null(b,w) for (v,a),(w,b) in edges)
quotient={u:j for j,seam in enumerate(seams) for u in seam}
Q=lambda x:quotient.get(x,x)
q_edges=[(Q(u),Q(v)) for u,v in edges]
assert all(local(a,v)==local(b,w) for (v,a),(w,b) in seams)
assert all(Q((v,outer(inner(a))))!=Q((w,outer(inner(b)))) for (v,a),(w,b) in seams)

def enumerate_simple(graph):
    """Return undirected edge sets of cycles. Repeated starts and orientations are forgotten."""
    by_vertex=defaultdict(set)
    for x,y in graph:
        by_vertex[x].add(y)
        by_vertex[y].add(x)
    cycles=set()
    def walk(path):
        for y in by_vertex[path[-1]]:
            if y==path[0] and len(path)>2:
                cycles.add(frozenset(frozenset(e) for e in zip(path,path[1:]+path[:1])))
            elif y not in path:walk(path+[y])
    for x in by_vertex:walk([x])
    reached={next(iter(by_vertex))}
    for _ in by_vertex:reached |= set().union(*(by_vertex[x] for x in reached))
    assert len(reached)==len(by_vertex)
    return len(reached),len(graph),len(graph)-len(reached)+1,Counter(map(len,cycles))

for graph,target in [(edges+seams,(16,20,5,{4:4,12:16})),(q_edges,(12,16,5,{4:4,8:16}))]:
    result=enumerate_simple(graph)
    assert result==target
    print('vertices, edges, cycle rank, simple cycles by length:',result)

def step(a,b):return {1:1,3:-1}[(perimeter(b)-perimeter(a))%4]
laps=Counter()
symmetric=Counter()
for choice in product((outer,inner),repeat=4):
    path=[]
    for v,f in enumerate(choice):
        _,a=seams[(v-1)%4][1]
        _,b=seams[v][0]
        path.extend([(v,a),(v,f(a)),(v,b)])
        assert not null(f(a),v) and adj(f(a),b)
    assert len(set(path))==12
    assert len(set(map(Q,path)))==8
    projection=[local(a,v) for v,a in path if not null(a,v) or (v,a)==seams[v][0]]
    distance=sum(step(a,b) for a,b in zip(projection,projection[1:]+projection[:1]))
    assert distance%4==0
    laps[distance//4]+=1
    if choice[:2]==choice[2:]:symmetric[distance//4]+=1
assert laps=={-2:1,-1:4,0:6,1:4,2:1}
assert symmetric=={-2:1,0:2,2:1}
print('common-chart winding, forward laps:',dict(sorted(laps.items())))
print('common-chart winding, also preserving local address under half-lap:',dict(sorted(symmetric.items())))

# A conditional reversible lift on the two occupied anchor choices.
# The common chart sends both occupied diagonals to TL and BR.
def period(start,flips):
    a=start
    for t in range(8):
        a ^= flips[t%4]
        if t%4==3 and a==start: return t+1
    raise AssertionError('two-lap return expected')

counts=Counter()
for flips in product((0,1),repeat=4):
    for start in (0,1):
        assert period(start,flips)==(8 if sum(flips)%2 else 4)
    counts[period(0,flips)]+=1
    for switches in product((0,1),repeat=4):
        rechart=tuple(flips[j]^switches[j]^switches[(j+1)%4] for j in range(4))
        assert sum(rechart)%2==sum(flips)%2
assert counts=={4:8,8:8}
print('reversible seam tables by first anchor-return length:',dict(sorted(counts.items())))

# Reflection ρ_i at every seam identifies the same anchor in the common chart.
for anchor in ((0,0),(1,1)):
    projection=[]
    for v in range(4):
        _,head=seams[v][0]
        projection.extend([anchor,local(head,v)])
        assert not null(local(anchor,v),v)
        assert inner(local(anchor,v))==local(anchor,(v+1)%4)
    assert sum(step(a,b) for a,b in zip(projection,projection[1:]+projection[:1]))==0
print('reflection comparison: two lifts with zero common-chart winding')
magnitudes=Counter()
for flips in product((0,1),repeat=4):
    if sum(flips)%2: continue
    windings=[]
    for start in (0,1):
        a=start
        projection=[]
        for v in range(4):
            _,head=seams[v][0]
            projection.extend([(a,a),local(head,v)])
            a ^= flips[v]
        assert a==start
        distance=sum(step(a,b) for a,b in zip(projection,projection[1:]+projection[:1]))
        assert distance%4==0
        windings.append(distance//4)
    assert windings[0]==-windings[1]
    magnitudes[abs(windings[0])]+=1
    assert (abs(windings[0])==2)==all(flips)
assert magnitudes=={0:3,1:4,2:1}
print('anchor-returning seam tables by absolute common-chart winding:',dict(sorted(magnitudes.items())))
