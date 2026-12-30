"""ER151. What can and cannot be inferred from 20/20 discrimination.

Test exact projections of ER148's G7 candidate before/after grid records
onto selected labeled endpoint pairs. Neither a reconstruction of the exact
R34 algorithm nor a statement that any such boundary is active at P1.
Use python -I -B forks151.py [folder containing preferred_moves.tsv and qmo/].
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product
from collections import defaultdict, Counter
import sys, json, csv

base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
grid=base/'preferred_moves.tsv'
assert sha256(grid.read_bytes()).hexdigest()=='ede60ad8cd88caf825799bacb89a332cddd3b1bbb3ee68e6a8f9bcba2344cc39'
report=(base/'qmo'/'ASTRAEUS_CHIRALITY_MODULI_R29_20260827.md').read_text(encoding='utf-8')
examples=json.JSONDecoder().raw_decode(report[report.index('[\n  {'):])[0]
assert len(examples)==8
I=range(4)
diag=({0,3},{1,2})
side={(i,j) for i,j in product(I,repeat=2) if (i^j) in (1,2)}
def name(s):
    assert s in ('q00','q01','q10','q11')
    return int(s[1:],2)
data=defaultdict(dict)
with grid.open(encoding='utf-8',newline='') as f:
    for r in csv.DictReader(f,delimiter='\t'):
        a,b=int(r['a']),int(r['b'])
        x=(a,b,b,a)
        i,j=name(r['donor']),name(r['receiver'])
        assert (i,j) in side and (i,j) not in data[x] and int(r['delta'])==1
        y=list(x)
        y[i]-=1
        y[j]+=1
        assert all(0<=u<=7 for u in y)
        data[x][i,j]=tuple(y)
assert Counter(map(len,data.values()))=={4:36,8:20}
forks={x:m for x,m in data.items() if len(m)==8}
assert set(forks)=={(a,b,b,a) for a,b in product(range(1,7),repeat=2) if abs(a-b)>1}
assert all(set(m)==side for m in forks.values())
def classes(moves):
    return [{edge:y for edge,y in moves.items() if edge[0] in d} for d in diag]
# Verify the actual printed examples, including every edge, endpoint and class.
for row in examples:
    x=tuple(row['state'])
    observed=[]
    for group in row['equivalence_classes']:
        assert len(group)==4 and all(m['delta']==1 for m in group)
        observed.append({tuple(map(name,m['edge'])):tuple(m['to']) for m in group})
    expected=classes(forks[x])
    assert observed==expected or observed==expected[::-1]
assert len(set(tuple(row['state']) for row in examples))==8
print('PASS R29. All 8 printed examples and 64 listed transfers agree with ER148. Its reconstruction has 20 two-class forks.')

# For a fixed seed, exact labeled before/after pair records have the same
# discrimination as their union of endpoint readouts, with no global event ID.
# Verify all 16 endpoint sets on every fork. Also measure single-arrow recovery.
def project(x,y,V):return tuple((i,x[i],y[i]) for i in sorted(V))
def subsets(L):
    for k in range(len(L)+1):
        yield from combinations(L,k)
def test(V):
    seen=set()
    for x,moves in forks.items():
        a,b=({project(x,y,V) for y in cl.values()} for cl in classes(moves))
        split=a.isdisjoint(b)
        exact=len(a|b)==8
        assert split==all(i in V or j in V for i,j in side)==any(d<=V for d in diag)
        assert exact==(len(V)>=3)
        if V in diag:
            assert len(a)==len(b)==2
            assert set(Counter(project(x,y,V) for y in moves.values()).values())=={2}
            for (i,j),y in moves.items():
                assert sum(y[v]-x[v] for v in V)==(-1 if i in V else 1)
        seen.add((split,exact))
    assert len(seen)==1
    return seen.pop()
result={frozenset(V):test(set(V)) for V in subsets(tuple(I))}
def supports(pairs):
    c=Counter()
    for support in subsets(tuple(pairs)):
        V=frozenset(v for e in support for v in e)
        c[result[V]]+=1
    return c
u=supports(combinations(I,2))
d=supports((i,j) for i,j in product(I,repeat=2) if i!=j)
assert u=={(False,False):5,(True,False):2,(True,True):57}
assert d=={(False,False):13,(True,False):6,(True,True):4077}
print('PASS Exact endpoint comparisons. Of 64 undirected supports, 59 distinguish both classes on all 20 forks and 57 distinguish all eight arrows.')
print('PASS Of 4096 directed supports, 4083 distinguish both classes and 4077 distinguish all eight arrows.')
print('PASS Each diagonal alone separates both classes, leaving four distinct changes with two arrows per change. No P1 admission follows.')
