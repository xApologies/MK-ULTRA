"""CRD control vs later parity. A/B exchange is ONLY a conditional diagnostic.
No seam, byte reorientation, event or ER relation is assigned to Genesis."""
from itertools import product, combinations
from collections import Counter
def xyz(k):
    return tuple(product(range(k), repeat=3))
def byte(v):
    return tuple(i//2 for i in v)
def parity(v):
    return sum(v)%2
def control(v):
    return 1 ^ parity(byte(v)) ^ parity(v)
def neighbor(x,y):
    return sum(abs(i-j) for i,j in zip(x,y))==1
V=xyz(4)
B=xyz(2)
E=[(x,y) for x,y in combinations(V,2) if neighbor(x,y)]
edges=[(x,y) for x,y in combinations(B,2) if neighbor(x,y)]
N={v:{w for w in V if neighbor(v,w)} for v in V}
assert len(E)==144 and len(edges)==12
pairs=Counter(tuple(sorted((control(i),control(j)))) for i,j in E)
assert pairs=={(0,1):96,(0,0):24,(1,1):24}
assert all((byte(x)==byte(y))==(control(x)!=control(y)) for x,y in E)
assert all(sum(control(v) for v in N[q])==3 for q in V if control(q)==0)
Q=[v for v in V if len(N[v])==6]
assert len(Q)==8 and all(control(q)==0 for q in Q)
for q in Q:
    assert all((parity(v)^parity(q))==1 for v in N[q])
print('PASS CRD alternating control. 144 primitive edges include 96 unlike, 24 null-null, 24 fill-fill. No null has more than three filled neighbors. In the uniform parity comparison all neighbors toggle.')
# Diagnostic exchange of each byte A <-> B, without assuming that a
# reorientation variable must physically act this way.
whole=[]
local=Counter()
for raw in product((0,1),repeat=8):
    x=dict(zip(B,raw))
    state={v:control(v)^x[byte(v)] for v in V}
    f={(i,j):x[i]^x[j] for i,j in edges}
    ok=all(state[i]!=state[j] for i,j in E)
    assert ok==all(f.values())
    if ok:
        assert len({parity(v)^state[v] for v in V})==1
        whole.append(raw)
    for q in Q:
        r=byte(q)
        local_ok=state[q]==0 and all(state[y]==1 for y in N[q])
        assert local_ok==(x[r]==0 and all(x[z]==1 for z in B if neighbor(r,z)))
        if local_ok:local[q]+=1
assert len(whole)==2 and all(sum(x)==4 for x in whole)
assert len(local)==8 and set(local.values())=={16}
print('PASS Conditional whole-byte complementation. 16 of 256 patterns per interior q give its six filled neighbors with null q. Two patterns alternate every primitive edge, each complementing four bytes. This assigns no activation.')

# The fixed-frame requirements, conditional on a full grid, with only
# byte complements free. None of these flags is chosen for the system.
def move(q,r):return tuple(a+b for a,b in zip(q,r))
table=[]
for q in Q:
    A,Bhost,X,Y=({move(move(q,o),r) for r in B} for o in ((0,-1,0),(-1,0,-1),(-1,-1,0),(0,0,0)))
    host=A|Bhost
    patch=host|X|Y
    far={move(q,r) for r in ((-1,-1,1),(1,1,1))}
    layers=(host,patch-far,patch)
    counts=[]
    extensions=[]
    for T in layers:
        J={byte(p) for p in T}
        root=byte(q)
        expected={j:parity(j)^parity(root) for j in J}
        ext=set()
        for raw in product((0,1),repeat=8):
            x=dict(zip(B,raw))
            ok=all(control(p)^x[byte(p)]==parity(p)^parity(q) for p in T)
            assert ok==all(x[j]==expected[j] for j in J)
            assert ok==(x[root]==0 and all(x[i]!=x[j] for i,j in edges if i in J and j in J))
            if ok:ext.add(raw)
        assert len(ext)==2**(8-len(J))
        counts.append(len(J))
        extensions.append(ext)
    assert extensions[2]<=extensions[1]<=extensions[0]
    assert (extensions[2]==extensions[0])==(counts[-1]==counts[0])
    table.append(tuple(counts))
    print('PASS q='+''.join(map(str,q)),'byte counts',counts,'extensions',list(map(len,extensions)))
assert table==[(5,7,8),(5,6,6),(8,8,8),(5,5,5),(5,7,7),(8,8,8),(5,7,8),(5,6,6)]
print('PASS In three of eight placements host occupancy forces patch occupancy. In two, the four extra nulls and the hosts still leave far occupancy undetermined.')

