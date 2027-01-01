"""Exact tests of conditional ER permissions at a crossing of three distinct occurrences.

The finite masks below describe possible compatibility relations. They are not
native coefficients, rates or fitted gate tables.
"""
from collections import Counter,defaultdict
from itertools import combinations,permutations,product
from pathlib import Path
import csv
if not __debug__:raise RuntimeError('Enable assertions')
src=Path(__file__).resolve().parents[1]/'source'
with (src/'strand_history.csv').open(newline='') as f: strands=list(csv.DictReader(f))
with (src/'joint_history.csv').open(newline='') as f: site={(int(r['n']),int(r['j'])):r for r in csv.DictReader(f)}
assert len(strands)==648 and len(site)==108
journey=defaultdict(list)
transfer=defaultdict(set)
for r in strands:
    i,n,j,k=map(int,(r['label'],r['n'],r['j'],r['arrival_j']))
    assert len(journey[i])==n
    if r['move_or_wait']=='M':
        transfer[n,j,k].add(i)
        assert k==(j-1)%6
    else:assert k==j and r['move_or_wait']=='W'
    journey[i].append((n,j,k))
assert len(journey)==36 and len(transfer)==72
assert all(len(e)==3 for e in transfer.values())
for (n,j),r in site.items():
    assert len(transfer.get((n,j,(j-1)%6),set()))==int(r['sent_to_jminus1_units36'])
target=tuple(sorted(transfer[2,2,1]))
assert target==(12,22,32)
assert {tuple(journey[i][:3]) for i in target}=={((0,2,2),(1,2,2),(2,2,1))}
assert len({tuple(journey[i][:4]) for i in target})==2
assert len({tuple(journey[i][:9]) for i in target})==3
print('PASS 72 triples in the recorded layers. All three target prefixes have one common ordered site path through receipt.')

# Candidate-pair permissions at a cut. Rows are arrivals and columns are receiving records.
I=range(3)
P=tuple(permutations(I))
def bit(i,j):return 1<<(3*i+j)
def edges(p):return tuple(3*i+j for i,j in enumerate(p))
def match(p):return sum(bit(i,j) for i,j in enumerate(p))
def allowed(b):return tuple(p for p in P if match(p)&b==match(p))
full=2**9-1
masks=range(full+1)
A=[allowed(b) for b in masks]
def cross_cycle(b,p):
    # A possible row i to column p[j] induces an arc i -> j. Ignore self-loops.
    arcs={(i,j) for i,j in permutations(I,2) if b&bit(i,p[j])}
    return (any((j,i) in arcs for i,j in arcs)
            or any({(i,j),(j,k),(k,i)}<=arcs for i,j,k in P))
for b in masks:
    for p in A[b]:
        assert cross_cycle(b,p)==(len(A[b])>1)
    for row in range(8):
        row_filter=sum(bit(i,j) for i in I for j in I if (row>>i)&1)
        col_filter=sum(bit(i,j) for i in I for j in I if (row>>j)&1)
        for f in [row_filter,col_filter]:
            assert A[b&f]==(A[b] if f==full else ())
bins=Counter(len(v) for v in A)
assert bins=={0:265,1:150,2:69,3:18,4:9,6:1}
assert Counter(b.bit_count() for b in masks if len(A[b])==1)=={3:6,4:36,5:72,6:36}
print('PASS all 512 relations. 265 empty, 150 unique, 97 multiple. All unique cases break every alternating cycle and exclude at least three cross-pairs.')
print('PASS row-only, column-only or common link permission cannot refine any complete three-way match without forbidding all matches.')

# Intersect independent relations only when the two tested constraints are jointly sufficient.
synergy=0
for a in masks:
    for b in masks:
        assert set(A[a&b])==set(A[a]).intersection(A[b])
        if len(A[a])>1 and len(A[b])>1 and len(A[a&b])==1:synergy+=1
assert synergy==4476
p=(0,1,2)
a=match(p)|match((1,0,2))
b=match(p)|match((0,2,1))
assert len(A[a])==len(A[b])==2 and A[a&b]==(p,)
print('PASS 262144 ordered pairs of relations. In 4476 cases two ambiguous relations have a unique joint match.')

# At each possible pattern of ties among up to three ranks, the exact lower and
# upper threshold comparisons agree with literal pair activation. Ranks carry no physical scale.
pairs=[edges(p) for p in P]
for values in product(I,repeat=9):
    bottlenecks=[min(values[i] for i in triple) for triple in pairs]
    best,second=sorted(bottlenecks,reverse=True)[:2]
    for t in range(4):
        mask=sum((rank>=t)<<i for i,rank in enumerate(values))
        assert A[mask]==tuple(p for p,v in zip(P,bottlenecks) if v>=t)
        assert (len(A[mask])==1)==(second<t<=best)
print('PASS all 19683 three-rank assignments and their four threshold cuts, including ties.')

# A composed common clipped affine scalar map is monotone in initial activation.
# Enumerate the larger class of every monotone map on three ordered test ranks.
orders=[s for s in product(I,repeat=3) if tuple(sorted(s)) in (s,s[::-1])]
for g,h in product(orders,repeat=2):
    gh=tuple(h[g[i]] for i in I)
    assert gh in orders
    for i,j in combinations(I,2):
        assert g[i]!=g[j] or gh[i]==gh[j]
    for t in range(4):
        low=tuple(b>=t for b in gh)
        assert tuple(sorted(low)) in (low,low[::-1])
print('PASS ordered controls. A common monotone update cannot separate ties or produce a non-monotone threshold cut.')
# Ordered event boundaries. A blank means no test at that step.
for values in product(I,repeat=3):
    for status in product([-1,0,1],repeat=3):
        lower=max((a for a,s in zip(values,status) if s==0),default=-1)
        upper=min((a for a,s in zip(values,status) if s==1),default=3)
        for t in range(4):
            direct=all(s<0 or (v>=t)==bool(s) for v,s in zip(values,status))
            assert direct==(lower<t<=upper)
print('PASS 729 ordered controls with required active, required inactive and untested steps. Boundary ties follow the source.')
