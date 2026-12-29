"""ER131. Exhaustive, once-only structural registration checks.
The comparison alphabet is exactly the four R10 registrations. It contains
no physical transport, no rule permitting a new use of a seam and no weights.
"""
from itertools import permutations,product
from collections import Counter
from math import factorial

P=(1,2,3,4)
W=tuple(w for n in range(5) for w in permutations(P,n))
def S(w):return frozenset(w)
def after(w):return {j:w+(j,) for j in P if j not in w}
def ends(w):return w[-1:]==(1,)

def least(seed):
    seen={seed}
    counts=[1]
    while True:
        enlarged=seen|{z for w in seen for z in after(w).values()}
        if enlarged==seen:return seen,counts
        seen=enlarged;counts.append(len(seen))

def check(t,r10):
    if t.hosts=='AB':
        assert len(t.q)==2 and len({t.pi[i] for i in t.g if i[-1]==0})==7
        assert {t.a,t.b}==t.q and t.v==frozenset([t.v0])
        print('PASS R01. One pair joins eight lower positions into seven. The upper partner at v is a separate singleton.')
        return
    assert t.hosts=='ABCD'
    assert [e[0] for e in r10['ep']]==['p1','p2','p3','p4']
    assert len(set(sum(([e[1:3],e[3:]] for e in r10['ep']),[])))==8
    assert {t.a,t.b}==t.q and not t.F&t.S
    assert t.u0[-1]==t.v0[-1]==1 and len(t.u)==len(t.v)==1
    partitions={}
    for w in W:
        edges=[r10['ep'][i-1] for i in w]
        _,classes,labels=r10['quotient'](list(r10['s2'].values()),edges)
        record=frozenset(frozenset(c) for c in classes)
        assert len(record)==16-len(w)
        assert all(len(c)==1 or (len(c)==2 and all(labels[i]=='N' for i in c)) for c in record)
        assert all(len(c)==1 for c in record if any(labels[i]=='E' for i in c))
        assert partitions.setdefault(S(w),record)==record
        assert all(t.v0 not in seam and t.u0 not in seam for seam in t.S)
    assert len(partitions)==len(set(partitions.values()))==16
    L,steps=least(())
    assert L==set(W) and steps==[1,5,17,41,65]
    reach,n=least((1,))
    assert n==[1,4,10,16] and len({S(w) for w in reach})==8
    assert sum(len(after(w)) for w in reach)==15
    arcs={(w,z) for w in W for z in after(w).values()}
    covers={(S(w),S(z)) for w,z in arcs}
    assert (len(arcs),len(covers))==(64,32)
    assert all(not any(s<r<t0 for r in partitions) for s,t0 in covers)
    assert all((s,t0) in covers for s in partitions for t0 in partitions if s<t0 and len(t0-s)==1)
    assert len({(a,b) for a,b in covers if b-a=={1}})==8
    print('PASS R10. All 65 ordered prefixes, 64 appends, 16 distinct partitions and 32 inclusion covers, 8 adding P1. Each new join removes exactly one lower class.')
    print('PASS Reachability from (P1). Sizes 1,4,10,16 then fixed. 15 appends and 8 distinct supports. The four registrations identify lower ports only.')
    # First test immediate outputs against every registered key,
    # then against possible outputs of the same form.
    L=[w for w in W if ends(w)]
    R=[w for w in W if 1 in w]
    assert len(L)==16 and len(R)==49
    assert set(L)=={after(w)[1] for w in W if 1 not in w}
    stats=[]
    for k in range(1,5):
        l=[w for w in L if len(w)==k];r=[w for w in R if len(w)==k]
        assert all(sum(S(h)==s for h in l)==factorial(k-1) for s in {S(z) for z in l})
        pairs=[(w,z) for w in l for z in r if S(w)==S(z)]
        stats.append((len(l),len(r),len(pairs),sum(ends(z) for w,z in pairs),sum(w==z for w,z in pairs)))
    assert stats==[(1,1,1,1,1),(3,6,6,3,3),(6,18,36,12,6),(6,24,144,36,6)]
    assert [sum(a) for a in zip(*stats)]==[16,49,187,52,16]
    print('PASS Matching ledger candidates by depth. Columns are P1-last, P1-present, support pairs, both-last support pairs, identical pairs.')
    for k,row in enumerate(stats,1): print(k,*row)
    print('Totals 16 49 187 52 16')
    # A path is rejected under the conditional identity comparison if
    # any internal append crosses classes. No witness is manufactured.
    assert all(w!=z and S(w)!=S(z) and len(w)!=len(z) for w,z in arcs)
    print('PASS All 64 internal test appends change length, exact word and registered support. Requiring strict equality of any of those would rule out every such in-regime append.')

def refine(read):
    def color(items):
        tab={}
        return {w:tab.setdefault(signature,len(tab)) for w,signature in items}
    c=color((w,read(w)) for w in W)
    sizes=[len(set(c.values()))]
    while True:
        d=color((w,(c[w],tuple(c.get(w+(i,),-1) for i in P))) for w in W)
        sizes.append(len(set(d.values())))
        if c==d:return c,sizes
        c=d

def predictive():
    tests=[('support',S,[16,16]),
           ('support and P1-last',lambda w:(S(w),ends(w)),[23,23]),
           ('support and exact immediate receipt',lambda w:(S(w),w if ends(w) else None),[31,39,39]),
           ('full word',lambda w:w,[65,65])]
    for name,obs,counts in tests:
        c,sizes=refine(obs)
        assert sizes==counts
        assert all(obs(w)==obs(z) and set(after(w))==set(after(z)) and
                   all(c[after(w)[i]]==c[after(z)[i]] for i in after(w))
                   for w,z in product(W,repeat=2) if c[w]==c[z])
        print('PASS',name, 'class counts',sizes)
    assert S((2,3))==S((3,2)) and after((2,3))[1]!=after((3,2))[1]

def joint():
    # Test existential composition of witnesses from one fixed initial state.
    # A toy pair of records lets each side be empty, left-only, right-only or both.
    R=({0},{1},{0,1},set())
    both=agree=0
    for L,D in product(R,repeat=2):
        both+=bool(L and D)
        agree+=bool(L&D)
        assert bool(L&D)==any(i in D for i in L)
    assert (both,agree)==(9,7)
    print('PASS Two-record interface comparison. 9 pairs have both sides nonempty, 7 have an actual record in common. No physical record is inferred.')

