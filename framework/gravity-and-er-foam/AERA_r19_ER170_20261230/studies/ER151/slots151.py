"""Compare R37 paired histories with and without known relative slot registration.
Conditions: just the four r19 comparison actions, a single order convention
per host across all snapshots and known positive cyclic traversal convention.
These are logical comparisons of profile data only. No P1 profiles are supplied.
"""
from itertools import product
from collections import defaultdict,Counter
from contextlib import redirect_stdout
from pathlib import Path
from io import StringIO
import runpy, sys

base = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
B=(0,1)
basins='ROYGBV'
profiles=tuple(product(basins,repeat=2))
J=dict(zip(basins,reversed(basins)))
def act(x,s,t):
    if s:x=x[::-1]
    return tuple(J[i] for i in x) if t else x
def advance(x,i,d):
    y=list(x)
    y[i]=basins[(basins.index(y[i])+d)%6]
    return tuple(y)
actions=tuple(product(B,repeat=2))
configs=tuple(product(B,repeat=4))
def display(x,s,t,a,b):
    # x is an observed pair. Undo A's display swap, apply true action,
    # then apply B's display swap. A swap and its inverse are equal.
    return act(act(act(x,a,0),s,t),b,0)
def observed(s,t,a,b):return (s^a^b,t)
for x in profiles:
    for c in configs:assert display(x,*c)==act(x,*observed(*c))
checks=0
for x in profiles:
    for i,d in product(B,(-1,1)):
        y=advance(x,i,d)
        possible=defaultdict(set)
        for c in configs:
            xy=(display(x,*c),display(y,*c))
            possible[xy].add(c)
        assert len(possible)==4
        for k,rows in possible.items():
            assert len(rows)==4
            assert len({observed(*c) for c in rows})==1
            assert Counter(c[0] for c in rows)=={0:2,1:2}
            for relative in B:
                aligned={(s,t) for s,t,a,b in rows if a^b==relative}
                assert len(aligned)==1
        checks+=1
assert checks==144
print('PASS 144 R37 changes. Four distinct display actions per change. Each has four factorizations, two per true swap bit, and one true action per fixed relative display order.')

# The four actual R10 seam pairs define the cycle, without assuming transport.
with redirect_stdout(StringIO()):
    R=runpy.run_path(str(base/'records'/'R10_verifier.py.txt'))
seams=[(a,b) for _,a,_,b,_ in R['ep']]
hosts=sorted({x for ab in seams for x in ab})
assert len(hosts)==4 and len(seams)==4 and seams[0]==('q11','q12')
assert all(sum(x in e for e in seams)==2 for x in hosts)
table=defaultdict(Counter)
for true in product(B,repeat=4):
    for word in product(B,repeat=4):
        order=dict(zip(hosts,word))
        obs=tuple(s^order[a]^order[b] for s,(a,b) in zip(true,seams))
        table[obs][true]+=1
assert len(table)==16
for obs,counts in table.items():
    assert set(counts.values())=={2}
    assert set(counts)=={true for true in product(B,repeat=4) if sum(true)%2==sum(obs)%2}
    assert Counter(t[0] for t in counts)=={0:4,1:4}
print('PASS 16 R10 display words. Each allows 8 underlying swap words of the same parity, 4 per P1 choice, with 2 display assignments per underlying word.')
