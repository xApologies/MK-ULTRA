"""Recover the X support history from two complete ordered role lists.

The positive case assumes every common u update emits one entry per
spoke, both marking u, and one endpoint refresh per affected event.
A support letter is the affected subset of s, b1, u only. No native
operation or control is inferred from membership in this test.
Run python -I -B merge179.py with assertions enabled.
"""
from math import factorial
from collections import Counter, defaultdict
from itertools import product

S,B,U = 1,2,4  # bit flags for the three sites
def observe(word):
    return tuple(tuple(c & edge for c in word if c & edge)
                 for edge in (S|U,B|U))

def split(row):
    gaps=[0]
    sep=[]
    for change in row:
        if change & U:
            sep.append(change)
            gaps.append(0)
        else:
            gaps[-1]+=1
    return gaps,sep

def gap_count(m,n,j):
    """Count orders with exactly j joint occurrences in one gap."""
    return factorial(m+n-j)//(factorial(m-j)*factorial(n-j)*factorial(j))

def count(rows):
    """Counts grouped by the total number of endpoint events joined without u."""
    left,ls=split(rows[0])
    right,rs=split(rows[1])
    if len(ls)!=len(rs):
        return Counter()
    result=Counter({0:1})
    for m,n in zip(left,right,strict=True):
        current=Counter()
        for i,v in result.items():
            for j in range(min(m,n)+1):
                current[i+j]+=v*gap_count(m,n,j)
        result=current
    return result

def test_words(depth=4):
    # Complete fibres require up to twice the maximum local length.
    fibres=defaultdict(Counter)
    def visit(prefix,left,right,j):
        fibres[observe(prefix)][j]+=1
        for c in range(1,8):
            l=left+bool(c & (S|U))
            r=right+bool(c & (B|U))
            if max(l,r)<=depth:
                visit(prefix+(c,),l,r,j+(c==(S|B)))
    visit((),0,0,0)
    possibilities=[tuple(w for n in range(depth+1)
                         for w in product((i,U,U|i),repeat=n))
                   for i in (S,B)]
    stats=Counter()
    for rows in product(*possibilities):
        f=count(rows)
        assert fibres.get(rows,Counter())==f
        if not f:
            stats['conflict']+=1
            continue
        m=split(rows[0])[0]
        n=split(rows[1])[0]
        assert (sum(f.values())==1)==(sum(x*y for x,y in zip(m,n))==0)
        stats['ordered']+=sum(f.values())==1
        stats['ambiguous']+=sum(f.values())>1
        stats['total_words']+=sum(f.values())
        stats['max_fibre']=max(stats['max_fibre'],sum(f.values()))
    if depth==4:assert stats['max_fibre']==321
    assert observe((S,B))==observe((B,S))==observe((S|B,))
    assert count(observe((S,B)))=={0:2,1:1}
    assert count(observe((S,U,B)))=={0:1}
    assert count(observe((U|S,U|B)))=={0:1}
    assert count(observe((S|B,)*2))=={0:6,1:6,2:1}
    assert count(observe((U|S|B,U|S|B)))=={0:1}
    print('PASS complete local words of lengths at most',depth,
           'including all possible parent lengths',dict(stats))
    return stats

def test_color():
    # ER178 common-color branch. Hold t and b0 fixed. k remains constant.
    C=range(1,7)
    def q(i,j):return (i+j)//2
    D={(a,b,c,d) for a,b,c,d in product(C,repeat=4)
                              if q(a,b)==q(a,d)==q(c,b)}
    assert len(D)==121
    totals=Counter()
    extended=0
    for x,y in product(D,repeat=2):
        a,b,c,d=x
        r,t,e,f=y
        if (b,c)!=(t,e) or a==r or d==f:continue
        k=q(c,b)
        assert abs(r-a)==1 and abs(f-d) in {1,2}
        if abs(f-d)==2:
            assert not ((r,b,c,d) in D or (a,b,c,f) in D)
            extended+=1
            continue
        assert a+d==r+f and (a+d in (2*k,2*k+1))
        s_first=(r,b,c,d) in D
        b_first=(a,b,c,f) in D
        assert s_first!=b_first
        assert s_first==((r-a)==(1-2*(a+d-2*k)))
        totals['s first' if s_first else 'b1 first']+=1
    print('PASS outside the nearest-neighbor case. Two-label jump, neither single intermediate fits',extended)
    print('PASS adjacent double endpoint changes fixed t,b0',dict(totals))
    # Opposing local updates with a return can still admit different orders.
    base=(2,4,2,4)
    sw=(3,4,2,4)
    dw=(2,4,2,5)
    assert {base,sw,dw}<=D
    words=[(base,sw,base,dw,base),(base,dw,base,sw,base)]
    def read(w,i):
        return [(x[i],y[i]) for x,y in zip(w,w[1:]) if x[i]!=y[i]]
    assert all(read(words[0],i)==read(words[1],i) for i in (0,3))
    assert observe((S,S,B,B))==observe((B,B,S,S))
    print('PASS example of serial ambiguity under returns at one common color.')
    return totals

if __name__=='__main__':
    if not __debug__:raise ValueError('Use assertions')
    test_words()
    test_color()
