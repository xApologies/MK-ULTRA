"""ER152 | R61 diagnostic readout along a conditional R37 word.
Assumptions: two contributing tiles, fixed roles, complete signed slot
word and all readings, with no further restriction on the initial pair.
This is an observer test on supplied data, not a P1 initialization, a
rule for choosing moves or a claim that the toy readout is physical.
"""
from collections import Counter
from itertools import product

P = tuple(product(range(1,7), repeat=2))
D = ((1,0),(-1,0),(0,1),(0,-1))
def move(p,d):
    return tuple((x-1+dx)%6+1 for x,dx in zip(p,d))
def trace(p,w):
    y=[sum(p)//2]
    for d in w:
        p=move(p,d)
        y.append(sum(p)//2)
    return tuple(y)
def decode(y,d):
    # A monotone five-step run gives all six phase values.
    # For minus steps inspect the observations in reverse order.
    i=0 if d[0] else 1
    if d[i]<0:
        y=y[::-1]
    wrap=[j for j in range(1,6) if y[j]<y[j-1]]
    assert len(wrap)<=1
    k=wrap[0] if wrap else 0   # moved value 1 occurs at k
    fixed=y[k]+y[(k+1)%6]-1
    original=(0 if d[i]>0 else 5)
    moving=(original-k)%6+1
    return (moving,fixed) if i==0 else (fixed,moving)
def spans(w):
    lo=[0,0]
    hi=[0,0]
    cur=[0,0]
    for d in w:
        for i in (0,1):
            cur[i]+=d[i]
            lo[i]=min(lo[i],cur[i])
            hi[i]=max(hi[i],cur[i])
    return tuple(h-l for h,l in zip(hi,lo))
assert [Counter(map(lambda p:sum(p)//2,P))[j] for j in range(1,7)] == [3,7,11,9,5,1]
print('PASS R61 on two occupied tiles. Readout classes 1 through 6 have sizes 3, 7, 11, 9, 5, 1.')
tests=0
for n in range(6):
    found=[]
    maximum=0
    for w in product(D,repeat=n):
        tests+=1
        readings={trace(p,w) for p in P}
        maximum=max(maximum,len(readings))
        if max(spans(w))<=4:
            assert len(readings)<36
        if len(readings)==36:
            found.append(w)
            for p in P:
                assert decode(trace(p,w),w[0])==p
    assert found==([(d,)*5 for d in D] if n==5 else [])
    print(f'PASS {n} steps, {4**n} fixed words, at most {maximum} distinct traces, {len(found)} words distinguish all 36 starts.')
assert tests==1365
print('PASS The four length-five identifying words are exactly the monotone single-slot runs. The explicit decoder succeeds for all 144 word/start pairs.')
