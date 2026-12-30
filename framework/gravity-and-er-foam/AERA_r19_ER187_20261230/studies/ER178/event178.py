"""Endpoint-triggered X refreshes in two authorized local History reads.

The input is an abstract ordered word of occurrences with three role flags.
An occurrence has an order in that word. This index is for the test only.
No physical clock, native event ordering rule or P1 log access is assumed.
"""
from itertools import product,combinations
from collections import Counter
roles='sdu'    # d is the b1 site here, not its label
supports=tuple(frozenset(t) for r in (1,2,3) for t in combinations(roles,r))

def journal(word,i):
    return [(j,S & {i,'u'}) for j,S in enumerate(word) if S & {i,'u'}]

def rebuild(word):
    # Each restriction sees only its own changed endpoints, a common
    # occurrence key and recoverable order across the two journals.
    events={}
    for i in 'sd':
        for key,R in journal(word,i):
            if i in R:
                events.setdefault(key,set()).add(i)
    return [(key,events[key]) for key in sorted(events)]

def projected(word):
    return [(key,R & {'s','d'}) for key,R in enumerate(word) if R & {'s','d'}]

def blind(word):
    # Lose both links and alignment. Keep full order in each projection.
    return tuple(tuple(R for j,R in journal(word,i)) for i in 'sd')

def verify():
    total=0
    joint=Counter()
    for n in range(5):
        for word in product(supports,repeat=n):
            expected=projected(word)
            assert rebuild(word)==expected
            total+=1
            sides=sum(i in R for i in 'sd' for _,R in journal(word,i))
            double=sum(R>={'s','d'} for R in word)
            assert sides-len(expected)==double
            joint[bool(double)]+=1
    assert total==2801
    s,d,sd,u=map(frozenset,('s','d','sd','u'))
    assert blind((s,d))==blind((d,s))==blind((sd,))
    assert len({tuple(projected(w)) for w in ((s,d),(d,s),(sd,))})==3
    assert journal((s,), 's')==journal((s,d),'s') and projected((s,))!=projected((s,d))
    assert rebuild((u,))==[]
    assert not rebuild((frozenset(),)) # a separate edge-only effect needs extra input
    assert rebuild((s,s))==[(0,{'s'}),(1,{'s'})]
    print('PASS',total,'ordered support words. Joining the two synchronized role histories recovers each endpoint-triggered X refresh once.')
    print('PASS',joint[True],'words contain a shared s,b1 change. Unlinked histories may miss order or the distinction between joint and separate changes.')

if __name__=='__main__':verify()
