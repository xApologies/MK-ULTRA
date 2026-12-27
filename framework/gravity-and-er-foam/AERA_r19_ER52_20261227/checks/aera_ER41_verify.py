#!/usr/bin/env python3
"""ER41. Exact arithmetic checks with Python 3.10+ and no extra packages.

Run python aera_ER41_verify.py. No network, fitted inputs, or other files.
The small graph uses the adjacency of Fig. 6.8 (AERA-V06-0005) as recorded at
xApologies/MK-ULTRA 6acaca5811352b8b0cde277e6c9e309421794ed2,
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
The internal unit weights interpret its unit edge lengths using (N.2a).
Four external contacts are ER41 mathematical controls, not r19 evidence
that any particular locations are admitted. See the report for the proofs.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product, combinations


def check(ok, why):
    if not ok:
        raise AssertionError(why)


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


def fig_edges():
    return ([(i,(i+1)%9,1) for i in range(9)]
            +[(0,9,1),(2,10,1),(4,11,1),(9,10,1),(10,11,1),(11,9,1)])


def transpose(a):
    return [list(r) for r in zip(*a)]


def mm(a,b):
    cols=transpose(b)
    return [[dot(r,c) for c in cols] for r in a]


def scaled(a,s):
    return [scale(s,row) for row in a]


def grounded(n,edges):
    L=lap(n,edges)
    return inverse([r[:-1] for r in L[:-1]])


def resistances(n,edges,ports):
    G=grounded(n,edges)
    R={}
    for a,b in product(ports,repeat=2):
        h=diff(n,a,b)
        v=mv(G,h[:-1])+[F()]
        check(mv(lap(n,edges),v)==h,"potential does not solve the full equation")
        R[a,b]=dot(h,v)
    return R


pairs=list(combinations(range(4),2))  # 01, 02, 03, 12, 13, 23


def gram(q):
    """q contains six *quadratic costs*. Do not square again."""
    r=dict(zip(pairs,q))
    def val(i,j):
        return F(0) if i==j else F(r[min(i,j),max(i,j)])
    return [[(val(0,i)+val(0,j)-val(i,j))/2 for j in range(1,4)] for i in range(1,4)]


def contrasts(q):
    a,b,c,d,e,f=q
    return a+f-b-e, a+f-c-d


def table(R,ports):
    return tuple(R[ports[i],ports[j]] for i,j in pairs)


def plus(*rows):
    return tuple(map(sum,zip(*rows)))


def direct_gram(a,b,lengths):
    # Minimize currents on both beads independently by solving their
    # grounded voltage problems. No resistance polarization used here.
    G=grounded(12,fig_edges())
    out=[[lengths[0]+(lengths[i+1] if i==j else F()) for j in range(3)] for i in range(3)]
    for ports in (a,b):
        d=[diff(12,k,ports[0])[:-1] for k in ports[1:]]
        correction=mm(mm(d,G),transpose(d))
        out=[list(plus(x,y)) for x,y in zip(out,correction)]
    return out


def independent_wave_cell(a,b,lengths):
    # ER40 cell. Link 0 is internal, and the other three are translations.
    # Eliminate the independent potential corrector for the full 24-site
    # graph. Grounding removes a constant. The resulting phase response
    # should be exactly the inverse of the conserved-current Gram.
    cell=fig_edges()+[(i+12,j+12,w) for i,j,w in fig_edges()]
    cell += [(a[i],12+b[i],F(1)/lengths[i]) for i in range(4)]
    G=grounded(24,cell)
    d=[diff(24,12+b[i],a[i])[:-1] for i in range(1,4)]
    W=[[F(i==j)/lengths[i+1] for j in range(3)] for i in range(3)]
    wd=mm(W,d)
    correction=mm(mm(wd,G),transpose(wd))
    return [sub(x,y) for x,y in zip(W,correction)]


def full_count(R):
    # Group by exactly equal integer contrast pairs, retaining multiplicity.
    # There is no sampling. All 3024^2 ordered pairs of assignments enter.
    hist=Counter()
    for ports in permutations(range(9),4):
        x=scale(66,table(R,ports))
        check(all(y.denominator==1 for y in x),"unexpected denominator")
        hist[contrasts(tuple(map(int,x)))]+=1
    count=Counter()
    for (x,y),nx in hist.items():
        for (z,t),nz in hist.items():
            count[x+z,y+t]+=nx*nz
    check((sum(hist.values()),len(hist))==(3024,342),"single-bead census")
    check((sum(count.values()),len(count),count[0,0])==(9144576,6643,5376),"pair census")
    check(sum(n*hist[-x,-y] for (x,y),n in hist.items())==count[0,0],"direct zero-pair test")
    print("One bead: 3,024 ordered port assignments, 342 contrast pairs.")
    print("Two beads: 9,144,576 assignments, 6,643 contrast pairs.")
    print("Zero opposition contrasts:",count[0,0], "nonzero:",sum(count.values())-count[0,0])
    samples=[(0,2,4,x) for x in (1,3,5,6,7,8)]
    small=[contrasts(scale(66,table(R,h))) for h in samples]
    check(small==[(24,40),(-16,-40),(-64,-48),(-48,-16),(-32,16),(-16,48)],"anchor contrasts")
    check((0,0) not in {plus(u,v) for u,v in product(small,repeat=2)},"restricted placements")
    q1,q6=plus(small[0],small[0]),plus(small[3],small[3])
    check(tuple(q1)==(48,80) and tuple(q6)==(-96,-32) and all(x*y<0 for x,y in zip(q1,q6)), "Resolution counterexample")
    print("Anchor subset: 36 of 36 have nonzero contrasts. Single-bead contrasts scaled by 66:",small)


def operator_checks(R):
    lengths_list=[[F(1)]*4,[F(3,2),F(1,3),F(2),F(5,7)]]
    examples=[((0,2,4,1),(0,2,4,3)),((0,2,4,1),(0,2,4,1)),
              ((0,1,2,3),(5,4,6,1)),((0,0,0,0),(3,3,3,3))]
    for a,b in examples:
        r=plus(table(R,a),table(R,b))
        for lengths in lengths_list:
            ext=[lengths[i]+lengths[j] for i,j in pairs]
            q=plus(r,ext)
            Z=gram(q)
            check(contrasts(r)==contrasts(q),"external strengths did not cancel")
            check(Z==direct_gram(a,b,lengths),"two-current energy")
            check(inverse(Z)==independent_wave_cell(a,b,lengths),"phase minimization")
            # Reorder current coordinates by a non-orthogonal integer basis.
            S=[[1,2,0],[0,1,1],[0,0,1]]
            P=mm(mm(transpose(S),Z),S)
            Kp=mm(mm(inverse(S),inverse(Z)),transpose(inverse(S)))
            check(P==inverse(Kp),"change of basis")
    print("Eight 24-site checks: inverse current Gram equals the independently eliminated phase operator.")


def resolution_check():
    # Equal-length one-dimensional cells. A series subdivision preserves
    # resistance, but regarding a new site as new inertia changes the clock law.
    edge=resistances(2,[(0,1,1)],range(2))[0,1]
    split=resistances(3,[(0,1,2),(1,2,2)],range(3))[0,2]
    check(edge==split==1,"series subdivision")
    # Nonsingular discrete change of cell with index 2.
    S=[[2,1,0],[0,1,1],[0,0,1]]
    Z=gram([2,3,4,3,4,5])
    Kprime=scaled(mm(mm(inverse(S),inverse(Z)),transpose(inverse(S))),2)
    M=F(24)
    check(scaled(inverse(Kprime),2*M)==mm(mm(transpose(S),scaled(Z,M)),S),"cell measure")
    print("Series subdivision and the index-two cell normalization identity passed.")


def fixed_channel():
    check(lap(2,[(0,1,1),(1,1,3)])==lap(2,[(0,1,1)]),"self weight")
    # A rank-one affine contribution can agree at two values even though
    # no single fixed affine channel agrees up to scale at three.
    a,b,c=F(1),F(2),F(3)
    for A,B,C in permutations((a,b,c)):
        slope1=(1/B-1/A)/(B-A)
        slope2=(1/C-1/B)/(C-B)
        check(slope1==-1/(A*B) and slope2==-1/(B*C) and slope1!=slope2,"reciprocal slopes")
    print("Fixed-channel check passed for all orders of the three controls.")


if __name__=='__main__':
    R=resistances(12,fig_edges(),range(9))
    full_count(R)
    operator_checks(R)
    resolution_check()
    fixed_channel()
    print("Finite checks only. Physical geometry, carrier, actual strengths and dynamics remain independent questions.")
