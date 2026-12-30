"""ER178. Projected reads and preceding cuts on the conditional ER177 toy domain.

No implicit History access, shared chart, unchanged identity, generator, or
closure is supplied by these checks. a,b,c,d are the basin labels at s,t,b0,b1.
k is the common u color under the ER177 three-chart hypothesis. Python 3.11+.
"""
from collections import defaultdict, Counter
from itertools import product

C=range(1,7)
def q(a,b):
    return (a+b)//2

def candidates(a,k):
    return set(C).intersection((2*k-a,2*k+1-a))

D={x:q(x[0],x[1]) for x in product(C,repeat=4)
                  if q(x[0],x[1])==q(x[0],x[3])==q(x[2],x[1])}

def observation(x):
    return (x[0],D[x])

def choice(x):
    a,b,c,d=x
    k=D[x]
    actual=[r for r in C if r!=a and (r,b,c,d) in D]
    expected=a+(1 if (a+b)%2==0 else -1)
    assert actual==([expected] if b==d and expected in C else [])
    return expected-a if actual else 0  # zero encodes no changed s value

def cuts():
    assert len(D)==121
    su=defaultdict(set)
    for x in D:
        su[observation(x)].add(x)
    assert len(su)==21
    for (a,k),group in su.items():
        P=candidates(a,k)
        assert group=={(a,b,c,d) for b,d in product(P,repeat=2)
                                for c in candidates(b,k)}
        assert {x[3] for x in group}=={x[1] for x in group}==P
        assert {x[1::2] for x in group}==set(product(P,repeat=2))
        offsets=defaultdict(set)
        for x in group:
            _,b,c,d=x
            eps_A=a+b-2*k
            eps_X=a+d-2*k
            assert {eps_A,eps_X}<={0,1}
            assert d==2*k-a+eps_X
            eta=eps_A+eps_X
            offsets[eta].add(d)
            assert choice(x)==(1-eta if a+1-eta in C else 0)
        if len(P)==2:
            assert set(offsets)=={0,1,2} and offsets[1]==P
        if len(P)==1:
            assert len({choice(x) for x in group})==1
        if len(P)==2:
            assert {choice(x) for x in group}=={0}|{
                step for step in (-1,1) if a+step in C}
    # Number of distinct views, number fixing X labels, and views
    # forcing an alternate, no alternate, or an ambiguous choice.
    views=[
        ('u',     (4,),     (6,1,0,1,5)),
        ('su',    (0,4),    (21,6,5,1,15)),
        ('A',     (0,1),    (36,6,5,6,25)),
        ('X',     (0,3),    (36,36,5,6,25)),
        ('su+B',  (0,4,2,3),(91,91,35,31,25)),
        ('A+X',   (0,1,3),  (66,66,30,36,0)),
    ]
    for name,I,total in views:
        groups=defaultdict(list)
        for x,k in D.items():
            groups[tuple((*x,k)[i] for i in I)].append(x)
        fixed=sum(len({(x[0],x[3]) for x in group})==1 for group in groups.values())
        choices={key:{choice(x) for x in group} for key,group in groups.items()}
        positive={k for k,H in choices.items() if H in ({1},{-1})}
        negative={k for k,H in choices.items() if H=={0}}
        mixed={k for k,H in choices.items() if len(H)>1}
        answer=len(groups),fixed,len(positive),len(negative),len(mixed)
        if name=='su':
            assert positive=={(2,1),(4,2),(6,3),(2,4),(4,5)}
            assert negative=={(6,6)}
            assert sum(len(H)==3 for H in choices.values())==10
        assert answer==total
        print('PASS',name,'views, X labels fixed, forced changed direction, no change, ambiguous',answer)

def traces():
    groups=defaultdict(set)
    for x,y in product(D,repeat=2):
        if x[2:]!=y[2:] or (x[0]-y[0])%6 not in (1,5) or (x[1]-y[1])%6 not in (0,1,5):
            continue
        pair=observation(x),observation(y)
        groups[pair].add((x,y))
        L0,L1=(2*k-a for a,k in pair)
        assert abs(L0-L1)==1
        assert set.intersection(*(candidates(a,k) for a,k in pair))=={x[3]}=={max(L0,L1)}
    assert len(groups)==60 and sum(map(len,groups.values()))==160
    assert Counter(map(len,groups.values()))=={1:10,2:20,3:10,4:20}
    hidden=0
    for ((_,k0),(_,k1)),cuts in groups.items():
        assert len({x[3] for x,y in cuts})==1
        if k0==k1:
            hidden+=1
            assert {x[1]==y[1] for x,y in cuts}=={False,True}
            for x,y in cuts:
                if x[1]==y[1]:
                    assert x[1]==x[3] and choice(y)==x[0]-y[0]
        else:
            assert all(x[1]!=y[1] for x,y in cuts)
    assert hidden==30
    print('PASS 160 B-fixed neighboring comparisons give 60 s-u traces. All identify d. All 30 hidden traces admit s-only and joint histories.')
    high=(2,1,1,1)
    first=(1,1,1,1)
    second=(1,2,1,1)
    assert observation(first)==observation(second)==(1,1)
    assert choice(first)==1 and choice(second)==0
    for p,q0 in ((high,first),(first,high),(high,second),(second,high)):
        assert (p,q0) in groups[observation(p),observation(q0)]
    third=(1,1,1,2)
    assert observation(third)==observation(first) and third[3]!=first[3]
    print('PASS Two repeatable label comparisons with identical s-u and X-label histories have different next s-only eligibility. No operational admission assumed.')

def A_alone():
    # Remove X/Y entirely. With t unchanged and color required to remain
    # the same, only the fixed-A two-value cases admit a changed s label.
    counts=Counter()
    for a,b in product(C,repeat=2):
        k=q(a,b)
        alt=candidates(b,k)-{a}
        counts[len(alt)]+=1
        for r in alt:
            assert candidates(a,k)&candidates(r,k)=={b}
        for r in C:
            if (r-a)%6 in (1,5):
                assert candidates(a,k)&candidates(r,q(r,b))=={b}
    assert counts=={0:6,1:30}
    print('PASS A alone admits 30 same-color directed alternatives at fixed t across 36 starts. A previous odd s contrast with t unchanged recovers b, not X.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required.')
    cuts();traces();A_alone()
