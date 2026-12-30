"""ER150. Conditional D2A, D4 and D8 tests. No current P1 dependency is assumed."""
from itertools import product, permutations
from math import prod, factorial
from collections import Counter
from byte150 import take_step, steps, profiles

# Four occupied roles in chart correspondence order a0,a1,u,u* and b0,b1,v,v*.
I=range(4)
part=[p for p in product(I,repeat=4) if tuple(dict.fromkeys(p))==tuple(range(len(set(p))))]
assert len(part)==15
desc=rev=0
for p,q in product(part,repeat=2):
    forward=all(p[i]!=p[j] or q[i]==q[j] for i,j in product(I,repeat=2))
    backward=all(p[i]==p[j] or q[i]!=q[j] for i,j in product(I,repeat=2))
    maps=[f for f in product(sorted(set(q)),repeat=len(set(p))) if all(f[p[i]]==q[i] for i in I)]
    assert len(maps)==int(forward)
    assert any(len(set(f))==len(f) for f in maps)==(forward and backward)==(p==q)
    desc+=forward
    rev+=forward and backward
assert (desc,rev)==(60,15)
print('PASS D2A. Of 225 pairs of tagged partitions, 60 give a vertex map, 15 give a vertex bijection.')

# At two distinct realized roles, label e by ordered endpoints and a local token index.
def arrows(ns):
    return [(i,1-i,k) for i,n in enumerate(ns) for k in range(n)]
def counts(a,b):
    A,B=arrows(a),arrows(b)
    maps=[f for f in product(B,repeat=len(A)) if all(t[:2]==e[:2] for e,t in zip(A,f))]
    inv=sum(len(set(f))==len(A)==len(B) for f in maps)
    assert len(maps)==prod(y**x for x,y in zip(a,b))
    assert inv==(prod(map(factorial,a)) if a==b else 0)
    # All source-target constraints here are independent except for bijectivity.
    return len(maps),inv
simple=Counter()
for a,b in product(list(product(range(3),repeat=2)),repeat=2):
    n,m=counts(a,b)
    if max(a+b)<=1 and sum(a) and sum(b):simple[bool(n),bool(m)]+=1
assert simple=={(False,False):4,(True,False):2,(True,True):3}
print('PASS D8. 81 multiplicity comparisons. For 9 pairs of nonempty simple supports, 5 admit the forward map and 3 admit the reversible map.')

# Only if the two orderings share a required token index, both must accept the SAME assignment.
def allowed(mask):
    return {p for p in permutations(range(2)) if all(mask & (1<<(2*i+j)) for i,j in enumerate(p))}
both=joint=0
for x,y in product(range(16),repeat=2):
    a,b=allowed(x),allowed(y)
    both+=bool(a and b)
    joint+=bool(a&b)
    assert (a&b)==allowed(x&y)
assert (both,joint)==(49,31)
print('PASS Coupled profile test. Of 256 pairs of eligibility tables, 49 have separate bijections and 31 have a common one.')

# Abstract relabeling of one oriented boundary carrying two ordered profiles.
# The chart information is the host plus role. Each incident edge refreshes,
# retaining a bound old/new event record. The mark is an external fixed reference.
def tag(h,i):return (h, i)
def cached(h,p):
    return tuple(((tag(h,i),p[i]),(tag(h,1-i),p[1-i])) for i in (0,1))
def state(h,p,log):
    return h,p,cached(h,p),log,('inherited identity','external mark')
def mirror(s):
    h,p,cache,log,w=s
    def change(x):return ('B' if x[0]=='A' else 'A',x[1])
    cache2=tuple(tuple((change(x),v) for x,v in pair) for pair in cache)
    return change((h,None))[0],p,cache2,tuple((change(x),d,u,v) for x,d,u,v in log),w
def refresh(s):
    h,p,cache,log,w=s
    return h,p,cached(h,p),log,w
def event(s,k):
    h,p,cache,log,w=s
    q=take_step(p,k)
    i,d=k
    return h,q,cache,log+((tag(h,i),d,p[i],q[i]),),w
walks=0
for p,k,l in product(profiles,steps,steps):
    a=state('A',p,())
    b=state('B',p,())
    assert mirror(a)==b
    for t in [k,l]:
        old=a
        a,b=event(a,t),event(b,t)
        assert mirror(a)==b and a[3][:-1]==old[3]
        a,b=refresh(a),refresh(b)
        assert refresh(a)==a and mirror(a)==b and mirror(b)==a
        assert a[4]==b[4]==old[4] and all(x!=y for x,y in zip(old[2],a[2]))
    walks+=1
assert walks==576
print('PASS Reflected copy. 576 two-crossing comparisons preserve the external mark and identity tag, ordered appends and both refreshed profiles. This is a conditional construction.')

