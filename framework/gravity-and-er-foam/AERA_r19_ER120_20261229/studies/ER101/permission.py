"""ER101. Evaluate supplied witnesses, without inserting missing permissions.

Use verdict(words, complete) for an exhaustive or partial candidate list.
Each witness must represent a single joined continuation with common initial
context. Do not combine first and second checks from different histories.
True, False and None stand for pass, fail and unresolved. This is a logic
check, not a physical selector or a rule for deciding which event happened.
Python 3.10+.
"""
from dataclasses import dataclass
from itertools import product

@dataclass(frozen=True)
class Witness:
    first: bool|None
    second_after_first: bool|None
    joined: bool|None
    required_prefix_witnesses: bool|None
    def status(self):
        tests=(self.first,self.second_after_first,self.joined,self.required_prefix_witnesses)
        if not all(v is True or v is False or v is None for v in tests):
            raise TypeError('Expected True, False or None')
        if False in tests:return False
        if None in tests:return None
        return True

def verdict(words,complete=False):
    results=[row.status() for row in words]
    if True in results:return 'permitted'
    if None in results or not complete:return 'unresolved'
    return 'excluded'

def check(ok,msg):
    if not ok:raise AssertionError(msg)
    print('PASS',msg)

def tests():
    check(verdict([])=='unresolved' and verdict([],True)=='excluded',
          'no evidence and certified empty domain have different meanings')
    check(verdict([Witness(True,False,True,True),Witness(False,True,True,True)],True)=='excluded',
          'successes spliced from incompatible histories do not establish a path')
    check(verdict([Witness(True,True,None,True)],True)=='unresolved' and
          verdict([Witness(True,True,True,False)],True)=='excluded' and
          verdict([Witness(True,True,True,True)])=='permitted',
          'prefix and joined-word requirements are separate tests')
    # Exhaustive sign and order test on the two paths. A horizontal current
    # j>0 runs from U to B, and the vertical marks are proportional to
    # (-1,1,1,-1) in column order 00,01,10,11. Use signs, not magnitudes.
    def arrow(u,v,sign):
        if (u^v).bit_count()!=1:raise ValueError
        if u^v==1:
            return sign*(-1,1,1,-1)[u//2]*((v%2)-(u%2))>0
        return (u.bit_count()%2==0)==(sign>0)
    joined={}
    for j0,j1 in product([1,-1],repeat=2):
        joined[j0,j1]=[b for b in (4,1) if arrow(0,b,j0) and arrow(b,5,j1)]
    check(joined=={(1,1):[4],(-1,-1):[1],(1,-1):[],(-1,1):[]},
          'fixed directed-current rule selects one middle, sign reversal between steps admits neither')
    # Coordinates are unsigned bits except for signed integer changes.
    def diff(i,j):
        return tuple(int(k==j)-int(k==i) for k in range(8))
    for b in [4,1]:
        r,t=diff(0,b),diff(b,5)
        if tuple(x+y for x,y in zip(r,t))!=diff(0,5) or r[b]!=1 or t[b]!=-1:
            raise AssertionError('serial transfer')
    check(True,'both serial transfers have the same endpoint balance and different stored prefixes')
    # Event append with distinct addressed letters and a shared endpoint.
    histories={b:((0,b),(b,5)) for b in (4,1)}
    check(len(set(histories.values()))==2 and len({(h[0][0],h[-1][1]) for h in histories.values()})==1,
          'ordered occurrence words separate the alternatives that endpoint projection merges')
    seen=0
    for start in (0,3,5,6):
        for flips in product((1,2,4),repeat=6):
            v=start
            for n,f in enumerate((0,)+flips):
                v^=f
                x,y=v>>2,(v>>1)&1
                if v!=(4*x+2*y+((x+y+n)%2)):raise AssertionError('column decoding')
            seen+=1
    check(seen==2916,'ordered marked column and move index reconstruct all 2916 six-step cube walks from occupied starts')
if __name__=='__main__':tests()

