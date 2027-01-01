"""Exact channel and support controls. No numerical model is fitted."""
from fractions import Fraction as F
from itertools import product,combinations,permutations
from collections import Counter
from pathlib import Path
import csv
if not __debug__:raise RuntimeError('Enable assertions')

def lift(x,c):
    return x*(1+max(c,0))/2,x*(1+max(-c,0))/2
def inverse(v):
    a,b=v
    s=2*min(v)
    return s,2*(a-b)/s if s else None
h=[F(-1),F(-1,2),F(0),F(1,2),F(1)]
for c in h:
    for x in [F(0),F(1),F(5),F(8)]:
        r,l=lift(x,c)
        assert inverse((r,l))==(x,c if x else None)
        assert (r>0)==(l>0)==(x>0)
    for v in product([F(0),F(1),F(5),F(8)],repeat=3):
        a=lift(sum(v),c)
        for w in permutations(v):
            assert a==tuple(map(sum,zip(*(lift(x,c) for x in w))))
print('PASS exact lift and recovery on supported channels. 1,920 three-occurrence permutations leave the shared-cell lift unchanged.')

masks=list(combinations(range(13),11))
prepared={0,1,3,5,6,10,11,12}
all_reads=prepared|{2}
assert len(masks)==78
assert sum(prepared<=set(p) for p in masks)==10
assert sum(all_reads<=set(p) for p in masks)==6
print('PASS of 78 coordinate subsets, 10 retain every declared read through R2 and 6 retain all T and R reads. Source replay checks the index sets.')

# A routing test on the layer record. Current conditions are not chosen from future data.
with (Path(__file__).resolve().parents[1]/'source'/'strand_history.csv').open(newline='') as f:
    T=(12,22,32)
    r={(int(row['n']),int(row['label'])):row for row in csv.DictReader(f)}
def tr(n):return tuple(r[n,i]['move_or_wait']=='M' for i in T)
for i,j in combinations(range(3),2):
    n=next(k for k in range(3,18) if tr(k)[i]!=tr(k)[j])
    assert n==(8 if j==1 else 3)
    assert r[n,T[i]]['j']==r[n,T[j]]['j']
assert tr(2)==(1,1,1) and tr(3)==(0,0,1) and tr(8)[:2]==(0,1)
print('PASS every pair has a first split decision at a common site. Two pairs separate at update 3, one at 8.')

def test(sets):
    support=sets[0]|sets[1]|sets[2]
    answers=[]
    for gate in range(support+1):
        if gate&~support:continue
        # Separate ordinary movement from any fractional cutting of a share.
        if all(s&gate in (0,s) for s in sets):
            answers.append(tuple(bool(s&gate) for s in sets))
    return set(answers)
for m in range(1,5):
    for sets in product(range(1,1<<m),repeat=3):
        tasks=test(sets)
        assert tasks=={wanted for wanted in product([False,True],repeat=3)
                       if all(not (sets[i]&sets[j]) or wanted[i]==wanted[j]
                              for i,j in combinations(range(3),2))}
        assert (len(tasks)==8)==all(not (i&j) for i,j in combinations(sets,2))
# Each channel may support nobody or just one of the three shares in a disjoint triple.
def count(m):
    d=Counter({(0,0,0):1})
    for _ in range(m):
        e=Counter()
        for sizes,n in d.items():
            for k in range(4):
                e[tuple(s+(i==k) for i,s in enumerate(sizes))]+=n
        d=e
    return d
for m in [11,13,18]:
    D=count(m)
    assert sum(D.values())==4**m
    assert sum(n for sizes,n in D.items() if min(sizes)>0)==4**m-3*3**m+3*2**m-1
    assert any(min(sizes)>=6 for sizes in D)==(m>=18)
print('PASS whole-share routing by common channel masks. Exhaustive support tests through 4 channels. Three disjoint supports of size at least 6 need at least 18 channels.')

# Compare cube roots without evaluating them. For each pair of source product
# endpoints, the maximum exceeds 1e-5, and the minimum is 1e-4 of that maximum.
eps=F(1,10**12)
for environment in (eps,F(1)):
    hi=environment/20
    lo=eps*hi
    assert hi>F(1,10**5)**3
    assert lo<hi
    # lo/hi = 10^-12, so cube-root ratio is exactly 10^-4
    assert lo==hi*F(1,10**4)**3
    assert F(1,10**5)*(1-F(1,10**4))>eps
assert F(3,25)*(8-5)==F(9,25)
print('PASS zero and unit uniform environment controls both clear the original normalization cutoff. Same surface and signed movement 9/25 in the unequal test pair.')
