"""ER124. Distinguishability, context and proof obligations.

Finite functions model possible equalities on attained inputs only. They
are not choices of the occupancy projection or physical event parameters.
"""
from itertools import product, combinations
from collections import Counter

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    bits=(0,1)
    trials=tuple(product(bits,repeat=2)) # intended distinction, other input
    def separates(y):
        for i,j in combinations(range(len(trials)),2):
            if y[i]==y[j] and trials[i][0]!=trials[j][0]:
                return False
        return True
    def disjoint(y):
        return set(y[:2]).isdisjoint(y[2:])
    for size in (1,2,3):
        message=tuple(range(size))
        trace=Counter()
        for M in product(message,repeat=4):
            # All decorated messages have the same projection to N.
            assert len({('N',x)[0] for x in M})==1
            assert separates(M)==disjoint(M)
            for r in product(bits,repeat=size):
                y=tuple(r[m] for m in M)
                recovered=any(all(d[y[k]]==z[0] for k,z in enumerate(trials))
                              for d in product(bits,repeat=2))
                assert recovered==disjoint(y)==separates(y)
                if recovered:assert separates(M)
                trace['total']+=1
                trace['usable']+=recovered
                trace['first']+=separates(M)
                trace['control_only']+=int(y[0]!=y[2] and not recovered)
        assert trace['total']==size**4*2**size
        expected=sum(r.count(0)**2*r.count(1)**2*2 for r in product(bits,repeat=size))
        assert trace['usable']==expected
        print(f"PASS {size} possible external messages at fixed label N. {trace['total']} map pairs, {trace['first']} retain identity at q, {trace['usable']} decode at v, {trace['control_only']} pass one contrast but fail reliable decoding.")
    # Purely local compared with independent access to unprojected History.
    I=tuple(i for i,w in trials)
    q=('N',)*4
    H=tuple(('parent',i) for i,w in trials)
    assert not separates(q) and separates(tuple(zip(q,H)))
    assert not separates(tuple('event' for i,w in trials))
    # If the closed pair is known to be a permutation of I and J, its
    # recipient already predicts the sender. No test variation at fixed
    # recipient is available in that two-assignment domain.
    closed=[(i,j) for i,j in trials if i!=j]
    assert closed==[(0,1),(1,0)]
    assert all(i==1-j for i,j in closed)
    assert not any(i!=k and j==l for i,j in closed for k,l in closed)
    print('PASS History control and occupied-pair control. Either independent parent information or a fully constrained receiver can identify the input with a constant q report.')
    # Each triple of rows compares two messages at three receivers.
    # All 64 binary output pairs are logical tests. If projection equality is
    # invariant under the encountered translations, responses agree on
    # whether a difference survives. Nonlinearity alone need not separate.
    outcomes=Counter()
    for raw in product(bits,repeat=6):
        active=tuple(raw[i]!=raw[i+1] for i in range(0,6,2))
        same_partition=len(set(active))==1
        if same_partition:assert active in ((False,)*3,(True,)*3)
        if active==(True,False,False):assert not same_partition
        outcomes[active]+=1
    assert len(outcomes)==8 and set(outcomes.values())=={8}
    print('PASS all 64 binary output tables for three receiving arms. Translation-invariant equality on the input pair permits only common survival or common erasure.')
    # Two admitted formal segments must use compatible intermediate witness
    # data. Forgetting that data at q can give a spurious composition.
    def relation(mask):
        return {e for b,e in zip(mask,trials) if b}
    rel=[relation(t) for t in product(bits,repeat=4)]
    miss=total=0
    for f,g in product(rel,repeat=2):
        for a,b in trials:
            forward={t for i,t in f if i==a}
            backward={t for t,j in g if j==b}
            ok=bool(forward&backward)
            assert ok==any((a,t) in f and (t,b) in g for t in bits)
            if forward and backward:
                total+=1
                if not ok:miss+=1
    assert (total,miss)==(576,128)
    print('PASS 1024 two-link witness queries. 576 have two individually nonempty ends. 128 of those have no matching intermediate witness although the common carrier label is N.')

if __name__=='__main__':verify()

