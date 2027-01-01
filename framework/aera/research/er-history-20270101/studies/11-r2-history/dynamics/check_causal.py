"""Finite proof for the six-site comparison. Standard library only. No input training."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from pathlib import Path
import csv

if not __debug__:
    raise RuntimeError("Enable assertions")
J=range(6)
low,high=5,8  # observed opening stocks, in units of 1/36
S=(0,1,2)*2
q=(1,2,0)*2  # synchronized n=2
def change(z,j):
    return tuple((r-(i==j))%3 for i,r in enumerate(z))
def lag(z,j):
    # m[j] minus m[j-1], decoded from the phase pair.
    return (2+z[j-1]-z[j])%3-1
def reach(start,step):
    edges={}
    todo=[start]
    while todo:
        x=todo.pop()
        if x not in edges:
            edges[x]=step(x)
            todo.extend(edges[x].values())
    return edges

# Predict from current stocks and equality of advance counts. None means wait.
# No phase-to-stock lookup, future stock, itinerary, target amount or mark order.
def decision(x,y,same):
    if x==low:return None
    assert x==high and y in (low,high)
    if same:return x-y
    return 0 if y==low else None

def predict(state):
    z,x=state
    choices={}
    for j in J:
        debit=decision(x[j],x[j-1],lag(z,j)==0)
        if debit is None:continue
        post=list(x);post[j]-=debit;post[j-1]+=debit
        choices[j]=(change(z,j),tuple(post))
    return choices

forward=reach((S,(low,high,low)*2),predict)
print('PASS independent forward generation',len(forward),'states,',sum(map(len,forward.values())),'steps.')

# Separate compatibility proof. The earlier phase table is a hypothesis here.
B=((8,5,5),(5,8,8),(5,2,8))
def stock(z):return tuple(B[z[j]][z[(j+1)%6]] for j in J)
def compatible(z):
    x=stock(z)
    assert set(x)=={low,high}
    nxt={}
    for j in J:
        if lag(z,j)>0 or lag(z,(j+1)%6)<0:continue
        y=change(z,j);u=stock(y)
        d=x[j]-u[j]
        assert d==u[j-1]-x[j-1] and d>=0
        if d:
            if x[j]<=x[j-1]:continue
            assert d==x[j]-x[j-1]
            if z[j]==1:assert lag(z,j)==0
            # With common forced gain and unchanging signs, other angle fails.
            if lag(z,j)!=0:continue
        nxt[j]=y
    return nxt
raw=reach(S,compatible)
assert len(raw)==183
good=set(raw)
sizes=[len(good)]
while True:
    new={z for z in good if good.intersection(raw[z].values())}
    if new==good:break
    sizes.append(len(new));good=new
assert sizes==[183,174,156,141,129,117,99,87,75,69,63]
print('PASS repeated removal of terminal profiles:',sizes)
viable={z:{j:y for j,y in raw[z].items() if y in good} for z in good}
assert {z for z,x in forward}==good
assert set(forward)=={(z,stock(z)) for z in good}
assert {z for z in reach(q,viable.get)}==good
counts=Counter(); signatures={}
for z,choices in viable.items():
    x=stock(z)
    assert choices=={j:y for j,y in raw[z].items() if x[j]==high}
    assert forward[z,x]=={j:(y,stock(y)) for j,y in choices.items()}
    for j in J:
        actual=x[j]-stock(choices[j])[j] if j in choices else None
        key=(x[j],x[j-1],lag(z,j)==0)
        assert signatures.setdefault(key,actual)==actual
        counts[actual]+=1
    for j,y in choices.items():
        for k,v in choices.items():
            if j==k:continue
            # The two options commute on projection, keeping their individual debits.
            assert viable[y][k]==viable[v][j]
            assert x[k]-stock(v)[k]==stock(y)[k]-stock(viable[y][k])[k]
assert counts=={None:270,0:36,3:72}
assert Counter(map(len,viable.values()))=={1:18,2:45}
for k in range(3):
    fibers=defaultdict(set)
    for key,v in signatures.items():fibers[key[:k]+key[k+1:]].add(v)
    assert any(len(s)>1 for s in fibers.values())
print('PASS all 378 addressed tests, 72 positive, 36 phase-only, 270 wait. Each of three inputs needed in this representation.')
print('PASS all 45 two-choice projections commute with their respective debits unchanged.')

def prefix_check(graph,start,target):
    @lru_cache(None)
    def inspect(z):
        # A cycle avoiding the target would violate the finite length check.
        dist=Counter()
        avoid=0
        for j,y in graph[z].items():
            if j==target:
                assert stock(z)[j]-stock(y)[j]==3
                dist[1]+=1
            else:
                later,t=inspect(y)
                dist.update({k+1:v for k,v in later.items()})
                avoid=max(avoid,t+1)
        return dist,avoid
    return inspect(start)
distribution={2:1,3:2,4:3,5:4,6:4}
for r in J:
    z=q[-r:]+q[:-r]
    j=(2+r)%6
    assert prefix_check(viable,z,j)==(distribution,5)
    assert prefix_check(viable,viable[z][(j+1)%6],j)[1]==4
    assert prefix_check(raw,z,j)[1]==7
print('PASS all six rotations, 14 viable first-hit prefixes by rank',distribution)
print('PASS maximum steps avoiding the target: 5 viable, 4 viable after first receipt, 7 permitting terminal branches.')

# Count every interleaving completing exactly 18 increments at every site.
# This is a terminal condition only for counting the previous finite record.
states={(0,)*6:1}
flow={}
for _ in range(108):
    new=Counter()
    for m,w in states.items():
        z=tuple((j-m[j])%3 for j in J)
        for j,y in viable[z].items():
            if m[j]==18:continue
            amount=stock(z)[j]-stock(y)[j]
            assert flow.setdefault((m[j],j),amount)==amount
            new[tuple(v+(k==j) for k,v in enumerate(m))]+=w
    states=new
assert set(states)=={(18,)*6}
saved=Path(__file__).resolve().parents[1]/'source'/'joint_history.csv'
with saved.open() as f:
    expected={(int(r['n']),int(r['j'])):int(r['sent_to_jminus1_units36']) for r in csv.DictReader(f)}
assert flow==expected
print('PASS all 108 address/layer projections against stored history. Eligible complete mark orders including overlaps:',states[(18,)*6])
