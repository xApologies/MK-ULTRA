"""ER177. Conditional byte reads and mandatory row counts.

Assume both upper slots use R61's symmetric color readout of each pair.
The A, X and Y projections must agree at u. B has a different upper v.
The 22 rows assume all six unordered boundaries per stipulated four-fill
chart, with shared rows counted once, as in ER176 page 6. No closure
decision or selection is made here.
"""
from itertools import combinations, product
from collections import Counter

def read(a,b):
    return (a+b)//2

def decorate(x):
    a,b,c,d=x
    y=read(a,b)
    assert y==read(a,d)==read(c,b)
    z=read(c,d)
    return dict(zip('st01uwxyvW',(a,b,c,d,y,y,y,y,z,z)))

def main():
    if not __debug__: raise RuntimeError('Assertions required.')
    C=range(1,7)
    for a,b in product(C,repeat=2):
        y=read(a,b)
        assert (a+b+2*y)//4==read(read(a,b),read(y,y))==y
    print('PASS 36 conditional ordered lifts. Direct and recursive byte values equal the pair readout.')
    charts=('stuw','1sux','0tuy','01vW')
    edges={frozenset(e) for chart in charts for e in combinations(chart,2)}
    B={frozenset(e) for e in combinations(charts[-1],2)}
    def star(changed):
        return {e for e in edges if e&set(changed)}
    assert len(edges)==22 and len(star('s'))==5 and len(star('st'))==9 and star('stuwxy')==edges-B
    cuts={(a,b,c,d):decorate((a,b,c,d)) for a,b,c,d in product(C,repeat=4)
          if read(a,b)==read(a,d)==read(c,b)}
    h=Counter()
    for p,q in product(cuts,repeat=2):
        a,b,c,d=p
        r,t,j,k=q
        if c!=j or d!=k or (a-r)%6 not in {1,5} or (b-t)%6 not in {0,1,5}: continue
        L,M=cuts[p],cuts[q]
        assert all(L[i]==M[i] for i in '01vW')
        changed={i for i in L if L[i]!=M[i]}
        if b==t:
            assert changed=={'s'} and len(star(changed))==5
            h['s only']+=1
        elif L['u']!=M['u']:
            assert changed==set('stuwxy') and star(changed)==edges-B
            h['s,t visible']+=1
        else:
            assert changed==set('st') and len(star(changed))==9
            h['s,t hidden']+=1
    assert h=={'s only':60,'s,t visible':50,'s,t hidden':50}
    print('PASS Fixed-B changes. 60 s-only, 50 s,t hidden, 50 s,t visible comparisons force 5, 9 and 16 rows respectively in this conditional graph.')
if __name__=='__main__':main()
