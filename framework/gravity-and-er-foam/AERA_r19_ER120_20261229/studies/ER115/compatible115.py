"""Finite tests of matched continuations. Bits encode membership only.
Abstract two-element trace sets do not assign two states to a null."""
from itertools import product
from collections import Counter


def compose(R,S):
    return frozenset((x,z) for x,y in R for w,z in S if y==w)


def verify():
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    T=(0,1)
    pairs=tuple(product(T,repeat=2))
    relations=[frozenset(p for p,b in zip(pairs,row) if b) for row in product(T,repeat=4)]
    sets=[frozenset(x for x,b in zip(T,row) if b) for row in product(T,repeat=2)]
    count=Counter()
    for X,Y in product(sets,repeat=2):
        count[len(X&Y)]+=1
        assert bool(X&Y)==any(k in X and k in Y for k in T)
    assert count=={0:9,1:6,2:1}
    assert sum(bool(X and Y and not X&Y) for X,Y in product(sets,repeat=2))==2
    print('PASS 16 incoming and outgoing support comparisons at B. 2 have both legs present with no common corner.')
    # Local witnesses L give pairs (candidate, trace). Y contains the
    # available opposite traces. Compare actual joins and projected sets.
    for L,Y in product(relations,sets):
        candidates={x for x,t in L}
        surviving={x for x,t in L if t in Y}
        dropped={x for x in candidates if not {t for a,t in L if a==x}&Y}
        assert surviving<=candidates and dropped==candidates-surviving
        if {t for x,t in L}<=Y:assert surviving==candidates
    print('PASS projection of compatible pairs, including multiple traces per candidate. Pure compatibility can filter local options.')
    # Four abstract binary relations between successive boundary records
    # in cyclic P1,P4,P2,P3 order. No geometry or dynamics assigned.
    mult={(x,y):compose(x,y) for x,y in product(relations,repeat=2)}
    def full(x):return {a for a,b in x}=={b for a,b in x}==set(T)
    rich=set(filter(full,relations))
    assert len(rich)==7
    possible=list(product(T,repeat=4))
    cycles=0
    failures=0
    for B,C,D,A in product(relations,repeat=4):
        rest=mult[mult[C,D],A]
        keep=frozenset((i,j) for i,j in B if (j,i) in rest)
        direct=frozenset((i,j) for i,j,k,l in possible
                       if (i,j) in B and (j,k) in C and (k,l) in D and (l,i) in A)
        assert direct==keep
        loop=mult[B,rest]
        assert bool(keep)==any((i,i) in loop for i in T)
        if all(R in rich for R in (B,C,D,A)) and not keep:
            assert all(len(R)==2 for R in (B,C,D,A))
            assert loop==frozenset([(0,1),(1,0)])
            failures+=1
        cycles+=1
    assert cycles==65536 and failures==8
    print('PASS 65,536 binary trace systems. Of 2,401 with both projections full at each host, exactly 8 have no consistent square assignment.')
    # A typed bridge needs compatible input and output. Existence of
    # separately nonempty families does not imply a shared middle.
    for I,J,K in product(relations,repeat=3):
        actual={(x,z) for x,a in I for b,z in K if (a,b) in J}
        assert actual==compose(compose(I,J),K)==compose(I,compose(J,K))
    print('PASS 4,096 factored boundary relations with matched middle records. No existence or factorization postulate.')

