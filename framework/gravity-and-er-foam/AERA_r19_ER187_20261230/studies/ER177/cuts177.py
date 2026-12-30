"""ER177 finite comparison of three resolved-cut hypotheses.

Cyclic neighbors and the optional truncated mean are from R61 §§3-5.
Neither the averaging operation at u, nor an operational generator, nor the
existence of X and Y is inferred. All results concern label consistency.
Run with assertions enabled, Python 3.11+. No imports beyond stdlib.
"""
from collections import Counter, defaultdict
from itertools import product

# a,b,c,d at (s,t,b0,b1).  Native X has lower order (b1,s).
# We present X's arguments in reversed order solely for the comparison at u.
def profiles(z):
    a,b,c,d=z
    return ((a,b),(a,d),(c,b),(c,d))

def shared(z):
    return len(set(profiles(z)[:3]))==1

def Q(pair):
    return sum(pair)//2

def same_readout(z):
    return len({Q(p) for p in profiles(z)[:3]})==1

def neighbor(x,sign):
    return 1+(x-1+sign)%6

def step(z,delta):
    return tuple(neighbor(x,h) for x,h in zip(z,delta,strict=True))

def readout(z):
    return (Q(z[:2]),*z[1:])

def audit():
    assert __debug__
    signs=(-1,1)
    C=range(1,7)
    universe=set(product(C,repeat=4))
    equal={z for z in universe if shared(z)}
    coarse={z for z in universe if same_readout(z)}
    assert equal<coarse<universe
    assert (len(equal),len(coarse),len(universe))==(36,121,1296)
    assert equal=={(a,b,a,b) for a,b in product(C, repeat=2)}
    assert Counter(readout(x)[0] for x in coarse)=={1:8,2:24,3:40,4:32,5:16,6:1}

    # Every local ordered pair either stays or makes one coordinate crossing.
    coord={d for d in product((-1,0,1),repeat=4)
           if any(d) and all(sum(map(abs,p))<=1 for p in profiles(d))}
    compatible={(x,d) for x in equal for d in coord if step(x,d) in equal}
    assert compatible=={(x,d) for x in equal for h in signs for d in [(h,0,h,0),(0,h,0,h)]}
    print('PASS strict profile graph, 36 cells,',len(compatible),'oriented local comparisons')
    strict_moves={(x,h) for x in equal for h in signs if (x,(h,0,h,0)) in compatible}
    assert len(strict_moves)==72
    for name,cuts,count,both in (('distinct',universe,2592,72),('common color',coarse,60,30),('common ordered pair',equal,0,0)):
        # s changes at a single closed comparison, t,b0,b1 remain fixed.
        fixed={(z,h) for z in cuts for h in signs if step(z,(h,0,0,0)) in cuts}
        assert len(fixed)==count
        for z,h in fixed:
            y=step(z,(h,0,0,0))
            assert tuple(i for i,(l,r) in enumerate(zip(profiles(z),profiles(y))) if l!=r)==(0,1)
        # Now compare strict endpoints whose s and b0 both change, t,b1 fixed.
        kinds=Counter()
        for x,h in strict_moves:
            y=step(x,(h,0,h,0))
            assert x in cuts and y in cuts
            s=step(x,(h,0,0,0))
            b=step(x,(0,0,h,0))
            assert s!=b and step(s,(0,0,h,0))==step(b,(h,0,0,0))==y
            kinds[int(s in cuts)+int(b in cuts)]+=1
            if cuts==coarse:
                assert (s in cuts)==(b in cuts)==(Q(x[:2])==Q(y[:2]))
        assert (kinds[2],kinds[1],kinds[0])==(both,0,72-both)
        print('PASS',name,'states',len(cuts),'s-only neighbor changes',len(fixed),
              'serial label comparisons of both orders / neither',kinds[2],kinds[0])

    # Exhaust every unequal pair of s labels without a neighbor assumption.
    edges={(x,y) for x in coarse for y in coarse if x!=y and x[1:]==y[1:]}
    derived=set()
    for lo,b in product(range(1,6),C):
        if (lo+b)%2==0:
            for c in (lo,lo+1):
                z=(lo,b,c,b);w=(lo+1,b,c,b)
                derived.update([(z,w),(w,z)])
    assert edges==derived and len(edges)==60
    assert all((x in equal)!=(y in equal) for x,y in edges)
    fibers=defaultdict(set)
    for x in coarse:
        fibers[readout(x)].add(x)
    assert Counter(map(len,fibers.values()))=={1:61,2:30}
    for x in universe:
        A,X,Y=profiles(x)[:3]
        assert (A[0],A[1],Y[0],X[1])==x
    for vals in fibers.values():
        if len(vals)==2:
            per_start=[{h for h in signs if step(x,(h,0,0,0)) in coarse} for x in vals]
            assert set.intersection(*per_start)==set() and set.union(*per_start)==set(signs)
        else:
            assert all(step(x,(h,0,0,0)) not in coarse for x in vals for h in signs)
    print('PASS common-color s-only edges exactly 60, all adjacent, all toggle strict equality.')
    print('PASS at fixed common color and (t,b0,b1), 61 singleton and 30 double fibers. No common signed change in a double fiber.')

    # Compare coarse-only and exact-state closure on each double fiber.
    # This does not define a native action. Inputs and outputs here are
    # labels only, and all discarded information stays outside this test.
    doubles=0
    for vals in fibers.values():
        if len(vals)!=2:
            continue
        doubles+=1
        x,y=sorted(vals)
        assert (x,y) in edges and (y,x) in edges
        maps=Counter()
        for pair in product(vals,repeat=2):
            z=dict(zip((x,y),pair))
            if any(z[z[w]]!=z[w] for w in vals):
                continue
            coarse_only=len(set(pair))==1
            delivered=sum(z[w]==w for w in vals)
            stable_sent=sum(z[v]==v and z[w]==w for v,w in ((x,y),(y,x)))
            maps[coarse_only,delivered,stable_sent]+=1
        assert maps=={(True,1,0):2,(False,2,2):1}
    assert doubles==30
    print('PASS all idempotent maps within each double label fiber. A coarse-only map cannot keep a changed s from a stable start under the same rule.')
    print('PASS the ordered A, X and Y projections recover all four labels on 1,296 assignments.')

if __name__=='__main__':
    audit()
