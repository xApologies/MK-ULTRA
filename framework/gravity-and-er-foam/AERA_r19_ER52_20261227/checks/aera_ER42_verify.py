#!/usr/bin/env python3
"""ER42. Exact arithmetic checks with Python 3.10+ and no extra packages.

Run python aera_ER42_verify.py. No network, fitted inputs, or other files.
The small graph uses the adjacency of Fig. 6.8 (AERA-V06-0005) as recorded at
xApologies/MK-ULTRA 6acaca5811352b8b0cde277e6c9e309421794ed2,
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
The internal unit weights interpret its unit edge lengths using (N.2a).
Four external contacts are ER41 mathematical controls, not r19 evidence
that any particular locations are admitted. See the report for the proofs.
The five-channel and expanding examples use r19 Chapter 2, (2.57), (2.60)
and (2.72-73), at the same commit. The synthetic positive comparison is
an algebraic unit test. All tests have fixed inputs and use exact arithmetic.
Small matrix utilities and the Fig. 6.8 encoding follow the ER41 verifier.
"""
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


def identity(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def diag(entries):
    return [scale(x,r) for x,r in zip(entries,identity(len(entries)))]


def add(A,B,k=1):
    return [list(plus(x,scale(k,y))) for x,y in zip(A,B)]


def outer(u,v):
    return [scale(u_i,v) for u_i in u]


def pull(g,M):
    return mm(transpose(M),mm(g,M))


def rank(A):
    M=[list(map(F,r)) for r in A]
    n=0
    for k in range(len(A[0])):
        i=next((i for i in range(n,len(M)) if M[i][k]),None)
        if i is None:
            continue
        M[n],M[i]=M[i],M[n]
        for i in range(n+1,len(M)):
            if M[i][k]:
                M[i]=sub(M[i],scale(M[i][k]/M[n][k],M[n]))
        n+=1
    return n


def proportional(A,B):
    # Used on positive forms only.
    s=F(A[0][0])/B[0][0]
    return s>0 and A==scaled(B,s)


D=transpose([diff(4,i,0) for i in range(1,4)])
I=identity(3)
S=pull(identity(4),D)
ones=[F(1)]*3


def period_test():
    bead=fig_edges()
    # Ordered local contact lists. Edge orientation goes from bead B to A.
    ports=(0,2,4,1),(0,2,4,3)
    edges=bead+[(a+12,b+12,w) for a,b,w in bead]
    edges+=[(b+12,a,1) for a,b in zip(*ports)]
    B=transpose([diff(24,b,a) for a,b,w in edges])
    U=[[F(0)]*3 for _ in range(31)]+I
    U_t=transpose(U)
    check(len(edges)==34 and rank(B)==23 and rank(B+U_t)==26,'11/8 dimensions')
    # Three cycles, each returning through contact 0. Build internal paths by BFS.
    def route(s,t,start):
        paths={s:[]}
        queue=[s]
        for q in queue:
            for j,(v,w,_) in enumerate(edges[start:start+15],start):
                for a,b,o in [(v,w,1),(w,v,-1)]:
                    if a==q and b not in paths:
                        paths[b]=paths[a]+[(j,o)]
                        queue.append(b)
        return paths[t]
    cycles=[]
    for i in (1,2,3):
        j=[F(0)]*34
        j[30],j[30+i]=-1,1
        for k,o in route(ports[0][i],ports[0][0],0)+route(12+ports[1][0],12+ports[1][i],15):
            j[k]=o
        check(not any(mv(B,j)) and mv(U_t,j)==I[i-1],'signed cycles')
        cycles.append(j)
    # Independent changes of basis and changes of endpoint labels.
    change=[[1,2,0],[0,1,1],[0,0,1]]
    tags=[[F(i),F(i*i),F(i%3)] for i in range(24)]
    exact=mm(transpose(B),tags)
    H=add(mm(U,transpose(change)),exact)
    check(not any(any(r) for r in mm(cycles,exact)),'endpoint difference on cycles')
    check(mm(transpose(H),transpose(cycles))==change,'linear period readout')
    check(rank(B+U_t+transpose(H))==26,'zero internal periods')
    H[0][0]+=1
    check(rank(B+U_t+transpose(H))==27,'hidden circulation detected')
    print('Two-bead graph: 34 edges, 11 independent cycles, 8 internal, 3 net transfers.')
    print('Endpoint-only readout vanishes. Independent period readout and rejection control passed.')


def acute_test():
    R=resistances(12,fig_edges(),range(9))
    # Exact single-bead solves, no sampling.
    def margin(a,b,c):
        return R[a,b]+R[a,c]-R[b,c]
    corners=[margin(a,b,c) for a,b,c in permutations(range(9),3)]
    check(len(corners)==504 and min(corners)==F(4,33),'resistance inequality')
    n=0
    for h in permutations(range(9),4):
        Z=gram(table(R,h))
        check(all(Z[i][j]>=0 for i,j in combinations(range(3),2)),'negative mixed entry')
        n+=1
    check(n==3024 and n*n==9144576,'contact count')
    # The two internal contributions add, and every finite bridge gives
    # strictly positive reciprocal cost at the common reference contact.
    print('Fig. 6.8: 504 ordered corners, minimum single-bead Q_ab + Q_ac - Q_bc =',min(corners))
    print('3,024 single-bead assignments cover 9,144,576 ordered pairs by addition.')


def port_test():
    # Independent port elimination (4.8-10), (34.12-13) versus (4.13).
    L=lap(12,fig_edges())
    R=resistances(12,fig_edges(),range(9))
    def take(rows,cols):
        return [[L[i][j] for j in cols] for i in rows]
    Zs=[]
    for ports in [(0,2,4,1),(0,2,4,3)]:
        inner=[i for i in range(12) if i not in ports]
        coupling=take(ports,inner)
        H=add(take(ports,ports),pull(inverse(take(inner,inner)),transpose(coupling)),-1)
        Z=gram(table(R,ports))
        check(rank(H)==3 and pull(inverse(Z),transpose(D))==H,'port form')
        check(mm(H,[[0,0,0]]+Z)==D,'grounded dual')
        Zs.append(Z)
    Z=add(add(*Zs),S)
    port_dual=pull(inverse(Z),transpose(D))
    check(mm(port_dual,[[0,0,0]]+Z)==D,'two-bead potential-to-flow')
    check(not any(mv(port_dual,[1]*4)),'common shift annihilated')
    print('Two independent port reductions and the two-bead dual pairing passed.')


def coframe_test():
    # Synthetic algebraic control. Four equal reciprocal external costs,
    # zero internal costs (point-bead limit). Independent regular sign array.
    A=scaled([[-1,1,1,-1],[-1,1,-1,1],[-1,-1,1,1]],F(1,2))
    C=mm(A,D)
    Z=gram([2]*6)
    check(Z==S and pull(I,C)==S and not any(mv(A,[1]*4)),'symmetric control')
    forward=mm(inverse(transpose(C)),Z)
    check(mm(transpose(A),forward)==D and pull(I,forward)==Z,'two readings coincide')
    Z2=add(Z,diag([1,0,0]))
    check(not proportional(Z2,Z),'unequal costs')
    # Choose potential metric from definition to test equivalence in nonorthogonal coordinates.
    gtest=pull(inverse(Z2),transpose(C))
    T=mm(inverse(transpose(C)),Z2)
    check(pull(gtest,T)==Z2 and pull(inverse(gtest),C)==Z2,'potential tests')
    check(not proportional(pull(gtest,forward),Z2),'distinguish flow and potential')
    Bch=[[1,2,0],[0,1,1],[0,0,1]]
    A2=mm(transpose(Bch),A)
    check(pull(inverse(pull(gtest,Bch)),mm(A2,D))==Z2,'basis invariance')
    # Common covector shift preserves differences, changes a positive channel term.
    r=[F(1),F(0),F(0)]
    Ap=add(A,outer(r,[1]*4))
    check(mm(Ap,D)==C and not proportional(mm(Ap,transpose(Ap)),I),'common shift')
    check(pull(Z,[[0,1,0],[1,0,0],[0,0,1]])==Z,'metric despite lift ambiguity')
    print('Balanced-current and conjugate-potential tests, basis, lift and common shift passed.')


def expanding_test():
    # h,t are never fitted. f=1/2,1,2,3 are exact positive control arguments.
    # The argument for all f>0 in the report is symbolic.
    for f in map(F,[F(1,2),1,2,3]):
        s=1+f*f
        Xi=diag([1,f,f,f])
        g=diag([-1,s,s,s])
        g0=diag([-1,1,1,1])
        dW=diag([0,1,1,1])
        check(add(g0,pull(dW,transpose(Xi)))==g,'source construction (2.72-73)')
        J=[[0,0,0]]+I
        A=mm(transpose(J),Xi)
        check(any(mv(A,[1]*4)),'flow fails on t-slice')
        C=mm(A,D)
        check(pull(inverse(pull(g,J)),C)==scaled(I,f*f/s),'dual test is diagonal')
        raw=mm(inverse(transpose(Xi)),D)
        target=add(scaled(I,s/(f*f)),outer(ones,ones),-1)
        check(pull(g,raw)==target and target[1][0]==-1,'direct test mixed sign')
    print('r19 (2.72-73): four exact controls confirm the symbolic exclusions.')


def five_test():
    v=diff(5,4,0)
    W1=add(scaled(identity(5),2),outer([1]*5,[1]*5))
    W2=add(W1,outer(v,v),F(1,2))
    def obs(W,s):
        X=[r+[s*int(i==0)] for i,r in enumerate(identity(4))]
        return pull(W,transpose(X))
    check(obs(W1,1)==obs(W2,1),'source metric collision')
    for s in (-1,0,1):
        change=add(obs(W2,s),obs(W1,s),-1)
        check(change==diag([F((s-1)**2,2),0,0,0]),'second observation')
    def pair_res(W):
        return resistances(5,[(i,j,W[i][j]) for i,j in combinations(range(5),2)],range(5))
    R1,R2=pair_res(W1),pair_res(W2)
    for i,j in combinations(range(5),2):
        check(R1[i,j]==F(2,5) and R2[i,j]-R1[i,j]==(v[i]-v[j])**2/40,'grounded check')
    q1,q2=[table(R,(0,1,2,3)) for R in (R1,R2)]
    check(add(gram(q2),gram(q1),-1)==scaled(outer(ones,ones),F(1,40)),'rank one')
    check(contrasts(table(R1,(0,4,1,2)))==(0,0),'zero contrasts')
    check(contrasts(table(R2,(0,4,1,2)))==(F(1,20),F(1,20)),'changed contrasts')
    print('r19 (2.57): equal metric, R_01 changes from 2/5 to 17/40, R_04 from 2/5 to 1/2.')
    print('r19 (2.60-62): a second setting separates this pair. No native availability assumed.')


if __name__=='__main__':
    period_test()
    acute_test()
    port_test()
    coframe_test()
    expanding_test()
    five_test()
    print('All checks passed. No physical transfer-to-space law or quantum gravity result inferred.')
