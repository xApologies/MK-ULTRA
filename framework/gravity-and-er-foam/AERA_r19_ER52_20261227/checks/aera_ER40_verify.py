#!/usr/bin/env python3
"""ER40 finite checks for aera. Run with Python 3.10+ and no extra packages.

Reference commit 6acaca5811352b8b0cde277e6c9e309421794ed2.
The figure edges below reproduce the combinatorics of
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
Internal unit conductances use N.2a with the figure's unit lengths as
a declared control. External edges and periodic extensions are mathematical
tests, not recorded formation events. No parameters are estimated.
For the analytical statements and scope see the ER40 research note.
"""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter


def check(ok, why):
    if not ok:
        raise AssertionError(why)


def frame_test():
    # A noncommutative finite group. Multiplication applies the right map first.
    def mul(p, q):
        return tuple(p[i] for i in q)
    def inv(p):
        return tuple(p.index(i) for i in range(len(p)))
    group = list(permutations(range(3)))
    count = 0
    for rho, g, hu, hv in product(group, repeat=4):
        target = mul(g, rho)
        p = mul(hu, rho)
        q = mul(hv, target)
        gp = mul(hv, mul(g, inv(hu)))
        check(mul(gp, p) == q, "forward transport")
        check(mul(inv(hu), p) == rho and mul(inv(hv), q) == target, "frames")
        check(mul(inv(hv), mul(gp, hu)) == g, "edge inverse")
        count += 1
    print("Frame identities passed for", count, "group tuples.")


def parent_test():
    # A contributor edge names its endpoints. Per-event records kept separate.
    def closure(dst, parents):
        seen = {dst}
        while True:
            more = {p for z in seen for p in parents[z]} - seen
            if not more:
                return seen
            seen.update(more)
    choices = []
    for a, b in permutations(("x@a","x@b")):
        parents = {a:(), b:(), "u":(a,), "v":(b,),
                   "s":("u",), "t":("v",), "both":("s","t")}
        ancestors = closure("s", parents)
        check("u" in ancestors and a in ancestors and b not in ancestors, "lineage")
        check({a,b} <= closure("both", parents), "merge")
        choices.append(((a,b), (a[0],b[0])))
    check(choices[0][0]!=choices[1][0] and choices[0][1]==choices[1][1], "projection")
    print("Witnessed paths distinguish two assignments with the same parent-object labels.")


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), F())


def sub(a,b):
    return [x-y for x,y in zip(a,b)]


def scale(k,a):
    return [k*x for x in a]


def mv(A,x):
    return [dot(row,x) for row in A]


def inverse(A):
    n=len(A)
    aug=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        j=next(i for i in range(k,n) if aug[i][k])
        aug[k],aug[j]=aug[j],aug[k]
        aug[k]=scale(1/aug[k][k],aug[k])
        for i in range(n):
            if i!=k and aug[i][k]:
                aug[i]=sub(aug[i], scale(aug[i][k],aug[k]))
    return [r[n:] for r in aug]


def lap(n,edges):
    L=[[F() for _ in range(n)] for _ in range(n)]
    for a,b,w in edges:
        L[a][a]+=w
        L[b][b]+=w
        L[a][b]-=w
        L[b][a]-=w
    return L


def diff(n,a,b):
    return [F(int(i==a)-int(i==b)) for i in range(n)]


def two_step():
    # Exhaust the unweighted cross-links of a 2-by-3 cut. The changing
    # nonzero test weights on the two internal paths are exact stress tests.
    p,q=2,3
    beta=F(1,p)+F(1,q)
    v=[F(1,p)]*p+[-F(1,q)]*q
    ex=0
    for mask in product((0,1),repeat=p*q):
        links=[(i,p+j,mask[q*i+j]) for i in range(p) for j in range(q)]
        L=lap(p+q,links+[(0,1,2),(2,3,1),(3,4,3)])
        f1=sub(v,mv(L,v))
        f2=sub(sub(scale(2,f1),v),mv(L,f1))
        total=sum(mask)
        k=beta*total
        d=[sum(w for a,b,w in links if a==i or b==i) for i in range(p+q)]
        spread=sum((x-F(total,p))**2 for x in d[:p])+sum((x-F(total,q))**2 for x in d[p:])
        check(dot(v,f1)/beta==1-k, "step 1")
        check(dot(v,f2)/beta==1-3*k+k*k+beta*spread,"step 2")
        if total:
            m=sum(x>0 for x in d[:p])
            n=sum(x>0 for x in d[p:])
            check(beta*spread>=beta*total**2*(F(1,m)+F(1,n)-beta),"support bound")
        ex+=int(spread==0)
    print("All 64 binary 2-by-3 contact arrays passed. Uniform on both sides:",ex)


def fig_edges():
    return ([(i,(i+1)%9,1) for i in range(9)]
            +[(0,9,1),(2,10,1),(4,11,1),(9,10,1),(10,11,1),(11,9,1)])


