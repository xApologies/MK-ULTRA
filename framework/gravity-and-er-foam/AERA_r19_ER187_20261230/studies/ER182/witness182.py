"""Finite certificate checks for the ER182 information test. No dynamics.
The diagnostic comparison separates movement, write and cause.
"""
from itertools import product
from collections import defaultdict

def determines(records, observation, answer):
    out = defaultdict(set)
    for row in records:
        out[observation(row)].add(answer(row))
    return all(len(s)==1 for s in out.values())

def run():
    # Outside evidence may resolve each identical route label to a different
    # event path. Every record in this comparison has the same visible ends.
    other = ('external','response')
    records = list(product(('X','parallel'), range(2),
                           ('transport','re-resolution','closure'),
                           ('TT','EE'), other))
    def role(r):
        return (4,5,4) if r[3]=='TT' else (4,4,4)
    def query(r):
        return (r[:3], r[3]=='TT', r[3]=='EE' and r[4]=='external')
    def route(r):
        return ('same_route','same_route'),r[1]
    def certificate(r):
        return (r[:3], role(r), r[4])
    assert determines(records, certificate, query)
    assert not determines(records, route, query)
    assert not determines(records, lambda r: (route(r),r[0],r[2]), lambda r: r[3]=='TT')
    assert determines(records, role, lambda r:r[3]=='TT')
    assert not determines(records, role, query)
    assert not determines(records, lambda r: (r[:3],role(r)), lambda r:query(r)[2])
    for index in (0,1,2):
        assert not determines(records, lambda r: (r[:index]+r[index+1:]), lambda r: r[index])
    print('PASS',len(records),'certificate comparisons. Route position, movement, stage, cause and occurrence are separate queries.')

    # Each letter names a cause of a refresh on b1u or a quiet interval.
    # B is a b1 change, U a u change, C a joint change, F a row-only
    # update and - no row event. A verified empty increment is an empty
    # tuple. A missing read is None regardless of the true increment.
    count = 0
    for n in range(6):
        words = list(product('BUCF-', repeat=n))
        count += len(words)
        moved = lambda w: any(a in 'BC' for a in w)
        log = lambda w: tuple(a for a in w if a!='-')
        assert determines(words,log,moved)
        assert all(not moved(w) for w in words if not log(w))
        if n:
            assert not determines(words,lambda w:len(log(w)),moved)
            assert not determines(words,lambda w:None,moved)
            assert not determines(words,lambda w:tuple(a for a in log(w) if a!='B'),moved)
    # A missing assignment and a genuine negative are distinct answer values.
    assert not determines([None,False],lambda r: (),lambda r:r)
    print('PASS',count,'conditional b1u words. Complete emptiness excludes recorded changes. Missing access and unmarked counts do not decide them.')
if __name__=='__main__':run()
