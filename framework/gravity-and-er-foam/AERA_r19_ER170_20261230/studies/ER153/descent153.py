"""Finite checks under a fixed frame, a cover by elementary unit cubes
and in the last test a restriction by deletion of distinct letters.
No new chart is declared active and no event is performed."""
from itertools import product,permutations
from collections import Counter

def vec(k):
    return list(product(k,repeat=3))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def cube(a):
    return {add(a,b) for b in vec((0,1))}
sites=set(vec(range(4)))
origins=set(vec(range(3)))
required=set(vec((0,2)))
for corner in vec((0,3)):
    on=[a for a in origins if corner in cube(a)]
    assert len(on)==1 and on[0] in required
assert set.union(*(cube(a) for a in required))==sites
assert len(origins-required)==19
print('PASS Corner coverage forces eight charts. Their union covers all 64 positions. Nineteen are optional for point coverage.')
totals=Counter()
for q in vec((1,2)):
    def off(x,y,z=0):
        return add(q,(x,y,z))
    u=off(0,0,1)
    s,t,c,d=off(0,-1),off(1,0),off(0,1),off(-1,0)
    centers={'A':s,'B':off(-1,0,-1),'X':off(-1,-1),'Y':q}
    present=set(centers.values())&required
    assert len(present)<=1
    totals.update([''.join(k for k,v in centers.items() if v in required) or 'none'])
    A,B,X,Y=map(cube,centers.values())
    assert A&B=={q} and X&Y=={q,u}
    patch=A|B|X|Y
    realized={x for x in sites if (sum(x)-sum(q))%2}
    assert (len(A|B),len(patch),len(realized&patch))==(15,21,10)
    assert X-(A|B)=={off(-1,-1),off(-1,-1,1),off(-1,0,1)}
    assert Y-(A|B)=={off(1,1),off(1,1,1),off(0,1,1)}
    for key,edge in [('X',{s,d}),('Y',{t,c})]:
        a=centers[key]
        assert {x for x in origins if edge<=cube(x)}=={a,add(a,(0,0,-1))}
assert totals=={'A':1,'B':1,'X':1,'Y':1,'none':4}
print('PASS Eight interior placements. The contact has 15 addresses, the patch 21 with ten fills. Both mixed pairs have an opposite-face chart in the full cover.')

# A radius test on induced unit-side graphs, before any extra R34 or
# connection tokens. Compare a base, the patch missing the two new far
# upper fills, and the complete patch in the given frame.
from itertools import combinations
def graph(sites):
    G={x:set() for x in sites}
    for x,y in combinations(sites,2):
        if sum(abs(i-j) for i,j in zip(x,y))==1:
            G[x].add(y);G[y].add(x)
    return G
def ball(G,q,k):
    C={q}
    for _ in range(k):
        C=C.union(*(G[x] for x in C))
    return {x:G[x]&C for x in C}
for q in vec((1,2)):
    def at(x,y,z=0):return add(q,(x,y,z))
    s,t,c,d,u,v=at(0,-1),at(1,0),at(0,1),at(-1,0),at(0,0,1),at(0,0,-1)
    base=cube(s)|cube(at(-1,0,-1))
    patch=base|cube(at(-1,-1))|cube(q)
    F=patch-{at(-1,-1,1),at(1,1,1)}
    G,H,J=map(graph,(base,F,patch))
    assert G[q]==H[q]==J[q]=={s,t,c,d,u,v}
    assert ball(G,q,1)==ball(J,q,1)
    assert J[u]-G[u]=={at(0,1,1),at(-1,0,1)}
    assert len(G[u])==3 and len(J[u])==5
    assert ball(G,q,2)!=ball(J,q,2)==ball(H,q,2)
    assert set(ball(J,q,2))-set(ball(G,q,2))=={at(-1,-1),at(1,1),at(0,1,1),at(-1,0,1)}
    assert ball(J,q,3)==J and ball(H,q,3)!=J
    for a,b,corner in ((s,d,at(-1,-1)),(t,c,at(1,1))):
        assert G[a]&G[b]=={q}
        assert H[a]&H[b]==J[a]&J[b]=={q,corner}
    assert [len(ball(G,q,k)) for k in (0,1,2,3)]==[1,7,13,15]
    assert [len(ball(J,q,k)) for k in (0,1,2,3)]==[1,7,17,21]
print('PASS Radius 1 around q agrees. Radius 2 detects four added nulls but misses the two new upper fills. Radius 3 sees the full proposed chart geometry. The geometric degree at u rises from 3 to 5 in the patch.')

