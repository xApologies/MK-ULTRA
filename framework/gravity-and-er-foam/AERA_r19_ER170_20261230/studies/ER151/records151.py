"""ER151 independent analyses of shared-boundary records.
Compare the two diagonals within ONE finite grid, never A and B assumed at P1.
The incidence rule for the refresh-only test is an additional diagnostic.
"""
import csv,sys
from pathlib import Path
from collections import Counter
from itertools import product, combinations
from marked148 import sign,winners,transfers,defect
root=Path(__file__).resolve().parent
I=range(4)
D0,D1=(0,3),(1,2)
places=(D0,D1)
obs=list(combinations(I,2))
def changes(p,q):
    return tuple(j-i for i,j in zip(p,q))
def project(x,s):
    return tuple(x[i] for i in s)
def act(p,s,t):
    p=p[::-1] if s else p
    return tuple(7-u if t else u for u in p)
K=list(product((0,1),repeat=2))
def compare(x,y):
    return {(s,t) for s,t in K if act(project(x,D0),s,t)==project(x,D1)
            and act(project(y,D0),s,t)==project(y,D1)}
# Check ALL ER148 rows against replay of the declared reconstruction.
with (root/'preferred_moves.tsv').open(encoding='utf-8',newline='') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
rows2=set()
for r in rows:
    k=(int(r['a']),int(r['b']))
    move=tuple(int(r[t][1:],2) for t in ('donor','receiver'))+(int(r['delta']),)
    rows2.add((k,move))
recomputed=set()
out=Counter()
ledger=[]
for a,b in product(range(8),repeat=2):
    if a==b:continue
    p=(a,b,b,a)
    chosen=winners(p,7,sign(p))
    recomputed.update(((a,b),m) for m in chosen)
    if len(chosen)!=8:continue
    assert abs(a-b)>1 and 1<=a<=6 and 1<=b<=6
    assert compare(p,p)==({(0,1),(1,1)} if a+b==7 else set())
    for (i,j,r),z in sorted(transfers(p,7)):
        if (i,j,r) not in chosen:continue
        assert defect(z)==2 and r==1
        assert all(sum(bool(t) for t in changes(project(p,D),project(z,D)))==1 for D in places)
        assert sum(z)==sum(p)
        if not all(1<=x<=6 for x in z):
            kind='outside anchors'
        else:
            hits=compare(p,z)
            assert (len(hits)==1)==(a+b==7)
            if hits:
                assert hits=={(int(i//2!=j//2),1)}
                kind='J' if i//2==j//2 else 'rho J'
            else:kind='no match'
        out[kind]+=1
        ledger.append((a,b,i,j,*z,kind))
assert rows2==recomputed and len(rows)==len(recomputed)==304
assert out=={'J':12,'rho J':12,'no match':80,'outside anchors':56}
print('PASS All 304 ER148 grid choices independently recomputed. Of 160 fork moves, 56 leave the anchors, 80 fail the four-action comparison, 12 match J and 12 match reversal with J.')
if '--build' in sys.argv:
    with (root/'record_comparison.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(('a','b','donor','receiver','after00','after01','after10','after11','matched_action'))
        w.writerows(ledger)
with (root/'record_comparison.tsv').open(encoding='utf-8',newline='') as f:
    actual=list(csv.reader(f,delimiter='\t'))[1:]
    assert actual==[list(map(str,row)) for row in ledger]
# Model the record of whether a token refreshed. Exact iff incidence, stable scope.
sides=[e for e in obs if e not in places]
def bits(pair,log):
    return tuple(int(bool(set(pair)&set(s))) for s in log)
def separation(log):
    return len({bits(pair,log) for pair in obs})
assert separation(sides)==5
assert bits(D0,sides)==bits(D1,sides)==(1,)*4
assert all(bits(x,sides).count(0)==1 for x in sides)
for i in I:
    assert separation(sides+[(i,)])==6
    assert bits(D0,[(i,)])!=bits(D1,[(i,)])
for a,b in obs:
    for j in range(16):
        assert bits((a,b),[tuple(i for i in I if j>>i&1)])==bits((b,a),[tuple(i for i in I if j>>i&1)])
print('PASS Refresh-only signatures on 6 pairs. All four side supports yield 5 signatures. Adding any one singleton yields 6. Reversing a relation changes no incidence bit.')
# In the disjoint A and B filled pairs, no single-coordinate change has
# nonidentity restrictions on both. One from each does, before other guards.
A,B={0,1},{2,3}
assert all(not (set(t)&A and set(t)&B) for t in combinations(I,1))
assert len([t for t in combinations(I,2) if set(t)&A and set(t)&B])==4
print('PASS Distinct filled hosts. A single-coordinate change cannot alter both anchor pairs. Four minimal two-coordinate supports can touch both.')

