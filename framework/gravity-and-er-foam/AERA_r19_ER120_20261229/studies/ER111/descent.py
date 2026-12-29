"""ER111. Exact descent tests on the registered quotient.

This is a diagnostic on one-coordinate incidence. It does not identify
drawn adjacency with physical PairGate or assign any site state.

All tests use ordered pairs. The basic universe consists of every tagged
N-source to every tagged E-target, including cross-host non-edges. A false
entry here means "not a chart incidence", not a physical veto. Reverse
incidence is also checked explicitly. A partial test uses a separate domain.
"""
from collections import defaultdict, Counter
from itertools import combinations, product

SITES = ('00','01','10','11')
PORTS = {'A':('01','10'), 'B':('00','11'), 'C':('01','10'), 'D':('00','11')}
SEAMS = (('A','B',0), ('D','C',0), ('A','D',1), ('B','C',1))
A0,B0 = ('A','01'), ('B','00')
U,V = ('B','01'), ('B','10')


def subsets(items):
    xs = tuple(items)
    for n in range(len(xs)+1):
        for sub in combinations(xs,n):
            yield frozenset(sub)


def fibers(domain, pi):
    output = defaultdict(set)
    for a,b in domain:
        output[pi[a],pi[b]].add((a,b))
    return output


def envelopes(gate, parts):
    """Intersection and union tests on each *defined* pair fiber."""
    lower = {k for k,s in parts.items() if s <= gate}
    upper = {k for k,s in parts.items() if not s.isdisjoint(gate)}
    return lower,upper


def pull(image, parts):
    return set().union(*(parts[t] for t in image))


def verify(ep=None):
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    if ep is not None:
        names={'q11':'A','q12':'B','q22':'C','q21':'D'}
        assert all(p==f'p{i}' and ia==ib for i,(p,a,ia,b,ib) in enumerate(ep,1))
        assert tuple((names[a],names[b],i) for p,a,i,b,j in ep)==SEAMS
    seams = {i:frozenset(((a,PORTS[a][j]),(b,PORTS[b][j])))
             for i,(a,b,j) in enumerate(SEAMS,1)}
    X=set(product(PORTS,SITES))
    N={(a,s) for a,s in X if s in PORTS[a]}
    E=X-N
    assert set().union(*seams.values()) == N and len(N)==len(E)==8
    pairs = set(product(N,E))
    def adjacent(a,b):
        return a[0]==b[0] and sum(i!=j for i,j in zip(a[1],b[1]))==1
    chart = {(a,b) for a,b in pairs if adjacent(a,b)}
    assert len(chart)==16
    rev=lambda s:{(b,a) for a,b in s}
    counts=Counter()
    for S in subsets(seams):
        k=len(S)
        pi={x:next((seams[i] for i in S if x in seams[i]),frozenset((x,))) for x in X}
        assert len(set(pi.values()))==16-k
        # The class and original host recover each position on this register.
        tagged={x:(pi[x],x[0]) for x in X}
        assert len(set(tagged.values()))==len(X)
        for domain,gate in ((pairs,chart),(rev(pairs),rev(chart))):
            f=fibers(domain,pi)
            assert len(f)==8*(8-k)
            lo,hi=envelopes(gate,f)
            assert len(lo)==16-4*k and len(hi)==16 and len(hi-lo)==4*k
            assert all(len(f[y])==2 and len(f[y]&gate)==1 for y in hi-lo)
            under,over=pull(lo,f),pull(hi,f)
            assert under<=gate<=over
            assert len(under)==16-4*k and len(over)==16+4*k
            assert len(gate-under)==len(over-gate)==4*k
            assert (lo==hi)==(k==0)
            # A gate defined only on the chart edges is a different test.
            thin=fibers(gate,pi)
            assert len(thin)==16 and all(len(z)==1 for z in thin.values())
            assert envelopes(gate,thin)==(hi,hi)
            # Preserving the tags gives a lossless factorization.
            ft=fibers(domain,tagged)
            lt,ht=envelopes(gate,ft)
            assert lt==ht and pull(lt,ft)==gate
        # When P1 is present the two B targets both have split fibers.
        if 1 in S:
            f=fibers(pairs,pi)
            lo,hi=envelopes(chart,f)
            assert pi[A0]==pi[B0]
            for w in (U,V):
                key=pi[B0],pi[w]
                assert key in hi-lo and f[key]=={(A0,w),(B0,w)}
                assert f[key]&chart=={(B0,w)}
        counts[k]+=1
    assert counts=={0:1,1:4,2:6,3:4,4:1}
    print('PASS 16 registers. For k seams, each direction has 4k split chart fibers. Quotient lower/upper counts: 16-4k and 16. Pulled-back counts: 16-4k and 16+4k.')
    print('PASS P1. Both B targets fail exact descent for the full chart predicate. Both survive the existential test, neither survives the universal test.')
    print('PASS retaining host tags recovers all chart incidences. Restricting the test domain to present incidences alone yields singleton defined fibers.')
    # One contact. Grant arbitrary truth tables for the two tagged sources and
    # the four occupied targets of A and B. This tests logical sufficiency only.
    local_targets=sorted(x for x in E if x[0] in ('A','B'))
    domain=set(product((A0,B0),local_targets))
    f=fibers(domain,pi)  # Last subset above is the full register.
    assert len(f)==4 and all(len(f[y])==2 for y in f)
    possible=[pull(accepted,f) for accepted in subsets(f)]
    masks=Counter()
    restrictions=Counter()
    for gate in subsets(domain):
        lo,hi=envelopes(gate,f)
        # Compare the formula against all 16 possible quotient truth tables.
        exact=[R for R in possible if R==gate]
        assert len(exact)==int(lo==hi)
        assert (lo==hi)==all(((A0,z) in gate)==((B0,z) in gate) for z in local_targets)
        lower=pull(lo,f)
        upper=pull(hi,f)
        assert lower<=gate<=upper
        assert all(not R<=gate or R<=lower for R in possible)
        assert all(not gate<=R or upper<=R for R in possible)
        named=tuple(x for x in ('u','v') if (B0,{'u':U,'v':V}[x]) in gate)
        masks[lo==hi,named]+=1
        if gate<=chart:
            restrictions[lo==hi]+=1
            if lo==hi:assert not gate
    assert sum(masks.values())==256
    assert all(masks[True,s]==4 and masks[False,s]==60 for s in ((),('u',),('v',),('u','v')))
    assert restrictions=={False:15,True:1}
    print('PASS 256 outgoing truth tables on P1 with four A/B targets. 16 descend, 4 for each possible B-target subset. Of 16 deletion-only subsets of the chart at P1 only the empty subset descends.')
    print('Scope: totals on tagged N-to-E pairs for chart comparison. An unknown or undefined physical gate is not a false value.')

if __name__=='__main__':
    verify()
