"""ER158. Finite falsification tests for the group identities and incidence claims.
The group of permutations on three letters is a noncommutative algebra control.
No QMO state is assigned this group. No event or probability is chosen.
"""
from itertools import permutations,product,combinations
from collections import Counter
P=tuple(permutations(range(3)))
G=range(len(P))
I=P.index((0,1,2))
mul=[[P.index(tuple(p[k] for k in q)) for q in P] for p in P]
inv=[P.index(tuple(p.index(i) for i in range(3))) for p in P]
assert any(mul[a][b]!=mul[b][a] for a,b in product(G,repeat=2))
def relatives(row):
    return tuple(mul[e][inv[row[0]]] for e in row[1:])
def factors(old,new):
    return tuple(mul[inv[b]][a] for a,b in zip(old,new))
rows=list(product(G,repeat=4))
r={row:relatives(row) for row in rows}
tested=hit=0
for old in rows:
    # Forward image by an independently enumerated factor.
    reachable={tuple(mul[a][inv[g]] for a in old):g for g in G}
    assert len(reachable)==len(G)
    for new in rows:
        ds=factors(old,new)
        valid=(ds[1:]==ds[:-1])
        assert valid==(r[old]==r[new])==(new in reachable)
        if valid:
            assert ds[0]==reachable[new]
            hit+=1
        tested+=1
assert tested==6**8 and hit==6**5
print('PASS',tested,'outgoing four-spoke before/after pairs.',hit,'common-factor pairs. Reference comparisons, recovered factors and explicit images agree.')

def step(e,left,right):return mul[mul[right][e]][inv[left]]
def fold(edges):
    a=I
    for b in edges:a=mul[b][a]
    return a
checked=0
for g,B,A,C,D in product(G,repeat=5):
    # Unmarked -> u -> unmarked -> u -> unmarked. No inverse edge assumed.
    old=(B,A,C,D)
    new=(step(B,I,g),step(A,g,I),step(C,I,g),step(D,g,I))
    assert fold(old)==fold(new)
    assert mul[new[0]][inv[B]]==g
    assert step(B,I,I)==B
    assert mul[new[1]][mul[g][D]]==mul[A][D]
    assert fold(new[1:3])==step(fold(old[1:3]),g,g)
    checked+=1
assert checked==7776
for g,h,e in product(G,repeat=3):
    assert step(step(e,g,I),h,I)==step(e,mul[h][g],I)
    assert step(step(e,I,g),I,h)==step(e,I,mul[h][g])
print('PASS',checked,'paths with two internal marked visits, incoming factor and transported orientation. All 216 two-action triples compose in order.')
X={'b1','s'}
Y={'b0','t'}
V=X|Y|{'u'}
star={frozenset(('u',x)) for x in V-{'u'}}
edges=star|{frozenset(X),frozenset(Y)}
def connected(S,E):
    if not S:return False
    seen={min(S)}
    while True:
        nxt=seen.union(*(edge for edge in E if edge<=S and edge&seen))
        if nxt==seen:return seen==S
        seen=nxt
def subsets(V):
    for k in range(len(V)+1):
        for row in combinations(sorted(V),k):yield frozenset(row)
both={D for D in subsets(V) if D&X and D&Y}
assert len(both)==18
assert {D for D in both if len(D)==2}=={frozenset(o) for o in product(X,Y)}
assert min(len(D) for D in both if 'u' in D)==3
assert {D for D in both if connected(D,edges)}=={D for D in both if 'u' in D}
assert sum(connected(D,edges) for D in both)==9
assert connected({'s','t'},edges|{frozenset(('s','t'))})
print('PASS 32 changed-site subsets. Four minimal pairs hit both mixed edges. Nine connected supports hit both in the six-edge graph. An extra cross edge removes the central-site necessity.')

