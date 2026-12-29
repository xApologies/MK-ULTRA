"""Replayed from ER113. Exact tests for two registered, surviving ordered ER slots.

Integers designate weak orders or combinatorial counts only. No activation,
threshold, event schedule, coefficient or physical admission is assigned.
"""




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


