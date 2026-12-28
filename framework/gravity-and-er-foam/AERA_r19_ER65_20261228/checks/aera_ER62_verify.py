#!/usr/bin/env python3
"""ER62. Exact tests for two pre-R2 beads. Python 3.9+, standard library.
Run without arguments for proofs on the finite controls, --example for input,
or --case FILE to evaluate a JSON example. Numbers are integers or strings
with exact decimal or rational values. Reject floats. Profiles are finite
(zero tail) and have common depth indexing starting at 0 within each bead.

The optional 'layers' dictionary is the amount histogram at one depth of the
FULL pre-R2 state on the specific isolated Figure 6.8 graph (ER43 numbering).
It is a conditional observation, never inferred from the core profile.
Rows c0, c2, c4 have five entries, in radius order 0 to 4. 's0_r4' is an
optional extra amount. The ER43 endpoints are a separate illustrative marking.
No observation is taken to be continuity, and no transfer law is supplied.

Sources at xApologies/MK-ULTRA 155a31e5c530ae09ab2a6542ff984a9f42981370
framework/aera/r19/edition/chapters/{0006-Mass,N-Nature,0032-C17}.md
framework/gravity-and-er-foam/AERA_r19_ER52_20261227/checks/aera_ER43_verify.py
"""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def amount(x):
    require(type(x) in (int, str, F), "use integers or rational strings")
    x = F(x)
    require(x >= 0, "negative amount")
    return x

def vector(xs, n=None):
    require(isinstance(xs, (list, tuple)) and xs and (n is None or len(xs)==n),
            "wrong length or empty vector")
    return list(map(amount, xs))

def profile(core, full):
    k = vector(core)
    y = vector(full, len(k))
    diff = [b-a for a,b in zip(k,y)]
    deficit = sum(-v for v in diff if v < 0)
    excess = sum(v for v in diff if v > 0)
    common = sum(min(a,b) for a,b in zip(k,y))
    require(common+deficit == sum(k) and common+excess == sum(y), "matching")
    return dict(difference=diff, total_difference=sum(diff), shortfall=deficit,
                excess=excess, max_same_depth_match=common,
                unchanged_core_nonnegative_residual_possible=deficit == 0)

