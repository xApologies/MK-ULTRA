"""Conditional witness tests. No models here choose the operative adjacency."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import runpy, io
from contextlib import redirect_stdout
with redirect_stdout(io.StringIO()):
    d=runpy.run_path(str(Path(__file__).with_name('incidence154.py')))
q,s,t,c,b,u,v,orig,patch,G,neg,sides,grid,neighbors,edge,subsets=(
    d[i] for i in 'q s t c d u v orig patch G neg sides grid neighbors edge subsets'.split())
assert (len(orig),len(sides(orig)),len(patch),len(G))==(15,24,21,38)
# Two distinct representatives for the two triple intersections.
for U,V in product(list(subsets(range(4))),repeat=2):
    assert any(i!=j for i in U for j in V)==bool(U and V and len(U|V)>=2)
# Independent side deletions: actual graph intersections decide the subcharts.
extra=G-sides(orig)
for W in subsets(extra):
    J=sides(orig)|W
    def common(*P):return set.intersection(*(neighbors(J,i) for i in P))-orig
    F=[]
    for i,j in [(s,b),(t,c)]:
        F.append(set().union(*(common(n,m,d['add'](i,u))
                               for n in common(i,j) for m in common(j,u) if n!=m)))
    assert bool(F[0] and F[1] and len(F[0]|F[1])>=2)==(J==G)
print('PASS All 16384 independent side subsets. Both specified cubes occur only at full side support. Two distinct far witnesses tested.')
def invert(E):return {edge(neg(i),neg(j)) for i,j in E}
assert list(map(neg,(q,s,t,u)))==[q,c,b,v]
assert list(map(neg,(b,s)))==[t,c]
assert list(map(neg,(c,t)))==[s,b]
assert invert(sides(orig))==sides(orig)
assert [len(neighbors(G,i)) for i in [s,t,c,b,u,v]]==[4,4,5,5,5,3]
hull=G|invert(G)
assert hull==invert(hull)
assert len(set.union(*(set(e) for e in hull)))==25 and len(hull)==48
# Full finite block and q interior. Any automorphism exchanging the
# two triples would require matching counts of degree-5 and degree-6 arms.
allg=sides(grid(range(4)))
for y in grid([1,2]):
    assert Counter(len(neighbors(allg,x)) for x in neighbors(allg,y))=={5:3,6:3}
print('PASS Bare inversion needs 25 positions and 48 sides for the invariant union. A full open 4 by 4 by 4 grid has 3+3 odd arm-degree multiplicities, forbidding the triple exchange.')

