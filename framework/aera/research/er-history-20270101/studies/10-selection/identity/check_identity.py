"""Exact tests of the action-history projection on the saved matching, using only the standard library."""
from collections import Counter
from itertools import permutations, combinations
from pathlib import Path
import csv

if not __debug__:
    raise RuntimeError("Enable assertions.")
source = Path(__file__).resolve().parents[1] / "source" / "strand_history.csv"
with source.open(newline="", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))
labels = tuple(range(36))
times = tuple(range(18))
data = {(int(r["label"]),int(r["n"])): (
    int(r["j"]),r["move_or_wait"],int(r["arrival_j"]),
    int(r["delta_angle_sixths"]),int(r["accumulated_angle_sixths"]),int(r["accumulated_site_steps"])
) for r in rows}
assert len(rows)==len(data)==36*18
paths = {i:tuple(data[i,t] for t in times) for i in labels}

def audit(s):
    delta = steps = 0
    for t,(origin,action,dest,angle,phase,pos) in enumerate(s):
        assert origin==s[t-1][2]
        assert action in ("M","W")
        move = int(action=="M")
        assert (origin-move)%6==dest and angle==2*move-1
        delta += angle
        steps -= move
        assert delta==phase and steps==pos
    assert delta==steps==-6

def unsigned(p):
    return [Counter(p[i][t] for i in labels) for t in times]

for s in paths.values():
    audit(s)
arrivals = (12,22,32)
assert len({paths[i][:3] for i in arrivals})==1
assert [paths[12][t][1] for t in (0,1,2)]==list("WWM")
separate = lambda i,j: next(t for t in times if paths[i][t][1]!=paths[j][t][1])
assert [separate(i,j) for i,j in combinations(arrivals,2)]==[8,3,3]
profiles = set()
base = unsigned(paths)
for p in permutations(arrivals):
    lifted = paths.copy()
    for i,j in zip(arrivals,p):
        lifted[i]=paths[i][:3]+paths[j][3:]
        audit(lifted[i])
    assert unsigned(lifted)==base
    profiles.add(tuple(lifted[i] for i in arrivals))
assert len(profiles)==6
# Two distinct symmetry actions. A common identified set leaves only the identity central.
compose=lambda p,q:tuple(p[i] for i in q)
group=tuple(permutations(range(3)))
assert [p for p in group if all(compose(p,q)==compose(q,p) for q in group)]==[(0,1,2)]
assert not any(all(compose(q,p)==p for q in group) for p in group)
print("PASS six distinct continuations of the three-label projection preserve totals and all individual turns. S3 tests passed.")

def code(i,t,lags):
    # Modulo only checks the explicitly periodic comparison. No wrapping when t >= max(lags).
    return "".join(paths[i][(t-k)%18][1] for k in lags)

def identified(T,group,t,lags):
    c = Counter(code(i,t,lags) for i in group)
    return all(c[code(i,t,lags)]==1 for i in T)

trials = direct = 0
events={}
for t in times:
    for j in (t%6,(t+3)%6):
        opening = [i for i in labels if paths[i][t][0]==j]
        delivered = [i for i in opening if paths[i][t][1]=="M"]
        received = [i for i in labels if paths[i][t][2]==(j-1)%6]
        assert (len(opening),len(delivered),len(received))==(5,3,8)
        assert Counter(code(i,t,[8,7]) for i in opening)==Counter(["MM","MW","WW","WM","WM"])
        assert {code(i,t,[8,7]) for i in delivered}=={"MM","MW","WW"}
        assert identified(delivered,opening,t,[8,7]) and identified(delivered,received,t,[8,7,0])
        assert all((code(i,t,[2,1])=="WW")== (i in delivered) for i in opening)
        # Even full windows shorter than the stated minima cannot separate all three.
        assert not identified(delivered,opening,t,range(1,8))
        assert not identified(delivered,received,t,range(8))
        # No pair of raw motion samples separates these three from each other and all residents.
        assert not any(identified(delivered,received,t,L) for L in combinations(times,2))
        events[t,j]={i:code(i,t,[8,7]) for i in delivered}
        trials+=1
        direct+=int(t>=8)
assert (trials,direct)==(36,20)
assert events[2,2]=={12:"MM",22:"MW",32:"WW"}
assert events[8,2]=={0:"MM",11:"MW",21:"WW"}
assert events[14,2]=={9:"WW",24:"MM",34:"MW"}
print("PASS 36 relay triples in periodic comparison, including 20 without wrap. Two samples before, three at receipt. Shortest contiguous windows 8 and 9.")
print("PASS relay 2 to 1 at n=8 and 14 uses recorded actions. n=2 would need data before n=0.")
