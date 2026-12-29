"""ER111. Conditional one-step, incoming-state comparison of the historical N.7b–c.

A, B, C and D are conditionally treated as the four primitive interaction sites.
Assume the same incoming signs, schedule and common threshold in both contexts.
Only the A–B term in the stress sums may change. This does not supply a legal
intervention or identify primitive signs with seed hands. No numbers are
assigned to continuity, mismatch, threshold, interaction strength or flux.
"""
from itertools import product
from collections import Counter

# Edges P1, P2, P3, P4 in the inherited R10 order AB, DC, AD, BC.
EDGES=((0,1),(3,2),(0,3),(1,2))

def parity(bits):
    return tuple(bits[i]^bits[j] for i,j in EDGES)

def xor(x,y):
    return tuple(a^b for a,b in zip(x,y))

def response(d_a,d_b):
    """Change in edge flip parity, not the change in Boolean PairGate."""
    return (d_a^d_b,0,d_a,d_b)

def weak_orders(n):
    # Ordered equality classes of n symbols. No scale is assigned.
    for order in product(range(n),repeat=n):
        if set(order)==set(range(1+max(order))):
            yield order

def verify():
    if not __debug__: raise RuntimeError('Run Python with assertions enabled.')
    changes=Counter()
    observed=set()
    preserved=set()
    hands=(0,1,0,1)
    assert parity(hands)==(1,1,1,1)
    # For the shared stress contribution D and residual thresholds r_i=L-T_i,
    # the flip at i occurs iff D>r_i. We allow all formal weak orders, even
    # if a future realization would rule some of them out. Only implications
    # are claimed, not the attainability or frequency of these cases.
    for d0,d1,r_a,r_b in weak_orders(4):
        f0=tuple(int(d0>r) for r in (r_a,r_b))
        f1=tuple(int(d1>r) for r in (r_a,r_b))
        diff=xor(f0,f1)
        assert diff==tuple(int(min(d0,d1)<=r<max(d0,d1)) for r in (r_a,r_b))
        assert (f0[0]^f0[1]) == int(min(r_a,r_b)<d0<=max(r_a,r_b))
        assert (f1[0]^f1[1]) == int(min(r_a,r_b)<d1<=max(r_a,r_b))
        if r_a==r_b:
            assert diff[0]==diff[1]
        if d0==d1:
            assert diff==(0,0)
        changes[diff]+=1
        # The undisturbed host decisions C,D are shared across the comparison.
        for other in product((0,1),repeat=2):
            F0,F1=f0+other,f1+other
            z=xor(parity(F0),parity(F1))
            assert z==parity(xor(F0,F1))==response(*diff)
            assert z[1]==0 and z[0]==(z[2]^z[3])
            observed.add(z)
            # Additional conditional interpretation: flip bits swap hands.
            # Both outputs must keep the original opposite-handed pairs.
            if parity(xor(hands,F0))==parity(xor(hands,F1))==(1,1,1,1):
                assert F0==F1 and z==(0,0,0,0)
                preserved.add(diff)
    assert sum(changes.values())==75 and len(changes)==4
    assert observed=={(0,0,0,0),(1,0,1,0),(1,0,0,1),(0,0,1,1)}
    assert preserved=={(0,0)}

    # Fixed incoming edge affinity in both contexts (e.g. P3,P4). The parity
    # acts by a -> 1-a. Do not apply this simplification to a directly
    # varied incoming affinity. Each tag is an exact subset of [0,1].
    complement={'zero':'one','one':'zero','half':'half',
                'low':'high','high':'low'}
    for a,p0,p1 in product(complement,(0,1),(0,1)):
        # low=(0,1/2), high=(1/2,1).
        post0=complement[a] if p0 else a
        post1=complement[a] if p1 else a
        assert (post0!=post1)==(p0!=p1 and a!='half')
        assert ((post0=='zero')!=(post1=='zero'))==(p0!=p1 and a in ('zero','one'))
    print('PASS 75 formal weak orders of the seam contributions and residual thresholds, including ties.')
    print('PASS 300 conditional square comparisons. R10 parity changes in P1,P2,P3,P4 order:',sorted(observed))
    print('PASS retaining opposite hands on all four edges in both outputs forces zero differential hand response.')
    print('PASS 20 complement comparisons. For fixed incoming affinity, parity reversal toggles positive support only at 0 or 1.')
    print('Scope: one simultaneous historical step. No site identification, seam intervention, PairGate result or visited site was assigned.')

if __name__=='__main__':verify()
