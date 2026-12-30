"""ER154. Read scope with assumed induced restrictions, plus a lossless repair
using an already recorded parent ordering. No P1 access or law is inferred.
"""
from itertools import product, permutations
from collections import defaultdict
from pathlib import Path
import runpy,io
from contextlib import redirect_stdout
with redirect_stdout(io.StringIO()):
    d=runpy.run_path(str(Path(__file__).with_name('incidence154.py')))
q,s,t,c,b,u,v,G,view,grid,cube,add=(
    d[i] for i in 'q s t c d u v G view grid cube add'.split())
V=[view(G,{u},k)[0] for k in range(4)]
edges=((b,s),(c,t))
visible=lambda T:next(k for k in range(4) if T<=V[k])
for i,j in edges:
    assert visible({i,j})==2
    assert visible({i,j,q,add(i,j)})==3
assert visible(d['X']|d['Y'])==3
for support,radius in [('ends',2),('face',3)]:
    for k in range(4):
        views=set()
        for flags in product((0,1),repeat=2):
            obs=[]
            for (i,j),flag in zip(edges,flags):
                needs={i,j} if support=='ends' else {i,j,q,add(i,j)}
                if flag and needs<=V[k]:
                    obs.append((i,j))
            views.add(tuple(obs))
        assert len(views)==(1 if k<radius else 4)
print('PASS Induced reads at u. Endpoints at radius 2, supporting faces and both cubes at radius 3, verified for all four free membership patterns.')

# Every chart subword on the five locations, in all eight placements.
# They agree exactly on the same words as the spokes plus four lower pairs.
arms=(s,t,c,b)
slots=arms+(u,)
logs=edges+((s,t),(c,b))+tuple((u,a) for a in arms)
for root in grid([1,2]):
    covers=[{a for a in slots if add(root,a) in cube(o)} for o in grid(range(3))]
    assert all(not ({s,c}<=U or {t,b}<=U) for U in covers)
    assert all(any(set(e)<=U for U in covers) for e in logs)
    table=defaultdict(set)
    for word in permutations(slots):
        obs=lambda S:tuple(tuple(x for x in word if x in e) for e in S)
        table[obs(logs)].add(obs(covers))
    assert len(table)==78 and all(len(v)==1 for v in table.values())
    assert len(set.union(*table.values()))==78
print('PASS All 27 elementary byte subwords for each interior q. Same 78 classes as the 8 endpoint logs, including the opposite-arm ambiguity.')

# For exact spoke+mixed subwords, the missing data consist precisely of
# which branch each successive non-u event came from within its u gap.
# This is conditional evidence in a pre-existing order, never a tie-break.
for names in (slots,slots+(s,u)):
    D=dict(enumerate(names))
    for w in permutations(D):
        scope=tuple(tuple(i for i in w if D[i] in e) for e in logs[:2]+logs[4:])
        P=tuple('u' if D[i]==u else 'x' if D[i] in edges[0] else 'y' for i in w)
        order={'u':iter(i for i in scope[2] if D[i]==u),'x':iter(scope[0]),'y':iter(scope[1])}
        assert tuple(next(order[tag]) for tag in P)==w
print('PASS A retained branch-order trace and compatible tagged logs recover all 120 and 5040 test words. No assigned chronology.')

