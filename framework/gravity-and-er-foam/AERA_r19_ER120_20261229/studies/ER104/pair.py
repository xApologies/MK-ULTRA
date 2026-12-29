"""Optional ER104 two-step square control. Uses square.py in this directory.
Step 1 and step 2 allow all combinations of individually legal sends for the
specified inventories and directed eligibility. Free allocation of all
inventories, with no same-step reuse. The formula need not be sharp when
History-dependent permissions rule out some combinations.
"""
from itertools import product
from square import gross_ab, witnesses


def successor(C,d,f,r):
    """Change the inventory by d and cyclically relabel B,C,D,A."""
    def turn(v):
        return tuple(v[1:])+tuple(v[:1])
    return turn(tuple(x+y for x,y in zip(C,d))), turn(f), turn(r)


def common(C,d,e,f1,r1,f2,r2):
    """Closed range of shares arriving A to B then departing B to C.
    All inputs use the unchanged A,B,C,D order. d and e are consecutive
    inventories' changes, f_k and r_k the two directional permission masks.
    Returns None if an entire step has no admissible allocation.
    """
    a = gross_ab(C,d,f1,r1)
    if a is None:
        return None
    M,f,r = successor(C,d,f2,r2)
    b = gross_ab(M,tuple(e[1:])+tuple(e[:1]),f,r)
    if b is None:
        return None
    return max(0, a[0]+b[0]-M[0]), min(a[1],b[1])


def test():
    # Enumerate all binary starting inventories and all feasible d,e for
    # three permission sets. Unit counts are finite test data only.
    yes, no = (True,)*4, (False,)*4
    masks = ((yes,yes), (yes,no), ((True,True,False,False),(False,True,False,True)))
    count = forced = ambiguous = 0
    for C in product((0,1),repeat=4):
        for f1,r1 in masks:
            for d,first in witnesses(C,f1,r1).items():
                for f2,r2 in masks:
                    M,f,r = successor(C,d,f2,r2)
                    for changed,second in witnesses(M,f,r).items():
                        e = changed[-1:]+changed[:-1]
                        lo,hi = common(C,d,e,f1,r1,f2,r2)
                        distinct = set()
                        for _,a in first:
                            for _,b in second:
                                # Directly enumerate how much sent from B
                                # came from a and how much from everything else.
                                for came_from_a in range(a+1):
                                    for other in range(M[0]-a+1):
                                        if came_from_a+other == b:
                                            distinct.add(came_from_a)
                        assert distinct == set(range(lo,hi+1))
                        count += 1
                        forced += lo > 0
                        ambiguous += lo == 0 < hi
    print("PASS two-step square, independent gross sends",count,"feasible cases")
    print("PASS direct share allocations agree,", forced,"forced through B,", ambiguous,"permit either outcome")


if __name__ == '__main__':
    test()