# s0,...,s8,c0,c2,c4, with all internal edges undirected, unit lengths.
edges = [(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
hubs = {'c0':9,'c2':10,'c4':11}
ports = {'A':(0,2,4,1),'B':(0,2,4,3)}

@lru_cache(None)
def rows(center):
    dist = {center:0}
    for i in range(12):
        for a,b in edges:
            for u,v in ((a,b),(b,a)):
                if dist.get(u)==i and v not in dist:
                    dist[v]=i+1
    require(len(dist)==12, "disconnected graph")
    return [[int(dist[j]==r) for j in range(12)] for r in range(max(dist.values())+1)]

matrix = [r for hub in hubs.values() for r in rows(hub)]
extra = rows(0)[4]
mode = [0,1,0,-1,0,1,0,0,-1,0,0,0]

def rank(rows_in):
    m = [list(map(F,row)) for row in rows_in]
    i = 0
    for j in range(len(m[0])):
        p = next((p for p in range(i,len(m)) if m[p][j]),None)
        if p is None:
            continue
        m[p],m[i] = m[i],m[p]
        m[i] = [x/m[i][j] for x in m[i]]
        for p,row in enumerate(m):
            if p!=i and row[j]:
                m[p] = [x-row[j]*y for x,y in zip(row,m[i])]
        i+=1
    return i

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def observe(x):
    return {name:[dot(r,x) for r in rows(center)] for name,center in hubs.items()}

def solve(h, bead, p=None):
    """Sharp intervals for an additive nonnegative trial amount. Validate all rows."""
    require(bead in ports and set(h) in (set(hubs),set(hubs)|{'s0_r4'}), "layer keys")
    hx = {key:vector(h[key],5) for key in hubs}
    a,b,c = hx.values()
    x0,x2,x4 = a[1]-b[0]-c[0], b[1]-a[0]-c[0], c[1]-a[0]-b[0]
    U,V,W = a[2]-x2-x4, b[2]-x0-x4, c[2]-x0-x2
    lo,hi = max(F(0),V-W),min(U,V)
    if 's0_r4' in h:
        q = amount(h['s0_r4'])+V-W
        lo,hi=max(lo,q),min(hi,q)
    require(lo<=hi,"empty admissible interval")
    ends = []
    for q in (lo,hi):
        x=[x0,q,x2,V-q,x4,W-V+q,a[4],c[4],U-q,a[0],b[0],c[0]]
        require(min(x)>=0 and observe(x)==hx,"inconsistent layer amounts")
        if p is not None:
            require(sum(x)==amount(p),"layers disagree with pre-R2 depth amount")
        ends.append(x)
    bounds = [sorted(pair) for pair in zip(*ends)]
    total = sorted(sum(x[i] for i in ports[bead]) for x in ends)
    return dict(s1_interval=[lo,hi],site_bounds=bounds,contact_sum_bounds=total,
                all_sites_recovered=(lo==hi),joint_endpoints=ends)

def beadcase(case):
    require(isinstance(case,dict) and set(case)==set(ports),"specify A and B")
    out={}
    for label,d in case.items():
        require(set(d) in ({"core","full"},{"core","full","pre_R2","layers","depth"}),
                "use core/full or supply pre_R2, layers and depth as well")
        ans = {"T4_T5":profile(d["core"],d["full"])}
        if 'layers' in d:
            before = vector(d["pre_R2"])
            depth = d["depth"]
            require(type(depth)==int and 0<=depth<len(before), "depth index")
            ans["conditional_localization"]=solve(d["layers"],label,before[depth])
        out[label]=ans
    return out

def example():
    # Artificial finite arithmetic, no inference that these are realized profiles.
    x=[0,1,0,0,0,1,0,0,0,0,0,0]
    return {b:dict(core=[1,1],full=[2,1],pre_R2=[2,1],depth=0,
                   layers={**observe(x),**({'s0_r4':1} if b=='B' else {})}) for b in ports}

def delta(n,arcs):
    out=[0]*n
    for i,j,w in arcs:
        out[i]-=w
        out[j]+=w
    return out

def recover_stock(size, jumps, total):
    """Conditional (13) on one connected component with known total.

    jumps are (i,j,C_j-C_i) triples on zero-based sites. Each edge may be
    provided once. No geometry, flux or rate is used to set a jump. Returns
    exact values. The caller checks any additional physical domain conditions.
    """
    require(type(size) is int and size>0, "positive integer number of sites required")
    require(type(total) in (int,str,F), "exact total required")
    adj=[[] for _ in range(size)]
    for i,j,value in jumps:
        require(type(i) is int and type(j) is int and 0<=i<size and 0<=j<size, "bad edge")
        require(type(value) in (int,str,F), "exact signed difference required")
        d=F(value)
        adj[i].append((j,d))
        adj[j].append((i,-d))
    z=[None]*size
    z[0]=F(0)
    todo=[0]
    while todo:
        i=todo.pop()
        for j,d in adj[i]:
            if z[j] is None:
                z[j]=z[i]+d
                todo.append(j)
            else:
                require(z[j]==z[i]+d, "inconsistent cycle")
    require(all(v is not None for v in z),"each disconnected component needs its own reference")
    offset=(F(total)-sum(z))/size
    return [v+offset for v in z]

def check_local_regions():
    """Exhaust all subsets on one bead and verify the sharp test on page 6."""
    left=[F(1) for i in range(12)]
    right=[x+v for x,v in zip(left,mode)]
    assert observe(left)==observe(right)
    unique=0
    for mask in product((0,1),repeat=12):
        equality=dot(mask,left)==dot(mask,right)
        assert equality==(mask[1]+mask[5]==mask[3]+mask[8])
        unique+=int(equality)
    assert unique==6*2**8
    print("Observable subsets for a noncollapsed interval:",unique,"of 4,096")


def check():
    check_local_regions()
    n=0
    for u in product(range(3),repeat=6):
        k,y=u[:3],u[3:]
        ans=profile(k,y)
        assert ans["unchanged_core_nonnegative_residual_possible"]==all(a<=b for a,b in zip(k,y))
        assert ans["total_difference"]==ans["excess"]-ans["shortfall"]
        assert ans["max_same_depth_match"]==max(sum(v) for v in product(range(3),repeat=3)
                                                if all(t<=a and t<=b for t,a,b in zip(v,k,y)))
        n+=1
    assert n==729
    print("Depth comparisons and maximal matching:",n)
    assert [j-2 for j in (1,2,3)]==[-1,0,1]
    assert profile([1,1],[3,0])["shortfall"]==1
    assert profile([1,1],[2,1])["shortfall"]==0
    assert rank(matrix)==11 and all(dot(r,mode)==0 for r in matrix)
    assert [i for i,x in enumerate(extra) if x]==[5] and rank(matrix+[extra])==12
    both=[r+[0]*12 for r in matrix]+[[0]*12+r for r in matrix]
    assert rank(both)==22 and rank(both+[extra+[0]*12,[0]*12+extra])==24
    assert [sum(mode[i] for i in p) for p in ports.values()]==[1,-1]
    print("Internal layer rank 11/12, then 12/12. Independent pair 22/24, then 24/24.")
    # All binary inputs checked against the full nonnegative REAL interval.
    for x in product((0,1),repeat=12):
        h=observe(x)
        z=solve(h,'A',sum(x))
        lo,hi=z["s1_interval"]
        assert lo<=x[1]<=hi
        a,b=z["joint_endpoints"]
        assert x==tuple(t+(x[1]-lo)*m for t,m in zip(a,mode))
        assert b==[t+(hi-lo)*m for t,m in zip(a,mode)]
        actual=solve(dict(h,s0_r4=x[5]),'B',sum(x))
        assert actual["all_sites_recovered"] and actual["joint_endpoints"][0]==list(x)
    print("All 4,096 binary inventories recovered with one extra layer.")
    p=[F(2,7)*int(i in (1,5)) for i in range(12)]
    q=[F(2,7)*int(i in (3,8)) for i in range(12)]
    assert observe(p)==observe(q)
    for port in ports:
        assert solve(observe(p),port)["contact_sum_bounds"]==[0,F(2,7)]
    for bad in (dict(observe(p),s0_r4=1), dict(observe(p),c4=[0]*5)):
        try:
            solve(bad,'A')
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")
    beadcase(example())
    # Conditional occupancy transport. Same marginals, different weighted totals.
    table = [[F(1,4),F(3,4)],[F(3,4),F(1,4)]]
    assert list(map(sum,table))==list(map(sum,zip(*table)))==[1,1]
    assert [dot((1,2),t) for t in zip(*table)]==[F(7,4),F(5,4)]
    assert [dot((1,2),t) for t in zip(*table[::-1])]==[F(5,4),F(7,4)]
    # Test balance, pairwise cancellation and invariance to the initial level.
    arcs=[(0,1,F(1,4)),(1,2,F(1,8)),(2,0,F(1,2))]
    f=delta(3,arcs)
    assert sum(f)==0 and sum(f[:2])==F(1,2)-F(1,8)
    for init in ([1,1,1],[2,3,1]):
        fin=[v+d for v,d in zip(init,f)]
        assert [w-v for w,v in zip(fin,init)]==f
    s=[F(5,3),F(1,3),2]
    t=[v+F(3,4) for v in s]
    assert [s[j]-s[i] for i,j,w in arcs]==[t[j]-t[i] for i,j,w in arcs]
    assert [sum(s)/3+sum(si-sj for sj in s)/3 for si in s]==s
    for stock in (s,t):
        jumps=[(i,j,stock[j]-stock[i]) for i,j,w in arcs]
        assert recover_stock(3,jumps,sum(stock))==stock
        assert recover_stock(3,[(j,i,-v) for i,j,v in jumps],sum(stock))==stock
    for bad in ([(0,1,1)],[(0,1,1),(1,2,1),(2,0,1)]):
        try:
            recover_stock(3,bad,5)
        except ValueError:
            continue
        raise AssertionError("disconnected or inconsistent stock input accepted")
    print("Both contact ranges, invalid inputs, weighted exchange and balance controls passed.")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--example',action='store_true')
    group.add_argument('--case',type=Path,metavar='FILE')
    args=ap.parse_args()
    if args.example:
        print(json.dumps(example(),indent=2))
    elif args.case:
        try:
            print(json.dumps(beadcase(json.loads(args.case.read_text(encoding='utf-8'))),
                             default=str,indent=2))
        except (ValueError,KeyError,TypeError,OSError,ZeroDivisionError) as exc:
            ap.error(str(exc))
    else:
        if not __debug__:
            ap.error("run without python -O to enable all self-checks")
        check()
if __name__=='__main__':
    main()
