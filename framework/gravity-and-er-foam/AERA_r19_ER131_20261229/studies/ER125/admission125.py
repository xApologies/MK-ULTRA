"""Exact finite checks of partial decisions, reception, and provenance factorization.
The finite letters model logical distinctions. No letter is a coupling or a candidate P1 law.
"""
from itertools import product,combinations
from collections import defaultdict

def partitions(n):
    def generate(p):
        if len(p)==n:
            yield p
        else:
            for a in range(max(p)+2):
                yield from generate(p+(a,))
    yield from generate((0,))

def factors(read,answer):
    return all(read[i]!=read[j] or answer[i]==answer[j] for i,j in combinations(range(len(read)),2))

def check():
    views=list(partitions(4))
    assert len(set(views))==len(views)==15
    verdicts=success=0
    for R in views:
        image=set(R)
        for results in product(('refuse','admit-A','admit-B'),repeat=4):
            allowed=tuple(row!='refuse' for row in results)
            yes={i for i in range(4) if allowed[i]}
            no=set(range(4))-yes
            possible={R[i] for i in yes}
            definite=image-{R[i] for i in no}
            mixed=possible-definite
            saturation={i for i,r in enumerate(R) if r in possible}
            assert definite<=possible
            assert (not mixed)==(saturation==yes)==factors(R,allowed)
            matches=all(R[i]!=R[j] or results[i]==results[j] for i,j in combinations(yes,2))
            assert factors(R,results)==(not mixed and matches)
            verdicts+=1
            success+=factors(R,results)
        # Distinguish positive, negative and unresolved evidence.
        for answers in product(('yes','no','unknown'),repeat=4):
            by_read=defaultdict(set)
            for r,a in zip(R,answers):by_read[r].add(a)
            assert factors(R,answers)==all(len(s)==1 for s in by_read.values())
    assert verdicts==15*81 and success==sum(3**len(set(r)) for r in views)
    print(f'PASS {verdicts} view/partial-output cases. {success} admit complete descent. Domain saturation and eligible-output constancy are jointly exact. Three-way verdicts also checked.')
    # Q is a source reading and C is independent receiver context. The sought
    # incoming field S can sometimes be recovered only from (Q,C).
    cases=joint_only=0
    for Q,C,S in product(views,repeat=3):
        pair=tuple(zip(Q,C))
        trial=set(zip(pair,S))
        ok=len(trial)==len(set(pair))
        assert ok==factors(pair,S)
        if factors(Q,S) or factors(C,S):assert ok
        if ok and not factors(Q,S) and not factors(C,S):joint_only+=1
        cases+=1
    assert cases==3375 and joint_only>0
    print(f'PASS {cases} joint-input comparisons. {joint_only} require both readings among the two compared sources. Existence of a function on the image does not establish authority.')
    # A fixed partial rule F applied after a gate only restricts the original graph.
    tests=0
    for rule in product((None,'x','y'),repeat=2):
        for allowed in product((False,True),repeat=4):
            # Two values of z crossed with two receipts per value.
            outputs=tuple(rule[i//2] if allowed[i] else None for i in range(4))
            for i in (0,2):
                if None not in outputs[i:i+2]:
                    assert outputs[i]==outputs[i+1]==rule[i//2]
            tests+=1
    assert tests==144
    print('PASS 144 gate-only partial updates. Restriction cannot split a jointly defined value at fixed input.')
    # For a fixed forward arrow f, any exact inheritance through S must be
    # constant on the S classes, even when the retained archive is finer.
    for S,T in product(views,repeat=2):
        assert factors(S,T)==(len(set(zip(S,T)))==len(set(S)))
        if factors(S,T) and factors(T,S):
            assert S==T  # restricted-growth representation of the classes
    # Two distinct required independent parent histories cannot be generated
    # from the same fixed source and arrow. The names are arbitrary tags only.
    assert not factors(('same','same'),('v-old-a','v-old-b'))
    assert factors((('same','v-old-a'),('same','v-old-b')),('v-old-a','v-old-b'))
    print('PASS 225 source/target equality patterns and a missing-parent control. Equal available provenance cannot produce two different required ancestries at a fixed arrow.')