def figure_test():
    # Ground site 11, solve and check the full Laplace equation.
    L=lap(12,fig_edges())
    G=inverse([r[:-1] for r in L[:-1]])
    out={}
    for a,b in product(range(9),repeat=2):
        h=diff(12,a,b)
        v=mv(G,h[:-1])+[F()]
        check(mv(L,v)==h,"unit current equation")
        out[a,b]=dot(h,v)
    check(len(set(out.values()))==15,"resistance classes")
    check(out[0,2]==F(32,33) and out[0,4]==F(40,33),"anchor examples")
    check(min(x for x in out.values() if x)==F(49,66) and max(out.values())==F(133,66),"range")
    vals=Counter(x+y for x,y in product(out.values(),repeat=2))
    print("Figure 6.8 one bead:",len(out),"ordered pairs,",len(set(out.values())),"values, including zero.")
    print("Two beads:",sum(vals.values()),"paired choices,",len(vals),"distinct sums.")
    print("Distinct ports only:",len([x for x in out.values() if x])**2,
          "paired choices,",len({x+y for x,y in product(out.values(),repeat=2) if x and y}),"sums.")
    # For a two-bead motif with one internal bridge, solve all 81 B→A
    # currents. The bridge endpoints are chosen for a check, not a fit.
    edges=fig_edges()+[(a+12,b+12,w) for a,b,w in fig_edges()]+[(0,12,1)]
    L=lap(24,edges)
    G=inverse([row[:-1] for row in L[:-1]])
    ports=list(product(range(9),repeat=2))
    col=[]
    for a,b in ports:
        h=diff(24,b+12,a)
        v=mv(G,h[:-1])+[F()]
        check(mv(L,v)==h,"two-bead voltage")
        check(dot(h,v)==1+out[0,a]+out[0,b],"series sum")
        col.append(v)
    for a,b in ports:
        for v in col:
            check(v[12+b]-v[a]>=1,"shared bridge contribution")
    print("All 6,561 paired transfer checks passed for the fixed unit bridge control.")


def isotropy_test():
    # Exact Schur complement vs the inverse response formula at quadratic order.
    edges=fig_edges()+[(a+12,b+12,w) for a,b,w in fig_edges()]+[(2,16,F(3,2))]
    L=lap(24,edges)
    G=inverse([r[:-1] for r in L[:-1]])
    ports=[(12,3),(13,4),(17,1)]
    weights=[F(2),F(3,2),F(5,4)]
    B=[diff(24,a,b)[:-1] for a,b in ports]
    D=[[F(i==j)/weights[i]+dot(b,mv(G,c)) for j,c in enumerate(B)] for i,b in enumerate(B)]
    for i,j in product(range(3),repeat=2):
        if i!=j:
            check(D[i][j]>=F(2,3),"off-diagonal transfer")
    P=inverse(D)
    full=lap(24,edges+[(a,b,w) for (a,b),w in zip(ports,weights)])
    Z=inverse([r[:-1] for r in full[:-1]])
    for i,j in product(range(3),repeat=2):
        direct=F(i==j)*weights[i]-weights[i]*weights[j]*dot(B[i],mv(Z,B[j]))
        check(direct==P[i][j],"quadratic minimization")
    M=inverse([[F(1+int(i==j)) for j in range(3)] for i in range(3)])
    check(mv(M,[1,1,1])==[F(1,4)]*3,"diagonal direction")
    check(mv(M,[1,-1,0])==[1,-1,0],"transverse direction")
    print("Independent quadratic elimination agrees. Equal-weight point control squared-speed ratio is 1/4.")


def metric_check():
    # Offsets for a hub and the four A sites adjacent to it.
    from heapq import heappop, heappush
    e = [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
    # Exact comparison of local Gram and wave matrices, including
    # unequal positive cases. The algebraic proof covers all positive weights.
    for lengths in product((F(1,2),F(1),F(3)), repeat=4):
        z = lengths[0]
        G = [[((z+a)**2 if i==j else z*z+z*(a+b)-a*b)
              for j,b in enumerate(lengths[1:])] for i,a in enumerate(lengths[1:])]
        Z = [[z+a*int(i==j) for j in range(3)] for i,a in enumerate(lengths[1:])]
        c=G[0][0]/Z[0][0]
        match=all(G[i][j]==c*Z[i][j] for i,j in product(range(3),repeat=2))
        check(match==(len(set(lengths))==1),"local metric and wave comparison")
    # Independent shortest paths on the infinite graph, stopping only
    # once every A-site in the finite query set has been settled.
    def solve(lengths):
        jobs=set(product(range(-2,3),repeat=3))
        todo=[(F(),0,e[0])]
        seen=set()
        while jobs:
            cost,kind,x=heappop(todo)
            if (kind,x) in seen:
                continue
            seen.add((kind,x))
            if kind==0 and x in jobs:
                formula=abs(sum(x))*lengths[0]+sum(abs(x[i])*lengths[1+i] for i in range(3))
                check(formula==cost,"exact graph metric")
                if len(set(lengths))==1:
                    P=sum(max(t,0) for t in x)
                    Q=sum(max(-t,0) for t in x)
                    check(cost==2*lengths[0]*max(P,Q),"equal-length metric")
                jobs.remove(x)
            for direction,w in zip(e,lengths):
                y=tuple(x[i]+(1 if kind else -1)*direction[i] for i in range(3))
                if (1-kind,y) not in seen:
                    heappush(todo,(cost+w,1-kind,y))
    solve([F(1)]*4)
    solve([F(1,2),F(2,3),F(3,2),F(1)])
    check(2**2+1**2!=2*(1**2+1**2),"parallelogram test")
    print("81 local matrix comparisons and 250 shortest paths passed. The graph norm is not Euclidean.")


if __name__=="__main__":
    parent_test()
    frame_test()
    two_step()
    figure_test()
    isotropy_test()
    metric_check()
    print("Exact controls passed. No source-to-site, continuum geometry or quantum sector is inferred.")
