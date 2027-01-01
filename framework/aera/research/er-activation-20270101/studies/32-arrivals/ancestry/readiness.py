"""Finite pre-departure test. Reconstruct who can act before reading the movers.

Use the 18 archived layers only. The segment exchanges at the end test a
weaker set of constraints than a supplied routing key or full named trace.
"""
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from csv import DictReader
from io import StringIO
from itertools import combinations
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Assertions required")
root = Path(__file__).resolve().parents[1]
with redirect_stdout(StringIO()):
    old = run_path(str(root / 'language' / 'check_language.py'))
arcs, start, last, ref, labels = (old[k] for k in ('arcs', 'start', 'last', 'ref', 'labels'))
with (root / 'input' / 'joint_history.csv').open(newline='', encoding='utf8') as file:
    joint = {(int(r['n']), int(r['j'])):r for r in DictReader(file)}
assert len(joint) == 108
states = sorted(arcs, key=sum)
sites, layers = range(6), range(18)
initial = tuple(int(ref[a, 0]['j']) for a in labels)
trace = {a:tuple(ref[a,n]['move_or_wait'] for n in layers) for a in labels}


def table(words):
    """Synchronous per-layer occupations, mover sets and signed angular steps."""
    at, moves = defaultdict(set), defaultdict(set)
    for a in labels:
        j, shift, angle = initial[a], 0, 0
        for n in layers:
            at[j,n].add(a)
            assert words[a][n] in ('M', 'W')
            m = int(words[a][n] == 'M')
            if m:
                moves[j,n].add(a)
            k = (j-m) % 6
            z = int(joint[n,j]['Z_angle_mod6'])
            z_next = int(joint[(n+1)%18,k]['Z_angle_mod6'])
            assert (z_next - z - (2*m-1)) % 6 == 0
            shift -= m
            angle += 2*m-1
            if words is trace:
                row = ref[a,n]
                assert (j, k, shift, angle) == tuple(int(row[f]) for f in
                    ('j','arrival_j','accumulated_site_steps','accumulated_angle_sixths'))
            j = k
        assert (j,shift,angle) == (initial[a],-6,-6)
    for j in sites:
        for n in layers:
            assert len(at[j,n]) == int(joint[n,j]['C_in_units36'])
            assert len(moves[j,n]) == int(joint[n,j]['sent_to_jminus1_units36'])
            assert len(at[j,n]-moves[j,n]) == int(joint[n,j]['held_units36'])
    return at, moves


def check(words):
    at, moves = table(words)
    # Each entry is a site and the strand's next unprocessed layer.
    state = {start:tuple((j,0) for j in initial)}
    kinds, history, relay = Counter(), Counter(), Counter()
    for u in states:
        x = state[u]
        for j, original, v in arcs[u]:
            # Compute the ready set from the incoming record alone.
            n = u[j]
            s = (j-n) % 3
            present = {a for a in labels if x[a][0] == j}
            ready = {a for a in present if x[a][1] == n}
            ahead = present - ready
            assert all(x[a][1] == n+1 for a in ahead)
            assert ready == at[j,n]
            out = moves[j,n]
            assert out <= ready and len(out) == len(original)
            if words is trace:
                assert out == original
            kinds[s,len(present),len(ready),len(out)] += 1
            upstream = (j+1) % 6
            prev = next((h for h in range(u[upstream]-1,-1,-1) if moves[upstream,h]),None)
            if prev is not None:
                arrivals = moves[upstream,prev]
                history[s,n-prev,len(present & arrivals),len(ready & arrivals),
                        len(out & arrivals)] += 1
                assert (ahead == arrivals if s != 1 else not ahead)
            else:
                assert s == 1 and n == 0
            # A wait advances a ready strand without changing its site.
            new = tuple(((site-(a in out))%6, layer+(a in ready))
                        for a,(site,layer) in enumerate(x))
            assert state.setdefault(v,new) == new
            # Count consecutive neighboring payments with at most the receiver's
            # own intervening silent mark. Other interleavings are a separate test.
            if out:
                i = (j-1) % 6
                p = v
                for _ in range(2):
                    step = next((w for k,_,w in arcs[p] if k==i), None)
                    if step is None:
                        break
                    next_out = moves[i,p[i]]
                    if next_out:
                        relay[p[i]-n,len(out & at[i,p[i]]),len(out & next_out)] += 1
                        break
                    p = step
    assert len(state) == 373 and state[last] == tuple((j,18) for j in initial)
    assert kinds == {(0,8,5,3):212, (1,8,8,3):212, (2,8,5,0):212}
    assert sum(v for k,v in history.items() if k[:-1]==(1,1,3,3)) == 204
    assert history[0,0,3,0,0] == history[2,0,3,0,0] == 212
    assert sum(history.values()) == 628
    if words is trace:
        assert history[1,1,3,3,1] == 204
        assert relay == {(0,0,0):178, (1,3,1):136}
    return state,at,moves


base, at, moves = check(trace)
print('PASS 373 states and 636 advances agree on position and next layer for each occurrence.')
print('PASS 212 marks per phase. Latest arrivals excluded on 424, ready on 204, prior payment absent on 8.')
print('PASS adjacent payment starts with at most a silent receiver mark: 178 same-layer and 136 next-layer.')

# Find the first paid departure at site 5, after the actual prefix 1405.
u = start
prefix = [u]
for j in (1,4,0,5):
    u = next(v for k,_,v in arcs[u] if k==j)
    prefix.append(u)
assert u[5] == 1 and any(j==5 and out for j,out,_ in arcs[u])
A, B = moves[0,0], moves[5,1]
assert A == {0,16,26} and B == {0,5,9}

# Every original mover can exchange a route segment with each of the five
# other occupants. Equal segment move count also preserves signed angle.
ready = at[5,1]
end = {}
for a in B:
    for b in ready-B:
        m = next(n for n in range(2,19)
                 if trace[a][1:n].count('M') == trace[b][1:n].count('M'))
        end[a,b] = m
assert len(end) == 15 and max(end.values()) == 16
overlap = Counter()
for triple in combinations(sorted(ready),3):
    target = set(triple)
    alternate = dict(trace)
    for a,b in zip(sorted(B-target),sorted(target-B)):
        m = end[a,b]
        for i,k in ((a,b),(b,a)):
            alternate[i] = trace[i][:1]+trace[k][1:m]+trace[i][m:]
    state2, _, moves2 = check(alternate)
    assert all(state2[p] == base[p] for p in prefix)
    assert moves2[0,0] == A and moves2[5,1] == target
    overlap[len(A & target)] += 1
assert overlap == {0:10,1:30,2:15,3:1}
print('PASS all 56 triples before imposing the routing key, each checked on 636 advances.')
print('PASS overlaps 0,1,2,3 have counts 10,30,15,1. Return, winding and the prefix 1405 agree.')
