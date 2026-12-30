"""Axial R41 comparison with a stipulated X-only write E.
Integers mod 6 index the six cyclic basins, not physical coefficients.
No chronology, placement, admission or physical lift is inferred.
"""
from itertools import product
from collections import Counter
from math import comb

def encode(word, d=0, a=1, modulus=6):
    out=[(a,d)]
    for event in word:
        d=(d+event)%modulus
        out.append((a,d))
    return tuple(out)

def decode(trace, modulus=6):
    assert modulus>=3
    out=[]
    for (a,d),(b,e) in zip(trace,trace[1:]):
        assert a==b
        out.append({0:0,1:1,modulus-1:-1}[(e-d)%modulus])
    return tuple(out)

def run():
    table=[]
    for n in range(11):
        count=0
        by_end=Counter()
        for w in product([-1,0,1], repeat=n):
            o=encode(w)
            assert decode(o)==w
            by_end[o[-1][1]]+=1
            count+=sum(w)==0
        expected=sum(comb(n,2*k)*comb(2*k,k) for k in range(n//2+1))
        assert count==expected
        coarse=sum(comb(n,p)*comb(n-p,m)
                   for p in range(n+1) for m in range(n+1-p) if (p-m)%6==0)
        assert coarse==by_end[0]
        table.append((n,count,coarse))
    print('PASS six-cycle with E, fixed s, all',sum(3**n for n in range(11)),'full reverse traces. Counts (n,zero lift,return mod six)',table)
    # If the only samples are a subsequence of step cuts including the ends,
    # E-only vs a returning excursion with a fixed total length is separated
    # for all words exactly if every elementary cut is sampled.
    cases=0
    for n in range(1,8):
        # Record all sets of cuts with nonzero displacement modulo six.
        excursions=set()
        for w in product([-1,0,1], repeat=n):
            if sum(w)!=0 or not any(w):continue
            excursions.add(frozenset(i for i,(_,d) in enumerate(encode(w)) if d!=0))
        for keep in product([False,True],repeat=n-1):
            sampled={i for i,k in enumerate(keep,1) if k}
            distinguishes=all(sampled&x for x in excursions)
            assert distinguishes==all(keep)
            cases+=1
    print('PASS',cases,'internal sampling masks through n=7. Any omitted cut can hide a zero-winding return.')
if __name__=='__main__':run()
