"""ER154. Fixed-frame parity geometry tests.
Hypotheses differ across the induced-site, observed-side and generated-cover
models. All use ordinary unit steps in the chart. No native activation,
equivalence, radius access, or R34 binding is postulated.
"""
from itertools import product, permutations, combinations
from collections import Counter

def add(*args):return tuple(map(sum,zip(*args)))
def neg(a):return tuple(-x for x in a)
def grid(A):return set(product(A,repeat=3))
def cube(o):return {add(o,a) for a in grid((0,1))}
def edge(i,j):return frozenset((i,j))
def sides(V):return {edge(i,j) for i,j in combinations(V,2) if sum(abs(a-b) for a,b in zip(i,j))==1}
def neighbors(G,p):return {j for e in G if p in e for j in e if p!=j}
def view(G,P,k):
    V=set(P)
    for _ in range(k):
        V.update(set().union(*(neighbors(G,x) for x in V)))
    return V,{e for e in G if e<=V}
def subsets(S):
    for k in range(len(S)+1):
        for T in combinations(S,k):yield frozenset(T)
def project(G,S):return {e for e in G if e&S}

q=(0,0,0)
s,t,u=(0,-1,0),(1,0,0),(0,0,1)
c,d,v=neg(s),neg(t),neg(u)
A,B,X,Y=cube(s),cube((-1,0,-1)),cube((-1,-1,0)),cube(q)
orig=A|B
patch=orig|X|Y
arms={s,t,c,d,u}
nx,mx,fx=add(s,d),add(d,u),add(s,d,u)
ny,my,fy=add(t,c),add(c,u),add(t,c,u)
nulls={nx,mx,ny,my}
far={fx,fy}
assert patch-orig==nulls|far
G=sides(patch)
added=G-sides(orig)
assert G==sides(A)|sides(B)|sides(X)|sides(Y)
delta={i:neighbors(G,i)-neighbors(sides(orig),i) for i in arms}
assert delta=={s:{nx},t:{ny},c:{ny,my},d:{nx,mx},u:{mx,my}}
assert len(added)==14 and len(project(added,arms))==8
assert added-project(added,arms)=={edge(i,j) for i,J in [(fx,(nx,mx,add(s,u))),(fy,(ny,my,add(t,u)))] for j in J}
print('PASS Fixed frame. New neighbors at s,t,b0,b1,u have counts 1,1,2,2,2. Eight arm sides plus six far sides extend the patch.')

# Presence or absence of each extra site is independent in this test.
# Assume all unit edges between present sites. Observations are exact and tagged.
def read(G,T):return frozenset(project(G,T))
potential=[sides(orig|W) for W in subsets(nulls|far)]
supports=[T for T in subsets(arms) if len({read(J,T) for J in potential})==16]
assert len(supports)==13 and min(map(len,supports))==2
assert [S for S in supports if len(S)==2]==[{d,c}]
for T in subsets(arms):
    exposed=nulls & set().union(*(neighbors(G,j) for j in T))
    assert len({read(J,T) for J in potential})==2**len(exposed)
    assert (T in supports)==all(T&set(a) for a in [(s,d),(d,u),(u,c),(c,t)])
    assert len({read(sides(patch-F),T) for F in subsets(far)})==1
for T in subsets(arms):
    # In the free-side version the eight missing arm sides may vary independently.
    assert len({read(J,T) for J in subsets(project(added,arms))})==2**sum(len(delta[i]) for i in T)
print('PASS Induced-site test: unique minimum one-hop centers b0,b1 recover the four null-presence flags. Even all five one-hop lists miss both far fills. Independent side flags need all five centers.')

# Each radius-two observation returns the graph induced by its own ball.
# There is no inferred edge between vertices seen only in different views.
Vq,Eq=view(G,{q},2)
Vu,Eu=view(G,{u},2)
assert (patch-Vu)=={nx,ny,add(s,t),add(c,d),add(c,v),add(d,v),add(c,d,v)}
assert far<=Vu and not ({nx,ny}&Vu)
assert orig|Vq|Vu==patch and added-(Eq|Eu)=={edge(nx,fx),edge(ny,fy)}
covers=[]
for T in subsets(arms):
    seen=set().union(*(view(G,{i},2)[1] for i in T))
    hit=len(T&{s,d,u})>=2 and len(T&{t,c,u})>=2
    assert (added<=seen)==hit
    if hit:covers.append(T)
assert min(map(len,covers))==3
assert set(k for k in covers if len(k)==3)=={frozenset([u,l,r]) for l in (s,d) for r in (t,c)}
print('PASS Radius two at u includes both new fills but misses both opposite lower nulls. q and u together miss exactly the two opposite vertical sides. Four minimum three-arm choices see all new sides, u plus one arm on each mixed pair.')

# Other common-axis assignments with opposite octants.
orient=Counter()
full=sides(grid((-1,0,1)))
for b0,b1,partner in permutations((neg(s),neg(t),neg(u))):
    check=lambda i,j:len(neighbors(full,i)&neighbors(full,j))==2
    x=check(s,b1) and check(b1,u)
    y=check(t,b0) and check(b0,u)
    assert x==(b1==neg(t)) and y==(b0==neg(s))
    if x and y:assert partner==neg(u)
    orient[x,y]+=1
assert orient=={(True,True):1,(True,False):1,(False,True):1,(False,False):3}
print('PASS Six opposite-octant assignments: one supports both oriented chart geometries at u, one X alone, one Y alone and three neither.')

# Optional generating-cover test. A selected set of unit cubes covers all
# sites and the observable graph is exactly the union of its unit sides.
origins=grid(range(3))
required=grid((0,2))
CS={i:sides(cube(i)) for i in origins}
all_sides=set.union(*CS.values())
forced=Counter()
forced_arms=Counter()
for p in grid((1,2)):
    pos=lambda r:add(p,r)
    targets=[pos((-1,-1,0)),p]
    always=required|{pos(s),pos((-1,0,-1))}
    needed={frozenset(map(pos,e)) for e in added}
    selected=set(map(pos,arms))
    open_set=set()
    arm_set=set()
    for h in targets:
        others=set.union(*(CS[i] for i in origins-{h}))
        exclusive=needed-others
        corner=pos(fx if h==targets[0] else fy)
        n=sum(a in (0,3) for a in corner)
        assert (h in always)==(n==3)
        assert len(exclusive)==n*(n-1)//2
        assert not project(all_sides-others,selected)
        if h in always or exclusive:open_set.add(h)
        if h in always:arm_set.add(h)
    # Simultaneous omission is possible whenever no relevant side requires
    # its individual chart. Their only mutual side is already on A.
    for necessary,obs in [(open_set,needed),(arm_set,project(all_sides,selected))]:
        maxcover=(origins-set(targets))|necessary
        assert always<=maxcover and obs<=set.union(*(CS[i] for i in maxcover))
    forced[len(open_set)]+=1
    forced_arms[len(arm_set)]+=1
assert forced=={0:2,1:4,2:2} and forced_arms=={0:6,1:2}
print('PASS Unit-cover-generated graph. Even full-grid arm lists force both charts in no placement. All 14 added sides force neither, one, or both in respectively 2, 4, or 2 placements.')
