"""ER151. Tests on R37 ordered six-basin directions and R44 availability masks.
No claim that P1 provides these labels, a lift action, masks, or a portal.
Equal masks after transport test the additional *full* family comparison.
A partial joint test need only have one allowed pair. Directions may have
zero, one, or several witnesses in a more detailed model.
"""
from collections import Counter
from itertools import product
K = tuple(product((0,1), repeat=2))
P = tuple(product('ROYGBV', repeat=2))
D = tuple(product((0,1), (-1,1)))
C = dict(zip('ROYGBV','VBGYOR'))
def profile(g,p):
    s,t=g
    if s:p=p[::-1]
    return tuple(C[x] for x in p) if t else p
def direction(g,d):
    return d[0]^g[0], (-d[1] if g[1] else d[1])
M=tuple(frozenset(d for i,d in enumerate(D) if m & (1<<i)) for m in range(16))
image={(g,U):frozenset(direction(g,d) for d in U) for g in K for U in M}
for g in K[1:]:
    assert not any(direction(g,d)==d for d in D)
    assert Counter(len(U) for U in M if image[g,U]==U)=={0:1,2:2,4:1}
# Test arbitrary nonempty snapshot words by their stabilizers and all one-snapshot pairs.
states=Counter()
ambiguous=Counter()
for p,q in product(P,repeat=2):
    G=[g for g in K if profile(g,p)==q]
    assert len(G)<=2
    if len(G)==2:
        a,b=p
        assert a==b or a==C[b]
    for U in M:
        for V in M:
            accepted=[g for g in G if image[g,U]==V]
            states[len(accepted)]+=1
        if len(G)==2:
            by_mask={image[g,U] for g in G}
            if len(by_mask)==1:
                assert len(U) in (0,2,4)
                assert all(direction(G[0],d)!=direction(G[1],d) for d in U)
            ambiguous[len(U),len(by_mask)]+=1
assert states=={0:329568,1:2112,2:96},states
assert ambiguous=={(0,1):24,(1,2):96,(2,1):48,(2,2):96,(3,2):96,(4,1):24}
print('PASS Complete-mask test. Of 331776 ordered profile/mask pairs, 329568 admit zero, 2112 one, 96 two Cradle actions.')
print('PASS Each nonidentity ambiguity fixes 4 of 16 masks and no direction. The other 12 masks distinguish the two possible actions on a matched family.')
# For one action without requiring whole-family equality, take a common directed pair.
for g in K:
    h=Counter()
    for U,V in product(M[1:],repeat=2):
        h[len(image[g,U]&V)]+=1
    assert h=={0:50,1:108,2:54,3:12,4:1}
print('PASS Fixed-action intersection test. For each action the 225 nonempty mask pairs give 50 empty, 108 singleton and 67 larger intersections.')
# Restrict strong comparisons to a direct argumentwise action (known role binding).
# J changes both signs but cannot fix any single ordered pair of the six anchors.
assert all(sum(profile(g,p)==q for g in K if not g[0])<=1 for p,q in product(P,repeat=2))
print('PASS With the same argument slots required, a matched ordered profile admits at most one of identity or complement.')
