"""Retrospective finite replay of ER17 p.4, ER18 and ER20.
The PDF evidence stays unchanged. The ring and its anchors are illustrative.
"""
from collections import Counter
from itertools import product

def require(test):
    if not test:
        raise ValueError("ER17/18/20 replay mismatch")

def steps(x):
    return list(zip(x, x[1:]+x[:1]))

def cycle(x):
    e = [int({a,b}=={0,4}) for a,b in steps(x)]
    short0 = sum(e[:2])%2
    short4 = sum(e[2:4])%2
    long = (1+sum(e[4:]))%2
    return tuple((-1)**v for v in [1,sum(e),short0,short4,long,short0+short4])

a = (0,0,2,2,4,0,2,0,4)
b = (0,0,2,0,4,0,2,2,4)
require(Counter(steps(a))==Counter(steps(b)))
require(cycle(a)==(-1,-1,1,1,1,1))
require(cycle(b)==(-1,-1,1,-1,-1,-1))
print("ER17 PASS. Directed steps and rim agree, marked comparison changes sign.")

passed=0
for x,y,*tail in product((0,2,4),repeat=6):
    s=[0,x,2,y,4]+tail
    changes = [(u,v) for u,v in steps(s) if u!=v]
    forward = changes==[(0,2),(2,4),(4,0)]
    connected = all(sum(u!=c and v==c for u,v in steps(s))==1 for c in (0,2,4))
    require((len(changes)==3)==forward==connected)
    passed+=forward
require(passed==20)
print("ER18 PASS. 20 of 729 anchored parent assignments form one forward circuit.")

short=closed=0
for e in product((1,-1),repeat=9):
    for a0,a2,a4 in product((1,-1),repeat=3):
        value=a0
        path=[value]
        for edge in e:
            value*=edge
            path.append(value)
        if (path[2],path[4])!=(a2,a4):
            continue
        short+=1
        closed+=path[-1]==a0
require((short,closed)==(1024,512))
print("ER20 PASS. Of 4096 anchor and edge sign cases, 1024 pass both short checks, 512 close.")
