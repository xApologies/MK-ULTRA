"""Exact finite controls for the proposed ER201 question. Python 3.9+, no external input."""
from collections import Counter, defaultdict
from itertools import product, combinations
from functools import lru_cache
import json
if not __debug__:
    raise SystemExit('Run without -O')

@lru_cache(None)
def successors(z):
    # Stored order s,t,b0,b1. Both signs, nonzero single transfers only.
    out=[]
    for r,d in ((0,1),(3,2),(0,3),(1,2)):
        for m in range(-7,8):
            if not m: continue
            w=list(z)
            w[r]-=m
            w[d]+=m
            if min(w)>=0 and max(w)<=7: out.append(tuple(w))
    return out

@lru_cache(None)
def P(z):
    return frozenset(w[:2] for w in successors(z))

def high(z,i):
    s,t=z[:2]
    pos=i<=7-s
    ask=(s+(i if pos else i-8),t)
    assert ask[0] in range(8) and ask[0]!=s
    return (ask in P(z))==pos

def readings(z):
    for i in range(1,8): assert high(z,i)==(z[3]>=i)

def budget(z,js):
    depths=[]
    for j in js:
        y=(z[0],z[1],z[2]+z[3]-j,j)
        opts=js
        d=0
        while len(opts)>1:
            i=len(opts)//2
            opts=opts[i:] if high(y,opts[i]) else opts[:i]
            d+=1
        assert opts==[j]
        depths.append(d)
        assert js[sum(high(y,i) for i in js[1:])]==j
    assert max(depths)==(len(js)-1).bit_length()

def controls():
    profile=Counter()
    by_dist=Counter()
    count=Counter()
    for z in product(range(8),repeat=4):
        readings(z)
        charts=(z[:2],(z[0],z[3]),(z[2],z[1]))
        A,X,Y=charts
        assert (A[0],A[1],Y[0],X[1])==z
        # For a one-step prefix star, a left adjoint must take each
        # observed leaf to a leaf below every parent preimage.
        leaf_ok=all(any(all(u==w for w in successors(z) if w[:2]==a)
                        for u in successors(z) if u[:2]==a) for a in P(z))
        assert leaf_ok==(len(P(z))==len(successors(z)))
        s,t,b,j0=z
        H=b+j0
        groups=defaultdict(list)
        for w in successors(z):
            groups[w[:2]].append(w)
            count['single_transfers']+=1
        assert all(A==(s,t) or len(group)==1 for A,group in groups.items())
        js=sorted(w[3] for w in groups[s,t])
        assert js==[j for j in range(max(0,H-7),min(7,H)+1) if j!=j0]
        profile[len(js)]+=1
        count['ordered_A_first_collision_sources']+=int(len(js)>1)
        count['tagged_first_steps_with_second_A_collision']+=sum(len(P(w))<len(successors(w)) for w in successors(z))
        count['sources_with_second_A_collision_given_first_tag']+=int(any(len(P(w))<len(successors(w)) for w in successors(z)))
        if not js: continue
        budget(z,js)
        count['B_moves']+=len(js)
        hit=False
        for j,k in combinations(js,2):
            a=P((s,t,H-j,j))
            b=P((s,t,H-k,k))
            gain=sum(int(i<=7-s)+int(i<=H+t-7) for i in range(j+1,k+1))
            loss=2*(k-j)-gain
            assert (len(b-a),len(a-b))==(gain,loss)
            d=max(gain,loss)
            by_dist[d]+=1
            count['B_pairs']+=1
            expected=k==j+1 and min(7-s,H+t-7)<k<=max(7-s,H+t-7)
            # Exhaustive single-outcome erasures on both sides.
            left={a}|{a-{v} for v in a}
            right={b}|{b-{v} for v in b}
            assert bool(left & right)==expected==(d==1)
            if expected:
                hit=True
                assert left & right=={a & b}
        count['sources_with_single_omission_collision']+=int(hit)
    assert sum(profile.values())==4096 and count['B_pairs']==37632
    y=(1,1,3,4)
    yy=(1,1,4,3)
    assert {y,yy}<=set(successors((1,1,2,5)))
    assert P(y)-P(yy)=={(5,1)} and P(yy)-P(y)=={(1,5)}
    return dict(count),dict(profile),dict(by_dist)

def witness():
    # A,B,C are index sets in one common receiving family. Check all attainable
    # counts of joint witnesses conditional on all singles and pair counts.
    nclasses=0
    ambiguous=0
    for n in range(1,7):
        tab=defaultdict(set)
        for x,y,v in product(range(1<<n),repeat=3):
            pop=lambda z: bin(z).count('1')
            key=tuple(map(pop,(x,y,v,x&y,x&v,y&v)))
            tab[key].add(pop(x&y&v))
        for (a,b,c,p,q,r),values in tab.items():
            L=max(0,p+q-a,p+r-b,q+r-c)
            U=min(p,q,r,n-a-b-c+p+q+r)
            assert values==set(range(L,U+1))
            nclasses+=1
            ambiguous+=int(L==0<U)
        if n<4: assert ambiguous==0
        if n==4: assert tab[(2,2,2,1,1,1)]=={0,1}
    return dict(max_family=6,distinct_count_profiles=nclasses,
                existence_ambiguous=ambiguous,first_ambiguous_size=4)

if __name__=='__main__':
    counts,hist,d=controls()
    print(json.dumps(dict(model='Conditional full R17 square. Counts are combinatorial.',
        counts=counts,sources_by_number_of_nonzero_B_alternatives=hist,
        unordered_B_pairs_by_minimum_per_row_omission_budget=d,
        synthetic_witness_controls=witness()),indent=2,sort_keys=True))
