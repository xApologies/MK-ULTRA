"""ER109. Conditional finite tests for connected supports and marked order.

No occupancy rule, directed physical path or site update is assigned.
The poset test uses ALL linear extensions. If an independent guard further
restricts execution orders, that restricted set must be checked instead.
"""
from itertools import combinations, permutations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def supports():
    # The pictured four-address square. A connected support within it may
    # include a bridge only if the operative domain actually admits that site.
    p, u, q, v = '00', '01', '11', '10'
    V = (p,u,q,v)
    edges = tuple((a,b) for a,b in combinations(V,2)
                  if sum(i!=j for i,j in zip(a,b))==1)
    assert len(edges)==4
    choices = []
    for use_p,use_q in product((False,True),repeat=2):
        C = {u,v}|({p} if use_p else set())|({q} if use_q else set())
        seen = {u}
        for _ in C:
            for a,b in edges:
                if {a,b}<=C and ({a,b}&seen):
                    seen.update({a,b})
        assert (seen==C)==(use_p or use_q)
        if seen==C: choices.append(sorted(C))
    assert len(choices)==3
    print("PASS Q2 induced support on the occupied pair is disconnected.")
    print("PASS connected supports containing both in the full square:", choices)


def order_test():
    # A visit predicate is an EXTRA input. An occurrence carries a set of
    # marked visits, possibly empty or a simultaneous pair. Labels here test
    # the order criterion only. No arbitrary serialization of joint occurrences.
    labels=(frozenset(),frozenset('u'),frozenset('v'),frozenset('uv'))
    E=tuple(range(4))
    pairs=tuple(combinations(E,2))
    count=0
    totals=Counter()
    for signs in product((-1,0,1),repeat=len(pairs)):
        R={(a,b) if s==1 else (b,a)
           for (a,b),s in zip(pairs,signs) if s}
        if any((a,d) not in R for a,b in R for c,d in R if b==c):
            continue
        count+=1
        ext=[L for L in permutations(E) if all(L.index(a)<L.index(b) for a,b in R)]
        assert ext
        for marks in product(labels,repeat=len(E)):
            marked={i for i in E if marks[i]}
            minimal={i for i in marked if not any((j,i) in R for j in marked)}
            # A first visit set of size two within one occurrence is a tie,
            # distinct from two different singleton outcomes across orders.
            predicted={marks[i] for i in minimal}
            observed={next(marks[i] for i in L if marks[i]) for L in ext} if marked else set()
            assert observed==predicted
            if not observed:
                totals['none']+=1
            elif len(observed)>1:
                totals['varies']+=1
            elif labels[3] in observed:
                totals['simultaneous']+=1
            else:
                totals['unique_corner']+=1
    assert count==219 and sum(totals.values())==219*4**4
    print("PASS",count,"labeled orders, 56064 visit records.",sorted(totals.items()))
    print("Scope requires justified marks and all serializations. No physical time is assigned.")


def verify():
    supports()
    order_test()


if __name__=='__main__':
    verify()
