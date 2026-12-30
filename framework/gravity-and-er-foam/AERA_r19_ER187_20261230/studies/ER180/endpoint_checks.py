"""ER180. Information tests for the s interface.

Two assumed comparison families. No incidence, phase path, event eligibility,
closure rule or History permission is inferred for the registered P1 contact.
"""
from itertools import product
from math import comb
from collections import Counter, defaultdict


def within_labels(limit=10):
    # All s operations appear in one local stream. The other stream retains
    # its own b1 motions, excluding rests and cross-record alignment.
    # Suppose all placements on the s stream are allowed.
    tested=0
    for m in range(1,limit+1):
        words=list(product('SJ', repeat=m))
        for k in range(m+1):
            group=[w for w in words if w.count('J')==k]
            assert len(group)==comb(m,k)
            for i in range(1,m+1):
                tally=Counter()
                by_prefix=defaultdict(set)
                for w in group:
                    tested+=1
                    prior=w[:i-1]
                    j=int(w[i-1]=='J')
                    r=prior.count('J')
                    tally[r,j]+=1
                    by_prefix[prior].add(j)
                assert {j for r,j in tally}==({1} if k==m else {0} if k==0 else {0,1})
                for r,j in product(range(i),range(2)):
                    tails=k-r-j
                    expected=comb(i-1,r)*comb(m-i,tails) if tails>=0 else 0
                    assert tally[r,j]==expected
                for prior,jset in by_prefix.items():
                    remaining=k-prior.count('J')
                    assert jset==({0} if remaining==0 else {1}
                                   if remaining==m-i+1 else {0,1})
                exact={(w[:i-1],w[i-1]) for w in group}
                assert len(exact)==sum(comb(i,l) for l in range(max(0,k-(m-i)),min(k,i)+1))
    print('PASS S/J words through',limit,'s operations.',tested,'word/position tests.')


def completed_returns():
    # Actual ER179 conditional line: hold t=4 and b0=2. Intermediates and
    # endpoints are visible assignments only, not certified native events.
    nodes=[(2,5),(2,4),(3,4),(3,3)]
    assert all((s+4)//2==(s+d)//2==(2+4)//2 for s,d in nodes)
    left=(1,2,3,1)  # SDJ
    right=(1,3,2,1) # JDS
    def visits(w):
        return [nodes[i] for i in w]
    def project(w):
        states=visits(w)
        sl,dl=[],[]
        for i,((s,d),(a,b)) in enumerate(zip(states,states[1:]),1):
            if s!=a:sl.append((i,s,a))
            if d!=b:dl.append((d,b))
        return (states[0],states[-1],tuple(sl),tuple(dl))
    assert project(left)==project(right)
    def question(w):
        (s,d),(a,b)=visits(w)[-2:]
        assert s!=a
        return (d,s),d!=b
    assert question(left)==((3,3),True)
    assert question(right)==((4,3),False)
    for n in range(1,4):
        groups=defaultdict(set)
        for w in product(range(4),repeat=n+1):
            if w[0]!=w[-1] or not all(0<abs(a-b)<=2 for a,b in zip(w,w[1:])):continue
            if nodes[w[-2]][0]==nodes[w[-1]][0]:continue
            groups[project(w)].add(question(w))
        assert any(len(v)>1 for v in groups.values())==(n==3)
    print('PASS SDJ and JDS. First ambiguous final s return at three parent positions in this test.')


def verify():
    if not __debug__:raise ValueError('Enable assertions')
    completed_returns()
    within_labels()


if __name__=='__main__':
    verify()
