"""ER123. Resolution and History controls on hypothetical assignments only."""
from itertools import product,permutations,combinations

def verify():
    if not __debug__: raise RuntimeError('Enable assertions.')
    pair=tuple(range(2))
    assignments=list(product('IJ',repeat=2))
    def incidence(x):return tuple(int(v=='I') for v in x)
    bits=lambda x:tuple(int(v is not None) for v in x)
    assert {bits(x) for x in assignments}=={(1,1)}
    assert {incidence(x) for x in assignments}==set(product(pair,repeat=2))
    fixed=list(permutations('IJ'))
    assert set(fixed)=={('I','J'),('J','I')}
    def descends(X,r,f):
        return all(r(x)!=r(y) or f(x)==f(y) for x,y in product(X,repeat=2))
    assert not descends(fixed,bits,incidence)
    assert descends(fixed,lambda x:x[0]=='I',incidence)
    assert not descends(assignments,lambda x:x[0]=='I',incidence)
    print('PASS all four identity supports project to 11. On the two closed permutations a single occupant predicate suffices. The binary readout does not.')
    total=0
    for n in range(1,9):
        hist=set()
        observed=set()
        for word in product(pair,repeat=n):
            x=('I','J')
            trajectory=[x]
            for swap in word:
                if swap:x=x[::-1]
                trajectory.append(x)
            assert x.index('I')==sum(word)%2
            assert all(t.count('I')==t.count('J')==1 for t in trajectory)
            hist.add(tuple(trajectory))
            observed.add(tuple(map(bits,trajectory)))
        assert len(hist)==2**n and len(observed)==1
        assert sum(h[-1][1]=='I' for h in hist)==2**(n-1)
        total+=len(hist)
    print(f'PASS {total} formal assignment histories at lengths one to eight. A single occupancy history per length hides both endpoints equally often. Counts are not probabilities.')
    # Distinguish the identity-witness chain from terminal recovery.
    # These are supplied Boolean predicates, not generators inferred at P1.
    words=tuple(product(pair,repeat=3))
    paths=[(0,)+w for w in words]
    assert sum(w[-1]==0 for w in paths)==4
    assert sum(all(i==0 for i in w) for w in paths)==1
    assert (0,1,0,0) in paths
    # Same identity, fixed primitive address and two legitimate occupant
    # assignments in a conditional comparison are jointly compatible.
    # For an allowed closed permutation, every move belongs to a cycle.
    tested=0
    for n in (2,3,4):
        S=range(n)
        off=[(i,j) for i,j in product(S,S) if i!=j]
        perms=[p for p in permutations(S) if p[0]==1]
        for mask in product(pair,repeat=len(off)):
            allowable=set(zip(S,S))|{e for e,f in zip(off,mask) if f}
            feasible=any(all((i,p[i]) in allowable for i in S) for p in perms)
            reach={1}
            for _ in S:reach|={v for u,v in allowable if u in reach}
            assert feasible==((0,1) in allowable and 0 in reach)
            tested+=1
    print(f'PASS {tested} possible directed assignment graphs with stays allowed, two to four sites. A closed permutation can use u to v exactly if that arc lies on a directed cycle. Joint admission would still have to be tested.')
    # Exact fixed-core shell identity and broad disjoint-shell limit.
    S=set(range(4))
    subsets=[set(t) for k in range(5) for t in combinations(S,k)]
    for core,whole in product(subsets,repeat=2):
        if not core<=whole:continue
        assert [sh for sh in subsets if not sh&core and core|sh==whole]==[whole-core]
    assert all(bool(core) and not core&{0,1} for core in subsets if core and not core&{0} and not core&{1})
    assert not any(core and core<={0,1} and not core&{0} and not core&{1} for core in subsets)
    print('PASS disjoint core and shell. A fixed total footprint and fixed actual core footprint determine the shell footprint. No nonempty fixed core on the two partners alone permits the singleton shell shift.')

if __name__=='__main__':verify()

