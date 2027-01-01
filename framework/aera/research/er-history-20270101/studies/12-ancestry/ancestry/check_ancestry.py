"""Check distinguishability of occurrence joins in the QMO graph comparison."""
from collections import Counter
import csv
from itertools import permutations, product, combinations
from pathlib import Path

if not __debug__: raise RuntimeError("Assertions must be enabled")
base=Path(__file__).resolve().parents[1]/"source"
with (base/"strand_history.csv").open(newline="") as f:
    strands=list(csv.DictReader(f))
with (base/"joint_history.csv").open(newline="") as f:
    readings={(int(r["n"]),int(r["j"])):tuple(r.values()) for r in csv.DictReader(f)}
assert len(strands)==648 and len(readings)==108
# A row number is a distinct edge token. Original names index the reference
# decomposition only. An input label is not assumed to be an authorized join.
token={(int(r["n"]),int(r["label"])):k for k,r in enumerate(strands)}
assert len(token)==len(strands)
L=range(36)
N=range(18)
def start(e):
    r=strands[e]
    return int(r["n"]),int(r["j"])
def end(e):
    r=strands[e]
    return int(r["n"])+1,int(r["arrival_j"])
def visible(e):
    r=strands[e]
    return tuple(v for k,v in r.items() if k!="label"),readings[start(e)]
E=set(token.values())
assert len({start(e) for e in E}|{end(e) for e in E})==19*6
ref={i:tuple(token[t,i] for t in N) for i in L}
motion={i:tuple(visible(e) for e in ref[i]) for i in L}
A=tuple(i for i in L if end(ref[i][2])==(3,1))
T=tuple(i for i in A if start(ref[i][2])==(2,2))
assert T==(12,22,32) and len(A)==8
assert all(start(ref[i][3])==(3,1) for i in A)
def joins(labels,t):
    return [p for p in permutations(labels) if all(motion[i][:t+1]==motion[j][:t+1] for i,j in zip(labels,p))]
assert sum(1 for p in permutations(A))==40320
assert len(joins(A,2))==24
choices=[joins(T,t) for t in range(2,17)]
assert list(map(len,choices))==[6]+[2]*5+[1]*9
print("PASS 648 tokens, 114 vertices. At receipt 40320 vertex-only joins, 24 after retaining all motion prefixes, 6 after also fixing the five residents.")
# Fix every other path. At each joint switch only between tokens with identical
# prior kinematic histories. This preserves even a full prefix on each token.
covers=set()
by_motion=Counter()
fixed=set()
for word in product(*choices):
    paths={i:list(ref[i][:3]) for i in T}
    at={i:i for i in T}
    for t,p in enumerate(word,2):
        route=dict(zip(T,p))
        for i in T:
            j=route[at[i]]
            assert end(paths[i][-1])==start(ref[j][t+1])
            assert tuple(visible(e) for e in paths[i])==motion[j][:t+1]
            paths[i].append(ref[j][t+1])
            at[i]=j
    full={**ref,**paths}
    assert Counter(e for i in L for e in full[i])==Counter(E)
    for i in T:
        assert start(paths[i][0])[1]==end(paths[i][-1])[1]
        assert sum(strands[e]["move_or_wait"]=="M" for e in paths[i])==6
        assert sum(int(strands[e]["delta_angle_sixths"]) for e in paths[i])==-6
    key=tuple(tuple(paths[i]) for i in T)
    covers.add(key)
    m=tuple(tuple(visible(e) for e in paths[i]) for i in T)
    by_motion[m]+=1
    if m==tuple(motion[i] for i in T):
        assert all(paths[i][-1]==ref[i][-1] for i in T)
        assert set(word)<={T,(22,12,32)}
        fixed.add(tuple(int(p!=T) for p in word[:6]))
assert len(covers)==192 and Counter(by_motion.values())=={32:6}
assert fixed=={w for w in product([0,1],repeat=6) if sum(w)%2==0}
assert Counter(w[0] for w in fixed)=={0:16,1:16}
print("PASS 192 token path covers. Six labeled motion records, 32 covers per record. Even with all named motions fixed, 16 change the first two token joins at receipt.")
# How many individual joint readings determine the actual joins afterwards?
for k in range(7):
    for indices in combinations(range(6),k):
        classes=Counter(tuple(w[i] for i in indices) for w in fixed)
        assert set(classes.values())=={2**max(5-k,0)}
        seen={w[0] for w in fixed if not any(w[i] for i in indices)}
        assert (len(seen)==1)==(0 in indices or k>=5)
print("PASS all 64 subsets of six joint readings. Five suffice retrospectively, every four leave two assignments.")
# Test a cut that joins only by equality of endpoint class. Distinguish
# candidate pairs from complete jointly one-to-one assignments.
def join_count(people,read):
    eq=Counter(read(i) for i in people)
    return sum(x*x for x in eq.values())
assert join_count(A,lambda i:1)==64
assert join_count(A,lambda i:motion[i][:3])==18
assert join_count(T,lambda i:motion[i][:3])==9
assert join_count(A,lambda i:i)==8 and join_count(T,lambda i:i)==3

# Enumerate all set partitions via canonical restricted growth sequences.
def partitions(size,head=(0,)):
    if len(head)==size:
        yield head
        return
    for v in range(max(head)+2):
        yield from partitions(size,head+(v,))
for k,total in ((3,5),(8,4140)):
    counts=Counter(join_count(range(k),lambda i:c[i]) for c in partitions(k))
    assert sum(counts.values())==total
    assert min(counts)==k and counts[k]==1
# For every desired assignment a nonempty rectangle in its graph has size 1.
for p in permutations(range(3)):
    pairs=set(enumerate(p))
    rects=[set(product([i for i in range(3) if a>>i&1],[i for i in range(3) if b>>i&1]))
           for a,b in product(range(1,8),repeat=2)]
    inside=[r for r in rects if r<=pairs]
    assert len(inside)==3 and all(len(r)==1 for r in inside)
print("PASS 64 site joins, 18 with motion prefix, 8 matched. Triple 9 versus 3. All 4140 eight-slot and 5 triple partitions tested. Rectangle test passed.")
