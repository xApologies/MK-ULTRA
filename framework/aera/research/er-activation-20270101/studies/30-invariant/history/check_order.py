"""Two disjoint opening payments in opposite order. Optional direct H2 source replay."""
import csv,sys,io,runpy,contextlib
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import lcm
if not __debug__:raise SystemExit('Assertions required')
root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(root/'clock/check_clock.py'))
    s=runpy.run_path(str(root/'signature/check_signatures.py'))
W=g['all_words']
pairs=[(x,'41'+x[2:]) for x in W if x[:2]=='14']
assert len(pairs)==120
def current(w):
    phase='012012'
    for m in w:
        phase=g['advance'](phase,int(m))
        yield phase
table=Counter();negative=Counter()
for x,y in pairs:
    A,B=map(s['trace'],(x,y))
    assert list(current(x))[1:]==list(current(y))[1:]
    assert A[1][0]==B[1][0] and A[2:]==B[2:]
    for t,(a,b) in enumerate(zip(W[x],W[y]),1):
        for k in (0,2,3):assert a[k][5]>b[k][5]
        if a[1][5]<b[1][5]:negative[t]+=1
        if a[1][5]==b[1][5]:assert a[1][5]==1
        elif a[1][5]>b[1][5]:table[t]+=1
        if t==6:assert max(a[4])==max(b[4])
assert negative=={9:6} and table[9]==87
print('PASS cut 9 candidate larger in 87, equal in 27, reversed in 6')
for t,count in ((6,120),(10,83),(11,75),(12,69)):
    assert table[t]==count
    print('PASS swapped first payments, cut',t,'larger J5,H5,P5 in 120, larger K5 in',count,'joint maxima in',120-count)
classify=Counter()
for x,y in g['pairs']:
    assert x[0]==y[0]
    a,b=W[x][10],W[y][10]
    assert a[0][5]==b[0][5]
    assert (a[4][5]!=b[4][5])==(W[x][9][2][5]!=W[y][9][2][5])
    classify[(a[4][5]!=b[4][5],max(a[4])!=max(b[4]),a[1][5]!=b[1][5])]+=1
assert classify=={(False,False,False):520,(True,True,True):140,(True,True,False):96,(False,True,True):12}
print('PASS mark 11, paid-order matched (Z5, max Z, K5 differences)',dict(classify))

# The zero-reference, unit-support specialization. One local adjacency write,
# exact fractions only. Determine the alphabet from all reachable post-mark rows.
letters=set()
for r in g['rows'].values():
    c=list(map(int,r['stocks_before'].split()))
    i=int(r['mark']);d=int(r['debit'])
    c[i]-=d;c[i-1]+=d
    letters.update(s['expose'](c))
assert letters=={F(1),F(10,13),F(5,8),F(13,16)}
D=lcm(*(e.denominator for e in letters))
digits=[int(D*e) for e in letters]
p=s['p'];u=s['u']
assert D==208 and sorted(digits)==[130,160,169,208] and max(digits)-min(digits)<p.numerator
def read(J):
    out=[]
    while J:
        # Pick the unique last digit for which the predecessor has
        # a reduced denominator dividing a power of 100.
        def possible(q):
            v=q.denominator
            for f in [2,5]:
                while v%f==0:v//=f
            return v==1
        prev=[((J*D/u-d)/p,d) for d in digits if possible((J*D/u-d)/p)]
        assert len(prev)==1
        (val,d),=prev
        out.append(F(d,D))
        J=val*u/D
        assert len(out)<=12   # tested paths only
    return out[::-1]
for w in W:
    series=[s['expose'](t[0])[5] for t in s['trace'](w)]
    for t in (6,11,12):
        assert read(W[w][t-1][0][5])==series[:t]
    assert series[0]==(1 if w[0]=='1' else F(10,13))
print('PASS exact exposure recovery from J5 at all three cuts in all 400 orders')
if len(sys.argv)>1:
    import numpy as np
    replay=s['replay']
    counts=Counter();flips=Counter()
    for x,y in pairs:
        A,B=map(replay,map(s['trace'],(x,y)))
        for t in range(1,13):
            a,b=A[t-1],B[t-1]
            assert a[0][1]>b[0][1] and a[0][2]>b[0][2]
            if W[x][t-1][1][5]==W[y][t-1][1][5]:
                assert a[0][0]==b[0][0]==1
            elif W[x][t-1][1][5]<W[y][t-1][1][5]:
                assert a[0][0]<b[0][0]
                flips[t]+=1
            else:
                assert a[0][0]>b[0][0]
                counts[t]+=1
        for a,b in zip(A[1:],B[1:]):
            for k in (0,1):
                for field in a[2][k]:assert np.array_equal(a[2][k][field],b[2][k][field])
    assert counts==table and flips==negative
    print('PASS archived H2 source, 120 first-payment swaps. All survive. Same output state fields after mark 2 onward under shared stock snapshots.')
