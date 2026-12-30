"""Conditional observation tests for ER157. They select no physical event.
e_X=(b1,s), e_Y=(b0,t). Assume both admitted and the arms keyed consistently.
The branch names X and Y abbreviate the queried relations, never assigned
route labels or basin colors. A slot indexes an actual event occurrence.
"""
from itertools import product, combinations
from collections import defaultdict, Counter
from math import comb

# Matched before/after pair profiles on all four u-spokes.
# Occupied endpoints have six alternative basin labels. The ordered pair
# records expose both coordinates; null q has no basin here.
V=('u','s','t','b0','b1')
X=('b1','s')
Y=('b0','t')
arms=V[1:]
def endpoints(state,e):
    return tuple(state[a] for a in e)
def project(state):
    return {a:endpoints(state,('u',a)) for a in arms}
def mixed(spokes):
    assert len({spokes[a][0] for a in arms})==1
    return tuple(tuple(spokes[a][1] for a in e) for e in (X,Y))
views=Counter()
for values in product(range(6),repeat=5):
    state=dict(zip(V,values))
    recovered=mixed(project(state))
    assert recovered==tuple(endpoints(state,e) for e in (X,Y))
    views[recovered]+=1
assert len(views)==6**4 and set(views.values())=={6}
print('PASS Matched u-spokes recover both ordered basin pairs on all 7776 labelings. Possible pair-of-pair values:',len(views))

# Supports are sets of actual changed sites in this structural test.
# A changed endpoint forces refresh. Extra relational refreshes are neither
# required nor excluded by the one-way incidence rule alone.
def hits(S,E):
    return tuple(bool(S.intersection(e)) for e in E)
def subsets(L):
    for n in range(len(L)+1):
        for s in combinations(L,n):
            yield frozenset(s)
def spokes_bits(S):
    return tuple(a in S or 'u' in S for a in arms)
masks=defaultdict(set)
for S in subsets(V):
    mandatory=hits(S,(X,Y))
    masks[spokes_bits(S)].add(mandatory)
    if len(S)<=1: assert mandatory!=(True,True)
    if mandatory==(True,True): assert len(S)>=2
assert len(masks)==16
assert Counter(map(len,masks.values()))=={1:15,4:1}
assert len(masks[(True,)*4])==4
assert len({spokes_bits({a}) for a in V})==5
assert {S for S in subsets(V) if len(S)==2 and all(hits(S,(X,Y)))}=={
    frozenset((x,y)) for x in X for y in Y}
print('PASS Exact endpoint-only controls. Five single-site changes have distinct spoke patterns. All-spokes is ambiguous with joint changes. Four minimum supports force both mixed refreshes.')

# Two ordered edge streams. At each portal occurrence one entry can appear
# on each of X,Y, possibly neither or both. XY records one common interval,
# not an internal ordering. No payload or other data constrains placement in
# this model. Distinct slot positions survive even for repeated generator IDs.
def alignments(k,m,n,j):
    if j<max(m+n-k,0) or j>min(m,n):return 0
    return comb(k,j)*comb(k-j,m-j)*comb(k-m,n-j)
def increment(prev,nxt):
    if nxt[:len(prev)]!=prev:raise ValueError('Non-prefix edge History')
    return nxt[len(prev):]
def hist(w):
    # stable distinct occurrence IDs local to each stream, no slot inferred
    old=((),())
    out=[old]
    for step in w:
        new=tuple(h+((e,len(h)),) if e in step else h for h,e in zip(old,'XY'))
        out.append(new)
        old=new
    return tuple(out)
def recover(trace):
    return tuple(''.join(e for p,q,e in zip(old,new,'XY') if increment(p,q))
                 for old,new in zip(trace,trace[1:]))
count=0
for k in range(8):
    histogram=Counter()
    for word in product(('','X','Y','XY'),repeat=k):
        trace=hist(word)
        assert recover(trace)==word
        m,n=map(len,trace[-1])
        histogram[m,n,word.count('XY')]+=1
        count+=1
    for m,n in product(range(k+1),repeat=2):
        for j in range(k+1):
            assert histogram[m,n,j]==alignments(k,m,n,j)
        assert sum(histogram[m,n,j] for j in range(k+1))==comb(k,m)*comb(k,n)
    if k==2:assert histogram[1,1,0]==histogram[1,1,1]==2
