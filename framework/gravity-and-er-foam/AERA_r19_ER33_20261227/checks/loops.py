"""Reproduce the finite loop identities and reflection tests on the stored incidence."""
from pathlib import Path
import collections,json
from itertools import product,permutations
if not __debug__: raise ValueError('Disable optimization to retain the checks.')
g=json.loads(Path(__file__).with_name('figure_6_8.json').read_text(encoding='utf-8'))
vs=list(g['pos'])
edges=[frozenset([x,y]) for x,y,k in g['edges']]
R=g['sym'][1]
E=[edges.index(frozenset(R[k] for k in e)) for e in edges]
assert len(set(E))==len(edges)==15
def mask(c):
 t=c.split();return sum(1<<edges.index(frozenset([x,y])) for x,y in zip(t,t[1:]+t[:1]))
loops=[mask(c) for c in ['c0 c2 c4','c2 s2 s1 s0 c0','c2 s2 s3 s4 c4','c0 c4 s4 s5 s6 s7 s8 s0']]
assert loops[1]^loops[2]==mask("c0 s0 s1 s2 s3 s4 c4 c2")
def sig(n):return tuple((-1)**((n&m).bit_count()%2) for m in loops)
# site sign conventions modulo a common flip
toggles=[sum(1<<i for i,e in enumerate(edges) if v in e) for v in vs]
gs={0}
for t in toggles:gs=gs|{x^t for x in gs}
assert len(gs)==2048 and all(sig(x)==(1,1,1,1) for x in gs)
c=collections.Counter(); reps={}
for n in range(1<<len(edges)):
 m=sum(((n>>j)&1)<<i for i,j in enumerate(E))
 a=sig(n)
 assert sig(m)==(a[0],a[2],a[1],a[3])
 assert ((n^m) in gs)==(a[1]==a[2])
 c[a]+=1
 reps[a]=n,m
assert len(c)==16 and set(c.values())=={2048}
pc=collections.Counter()
for a,b in product(reps.values(),repeat=2):
 counts=sum([(a[0]^z) in gs for z in b])
 pc[counts]+=1
print('classes, assignments per class, number of ordered pairs by # of matches',len(c),set(c.values()),pc)

assert pc=={0:232,1:16,2:8}
assert sum(a[1]!=a[2] for a in reps)==8
assert len(vs)==12
core,L,R,long=loops
shell=mask('s0 s1 s2 s3 s4 s5 s6 s7 s8')
def edge(u,v):
    return 1<<edges.index(frozenset([u,v]))
middle=edge('c2','s2')
outer=edge('c0','s0')
assert L & R==middle and (L^R).bit_count()==8
assert L^R^long==core^shell
def sign(f,route):
    return (-1)**((f&route).bit_count()%2)
for f in range(1<<len(edges)):
    a=sign(f,L)*sign(f,R)
    assert a==sign(f,L^middle)*sign(f,R^middle)==sign(f,L^R)
    assert a==sign(f,core)*sign(f,shell)*sign(f,long)
# Differentiate the 4096 site choices from the 2048 distinct site transformations.
costs=[16,16]
for sites in product([0,1],repeat=len(vs)):
    flip=0
    for state,cut in zip(sites,toggles):
        if state: flip^=cut
    assert flip in gs and sig(flip)==(1,1,1,1)
    for k,seam in enumerate([middle,outer]):
        assert sig(flip^seam)==sig(seam)
        costs[k]=min(costs[k],(flip^seam).bit_count())
assert costs==[1,1]
assert sig(middle)[1:3]==(-1,-1) and sig(outer)[1:3]==(-1,1)
print('PASS   32768 edge assignments, 4096 site choices, 2 unit-cost minima, core-shell-long identity')
print('No inherited signs were supplied or inferred for physical beads.')
