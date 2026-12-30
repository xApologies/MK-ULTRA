"""An explicit restriction and gluing witness for formal data only.
All labels below are variable names. Each directed pair has a declared
key and a symbolic provenance record. The example never selects a basin,
activates an edge, chooses a path, or assigns physical History.
"""
from itertools import product,combinations
from collections import Counter

def grid(values):
    return set(product(values,repeat=3))
def offset(t,d):
    return tuple(i+j for i,j in zip(t,d))
def cube(a):
    return {offset(a,d) for d in grid((0,1))}
block=grid(range(4))
cubes={o:cube(o) for o in grid(range(3))}
# A record consists of key, support in parent coordinates, and exact payload.
# The source includes symbolic shared references to a History and mark.
def restrict(G,U):
    return frozenset(e for e in G if e[1]<=U)
def glue(local):
    parent=frozenset().union(*local.values())
    if len({k for k,_,_ in parent})!=len(parent):return None
    if all(restrict(parent,cubes[a])==v for a,v in local.items()):return parent
    return None
def views(G):
    return {a:restrict(G,D) for a,D in cubes.items()}
def token(name,i,j):
    return name,frozenset([i,j]),(i,j,('label',i),('label',j),('H',name),('source',name),'shared-mark')
def star(G,i):
    return frozenset(e for e in G if len(e[1])==2 and i in e[1])
def incident(G,D):
    return frozenset(e for e in G if e[1]&D)
for q in sorted(grid((1,2))):
    def pos(x,y,z=0):return offset(q,(x,y,z))
    s,t,b0,b1=pos(0,-1),pos(1,0),pos(0,1),pos(-1,0)
    u,v=pos(0,0,1),pos(0,0,-1)
    a,b,x,y=s,pos(-1,0,-1),pos(-1,-1),q
    A,B,X,Y=(cubes[i] for i in (a,b,x,y))
    # Fixed occupancy. Empty sites get only the structural marker.
    domain=frozenset((('addr',i),frozenset([i]),'E' if (sum(i)-sum(q))%2 else 'N') for i in block)
    # Two common internal records for this test, not inferred from R01.
    root=domain|{token('A',s,t),token('B',b0,b1)}
    ex,ey=token('X',b1,s),token('Y',b0,t)
    options=(root,root|{ex},root|{ey},root|{ex,ey})
    assert all(glue(views(G))==G for G in options)
    assert len({(restrict(G,A),restrict(G,B)) for G in options})==1
    assert len({restrict(G,A|B) for G in options})==4
    assert len({(restrict(G,X),restrict(G,Y)) for G in options})==4
    assert len({incident(G,A) for G in options})==4
    assert len({restrict(G,X&Y) for G in options})==1
    assert len({star(G,u) for G in options})==1
    # The projection forgets a mixed edge even when a fixed u-star exists.
    spokes=frozenset(token('spoke'+str(k),u,h) for k,h in enumerate((s,t,b0,b1)))
    assert len({star(G|spokes,u) for G in options})==1
    assert len(star(root|spokes,u))==4
    # Adding a fresh incident record or an event at u does not force a
    # change to ex or ey through R34's literal endpoint incidence alone.
    assert all(ex not in star(G|spokes,u) and ey not in star(G|spokes,u) for G in options)
    G=options[-1]|spokes
    for chart,e in ((x,ex),(y,ey)):
        other=offset(chart,(0,0,-1))
        incoming=views(G)
        assert e in incoming[chart]&incoming[other]
        missing=dict(incoming)
        missing[other]=missing[other]-{e}
        assert glue(missing) is None
        forged=dict(missing)
        forged[other]=missing[other]|{(e[0],e[1],e[2]+('different History',))}
        assert glue(forged) is None
        assert restrict(G,cubes[chart]&cubes[other])==restrict(incoming[other],cubes[chart])
    # On exact dependencies the global graph is unique in the restricted
    # class where all record supports occur in a chart. A nonlocal token
    # is invisible to this procedure. R66 distinguishes such extra scope.
    nonlocal_record=('higher',frozenset([s,t,b0,b1]),'parent-only')
    assert views(G|{nonlocal_record})==views(G)
    assert glue(views(G))==G
    # Ordered variable assignments in the local X / Y comparison at u.
    counts=Counter()
    for i,j,k,l in product(range(6),repeat=4):
        # (s,t,b0,b1) correspond to i,j,k,l. Labels are test symbols.
        U=((i,j),(i,l),(k,j),(k,l))
        counts['one']+=int(len(set(U))==1)
        assert (U[1]==U[2])==(i==k and j==l)==(len(set(U))==1)
    assert counts['one']==36
print('PASS Constructive data witness. Four formal mixed-edge supports glue, recover the same separate A,B induced records and u-star, and differ on the whole A-union-B induced graph or A incident view.')
print('PASS Missing and History-altered opposite-face copies both fail. An uncovered four-arm record is invisible to every individual byte.')
print('PASS 36 of 1296 ordered four-label assignments descend to a single profile value at u under the extra matching rule. Parent tags remain distinct.')