assert count==21845
try:
    increment(('a','b'),('b','a','c'))
except ValueError:
    pass
else:
    raise AssertionError('order mismatch was lost')
print('PASS Two-stream placement and exact prefix recovery through 7 portal slots,',count,'ordered words. A changed prefix was rejected.')

# Optional partial evidence: all visible endpoint changes have a logged
# contemporaneous refresh. Other slots may also have one. Test one stream
# since the unconstrained two-stream count is the Cartesian product.
def placements(k,d,m):
    return comb(k-d,m-d) if d<=m<=k else 0
checked=0
for k in range(8):
    allowed=tuple(subsets(range(k)))
    for required in allowed:
        d=len(required)
        possibilities=Counter(len(A) for A in allowed if required<=A)
        for m in range(k+2):
            checked+=1
            assert possibilities[m]==placements(k,d,m)
            assert (possibilities[m]==1)==(m in {d,k})
print('PASS Mandatory change slots and uniqueness criterion on',checked,'single-stream cases.')

# Test the sharper ordered before/after theorem without assuming a particular event.
def gap_count(cuts,entries):
    i=0
    stable=0
    count=1
    for a,b in (*zip(cuts,cuts[1:]),(cuts[-1],None)):
        if a==b:
            stable+=1
            continue
        start=i
        while i<len(entries) and entries[i]==(a,a): i+=1
        count*=comb(stable,i-start)
        if b is None:return count if i==len(entries) else 0
        if i>=len(entries) or entries[i]!=(a,b):return 0
        i+=1
        stable=0

def placements_by_enumeration(cuts):
    pairs=list(zip(cuts,cuts[1:]))
    return Counter(tuple(pairs[i] for i in sorted(slots)) for slots in subsets(range(len(pairs)))
                   if all(a==b or i in slots for i,(a,b) in enumerate(pairs)))
def ways(cuts,entries,one):
    # Independent dynamic program for arbitrary ordered blocks per interval.
    counts=Counter({0:1})
    for a,b in zip(cuts,cuts[1:]):
        nxt=Counter()
        for n,number in counts.items():
            if a==b:nxt[n]+=number
            prev=a
            for j in range(n,min(n+1,len(entries)) if one else len(entries)):
                if entries[j][0]!=prev:break
                prev=entries[j][1]
                if prev==b:nxt[j+1]+=number
        counts=nxt
    return counts[len(entries)]
assert gap_count(('P','P','Q','Q'),(('P','Q'),('Q','Q')))==1
assert gap_count(('P','P','Q','Q'),(('Q','Q'),('P','Q')))==0
assert gap_count(('P','P','Q','Q'),(('P','P'),('Q','Q')))==0
alphabet=tuple(product('PQ',repeat=2))
tested=0
for k in range(6):
    for cuts in product('PQ',repeat=k+1):
        brute=placements_by_enumeration(cuts)
        for m in range(k+1):
            for entries in product(alphabet,repeat=m):
                assert brute[entries]==gap_count(cuts,entries)==ways(cuts,entries,True)
                tested+=1
print('PASS Ordered transition gaps compared with explicit placements and recurrence on',tested,'binary-profile cases including conflicts.')
def all_blocks(cuts,entries):
    # Direct monotone interval assignments independent of the recurrence.
    k=len(cuts)-1
    from itertools import combinations_with_replacement
    for ds in combinations_with_replacement(range(k),len(entries)):
        z=list(cuts[:-1])
        for (a,b),i in zip(entries,ds):
            if z[i]!=a:break
            z[i]=b
        else:
            if tuple(z)==cuts[1:]:yield ds
n=0
for k in range(4):
    for cuts in product('PQ',repeat=k+1):
        for m in range(5):
            for entries in product(alphabet,repeat=m):
                assert sum(1 for _ in all_blocks(cuts,entries))==ways(cuts,entries,False)
                n+=1
print('PASS Ordered multi-entry intervals against independent enumeration on',n,'cases. This counts compatible placements, without assigning a joint witness.')

