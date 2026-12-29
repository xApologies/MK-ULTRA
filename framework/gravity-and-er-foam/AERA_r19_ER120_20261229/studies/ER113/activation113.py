"""ER113. Exact tests for two registered, surviving ordered ER slots.

Integers designate weak orders or combinatorial counts only. No activation,
threshold, event schedule, coefficient or physical admission is assigned.
"""
from itertools import product
from collections import defaultdict


def orders(n):
    """Each tuple indexes a total preorder of n named quantities exactly once."""
    if not n:
        yield ()
        return
    for order in orders(n-1):
        levels=max(order,default=-1)+1
        for slot in range(levels):
            yield order+(slot,)
        for slot in range(levels+1):
            yield tuple(r+(r>=slot) for r in order)+(slot,)


def same_threshold():
    count=0
    # x,y current LinkAct at P1,P4. z,w raw unclipped successor scores.
    # One common 0<threshold<=1 now and next. No assumed order of z,w.
    for lo,hi,h,x,y,z,w in orders(7):
        if not (lo<h<=hi and lo<=x<=hi and lo<=y<=hi):
            continue
        count+=1
        def flag(t):
            return max(lo,min(hi,t))>=h
        first=flag(x)
        off4=not flag(y)
        next4=flag(w)
        off1=not flag(z)
        assert (first and next4)==(h<=min(x,w))
        assert (first and off4 and next4)==(y<h<=min(x,w))
        assert (first and off4 and next4 and off1)==(max(y,z)<h<=min(x,w))
        assert (not flag(z) and flag(w))==(z<h<=w)
        # The largest feasible threshold in the stronger test is the
        # upper endpoint itself whenever the interval is nonempty.
        switch=max(y,z)<min(x,w)
        assert switch==all((y<x,z<w,z<x,y<w))
        if switch:
            upper=min(x,w)
            assert lo<upper<=hi
        if x>y:
            # For shared z=p*x+u, w=p*y+u and x>y, z<w iff p<0.
            # z<x iff u<(1-p)*x. w>y iff u>(1-p)*y.
            assert switch==(z<w and z<x and w>y)
            if z>=w:
                assert not (first and off4 and next4 and off1)
    print('PASS current, new and exclusive switch tests on',count,'admissible weak orders.')


def affine_identities():
    # Multilinear coefficient vectors in symbols L, J+, J-, R,
    # L*J+ and L*J- give exact preclip update L+(1-L)J+ - L*J- + R.
    L,op,cl,r,Lop,Lcl=(tuple(int(a==b) for a in range(6)) for b in range(6))
    def add(*vectors):return tuple(map(sum,zip(*vectors)))
    def minus(vector):return tuple(-v for v in vector)
    raw=add(L,op,minus(Lop),minus(Lcl),r)
    slope_times_L=add(L,minus(Lop),minus(Lcl))
    intercept=add(op,r)
    assert raw==add(slope_times_L,intercept)
    assert add(raw,minus(L))==add(intercept,minus(Lop),minus(Lcl))
    # Differences between two contexts with the same incoming L are
    # represented by the latter vector with op,cl,r read as differences.
    assert add(raw,minus(L))==(0,1,0,1,-1,-1)
    print('PASS symbolic preclip affine form and common-input event contrast.')


def hidden_residual():
    # At a fixed threshold h>0 let a=U, b=U+p*h. The possible
    # unclipped outputs for 0<=y<h are [a,b), {a}, or (b,a].
    n=0
    for a,b,h in orders(3):
        possibilities=set()
        for aa,bb,hh,r in orders(4):
            def norm(t):
                s=sorted(set(t))
                return tuple(s.index(q) for q in t)
            if norm((aa,bb,hh))!=(a,b,h):continue
            if aa<=r<bb or bb<r<=aa or aa==bb==r:
                possibilities.add(r>=hh)
        assert possibilities
        some,all_open=any(possibilities),all(possibilities)
        assert some==(b>h if a<b else a>=h)
        assert all_open==(b>=h if a>b else a>=h)
        n+=1
    print('PASS residual inactivity test on all',n,'endpoint orders, including the excluded endpoint.')


def overlap():
    # Two time-shifted binary flag lists, no assumption of independence.
    # This checks only what is determined by marginal counts in paired
    # windows, not feasibility for any particular stochastic path law.
    nfamilies=0
    for size in range(1,7):
        sets=defaultdict(set)
        for flags in product(range(4),repeat=size):
            i=sum(f>>1 for f in flags)
            j=sum(f&1 for f in flags)
            sets[(i,j)].add(flags.count(3))
        for (i,j),d in sets.items():
            assert d==set(range(max(0,i+j-size),min(i,j)+1))
        nfamilies+=len(sets)
    print('PASS lagged binary overlap bounds on',nfamilies,'pairs of marginal counts.')


def verify():
    if not __debug__:raise RuntimeError('Run without -O.')
    same_threshold()
    affine_identities()
    hidden_residual()
    overlap()
    print('Scope: activity flags only. No event, physical threshold or admission is inferred.')


if __name__=='__main__':
    verify()
