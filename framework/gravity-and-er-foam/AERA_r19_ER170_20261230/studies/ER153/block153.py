"""ER153. Conditional cubical comparisons with labelled slots, no native admission assigned.
Use a 4-by-4-by-4 point grid, all 27 unit cubes available as candidate charts.
A and B are in opposite octants. B can be viewed with the ER152 signed local axes.
Profile ownership experiments using every chart use common positive axes and +z
as transverse direction, including the cube at B's location. They do not assume
that reorienting a chart is free or that a profile is its own color anchor.
"""
from itertools import product, combinations
from collections import defaultdict, Counter

def grid(n, d=3):
    return set(product(range(n), repeat=d))
def add(a,b):
    return tuple(i+j for i,j in zip(a,b))
def parity(a):
    return sum(a)%2
def slot_counts(relations, charts):
    return Counter(e for c in charts for e in relations[c])

origins=grid(3)
sites=grid(4)
cubes={a:{add(a,d) for d in grid(2)} for a in origins}
mandatory=set(product((0,2),repeat=3))
for corner in product((0,3),repeat=3):
    assert {a for a in origins if corner in cubes[a]}=={tuple(t//3*2 for t in corner)}
assert Counter(x for a in mandatory for x in cubes[a])==Counter(sites)
print('PASS Eight corner cubes are mandatory for a whole-grid cubical cover and partition all 64 sites.')
for p in range(2):
    fills={s for s in sites if parity(s)==p}
    E={a:fills&x for a,x in cubes.items()}
    assert all(len(v)==4 for v in E.values())
    pairs={a:{frozenset(t) for t in combinations(v,2)} for a,v in E.items()}
    mult=slot_counts(pairs,origins)
    assert Counter(mult.values())=={1:54,2:54}
    for pair,n in mult.items():
        x,y=pair
        k,=[i for i in range(3) if x[i]==y[i]]
        assert sum(abs(a-b) for a,b in zip(x,y))==2
        assert n==(2 if 0<x[k]<3 else 1)
    # The conditional binary support of each face is a separate variable.
    # Independence follows by putting just that one face in the global graph.
    for e in mult:
        G={a:{e}&pairs[a] for a in origins}
        assert set.union(*G.values())=={e}
        assert all((G[i]&pairs[j])==(G[j]&pairs[i]) for i,j in combinations(origins,2))
print('PASS Both filled parities have 108 distinct possible pairs on 162 local slots. Each of the 54 interior faces occurs twice, the 54 exterior faces once.')

forced=Counter()
sizes=Counter()
for q in product((1,2),repeat=3):
    def off(x,y,z=0):
        return add(q,(x,y,z))
    A,B,X,Y,Z=off(0,-1),off(-1,0,-1),off(-1,-1),q,off(-1,0)
    quad={'A':A,'B':B,'X':X,'Y':Y}
    s,t,b0,b1,u=off(0,-1),off(1,0),off(0,1),off(-1,0),off(0,0,1)
    fill={x for x in sites if parity(x)!=parity(q)}
    E={a:fill&v for a,v in cubes.items()}
    pairs={a:{frozenset(x) for x in combinations(v,2)} for a,v in E.items()}
    assert all(q in cubes[a] for a in quad.values())
    assert E[A]&E[X]=={s,u} and E[A]&E[Y]=={t,u} and E[X]&E[Y]=={u}
    assert E[A]&E[B]==set() and E[B]&E[X]=={b1} and E[B]&E[Y]=={b0}
    local=slot_counts(pairs,quad.values())
    assert len(local)==22 and Counter(local.values())=={1:20,2:2}
    assert {e for e,n in local.items() if n==2}=={frozenset((s,u)),frozenset((t,u))}
    assert len(set.union(*pairs.values())-local.keys())==86
    lower={'A':(s,t),'B':(b0,b1),'X':(b1,s),'Y':(b0,t)}
    must=mandatory|set(quad.values())
    sizes[len(must)]+=1
    for key,a in quad.items():
        edge=frozenset(lower[key])
        opposite=(a[0],a[1],2*q[2]-1-a[2])
        assert {c for c in origins if edge in pairs[c]}=={a,opposite}
        assert local[edge]==1
        if a in mandatory: forced[key]+=1
        if opposite in mandatory: forced[key+' opposite']+=1
    # On the full cover arbitrary subsets of the four lower edges can be
    # restricted from a single graph. Any required duplicate must be retained.
    for flags in product((0,1),repeat=4):
        edges={frozenset(edge) for edge,yes in zip(lower.values(),flags) if yes}
        charts={a:pairs[a]&edges for a in origins}
        assert slot_counts(charts,origins)==Counter({e:2 for e in edges})
        assert slot_counts(charts,quad.values())==Counter(edges)
    star={e for e in set.union(*pairs.values()) if u in e}
    assert all(u not in e for e in lower.values())
    assert len(star)==(12 if q[2]==1 else 8)
    assert {a for a in origins if a[2]==q[2] and u in E[a]}=={A,X,Y,Z}
    assert sum(a[2]==u[2] and u in E[a] for a in origins)==(4 if q[2]==1 else 0)
    def match(a):
        inp={x for x in E[a] if x[2]==q[2]}
        return tuple(next(x for x in inp if x[i]==u[i]) for i in range(2))
    assert [match(a) for a in (A,X,Y,Z)]==[(s,t),(s,b1),(b0,t),(b0,b1)]
assert sizes=={11:4,12:4}
assert forced=={k+s:1 for k in quad for s in ('',' opposite')}
print('PASS Eight placements. Minimal covers containing the quartet have 11 charts in four cases and 12 in four. Each quartet chart and its opposite is mandatory once.')
print('PASS 22 quartet pair slots after matching s-u and t-u. The other 86 full-cover slots are unrestricted by that quartet in the support-only test.')
print('PASS All 16 choices of lower edges extend at each placement, with each chosen edge recorded on both sides of its face.')
print('PASS At u there are four distinct ordered parent pairs, none incident at u. The candidate star has 12 pairs for interior u and 8 at the top surface.')

# Conditional pointwise equality of an ordered profile across the upper
# uses of each site. Union the forced equalities of component labels.
for p in (0,1):
    slots={x for x in grid(4,2) if parity(x)==p}
    for right_only in (True,False):
        reads=defaultdict(list)
        for a in grid(3,2):
            if right_only and parity(a)==p: continue
            square={add(a,d) for d in grid(2,2)}
            for w in square-slots:
                reads[w].append(tuple(next(x for x in square&slots if x[i]==w[i]) for i in (0,1)))
        groups={x:{x} for x in slots}
        for rows in reads.values():
            for same in zip(*rows):
                joined=set.union(*(groups[i] for i in same))
                for x in joined: groups[x]=joined
        comps=set(map(frozenset,groups.values()))
        assert all(len({(i%2,j%2) for i,j in c})==1 for c in comps)
        if right_only:
            assert sorted(map(len,comps))==[1,1,3,3]
            assert {x for x in slots if len(groups[x])==1}=={(x,y) for x,y in slots if x in (0,3) and y in (0,3)}
            assert sum(len(v)==2 for v in reads.values())==2
        else:
            assert sorted(map(len,comps))==[4,4]
        # Assigning independent labels to the components is sufficient.
        for labels in product(range(6),repeat=len(comps)):
            c={x:v for g,v in zip(comps,labels) for x in g}
            assert all(len({(c[i],c[j]) for i,j in rows})==1 for rows in reads.values())
print('PASS Pointwise outer-first comparison in a common +z frame. RIGHT-only classes per lower plane have sizes 1,1,3,3. All-chart classes have sizes 4,4. Both parities verified.')
