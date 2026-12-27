#!/usr/bin/env python3
"""ER43. Run with Python 3.10+ using python aera_ER43_verify.py.
Standalone, deterministic, standard library. All pass/fail checks use exact rationals.
Use --edges to print the 34 edge steps for the declared topology, in edge order.

Provenance: xApologies/MK-ULTRA 6acaca5811352b8b0cde277e6c9e309421794ed2
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json
and framework/aera/r19/edition/chapters (sources listed in the ER43 report).
Small arithmetic helpers and topology follow the ER41 and ER42 verifiers.
Each bead has the unit edges of Fig. 6.8. Four extra unit contacts and their
placements reproduce the ER42 control. No coordinates, fitted strengths,
atomic profiles or propagation speed. The tests are mathematical controls.
They are not native observations or a verification of an empirical theory.
"""
import sys
from fractions import Fraction as F
from itertools import product, combinations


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


D=transpose([diff(4,i,0) for i in range(1,4)])
I=identity(3)
zero=[F(0)]*3
ports=(0,2,4,1),(0,2,4,3)
edges=fig_edges()+[(i+12,j+12,w) for i,j,w in fig_edges()]
edges += [(j+12,i,1) for i,j in zip(*ports)]
B=transpose([diff(24,b,a) for a,b,w in edges])
U=[zero[:] for _ in range(31)]+identity(3)


def linear_dimension(entries):
    """One fixed History type. Equal labels identify the specified totals."""
    spans=[]
    loss=[]
    first={}
    for label,x in entries:
        spans.append(x)
        if label in first:
            loss.append(sub(x,first[label]))
        else:
            first[label]=x
    return rank(spans)-(rank(loss) if loss else 0)


def history_checks():
    # Independent signed totals versus different hypothetical readouts.
    words=[(),(0,),(1,),(2,),(0,0),(1,1),(2,2),(0,1),(1,0)]
    unit=lambda w:[F(w.count(i)) for i in range(3)]
    checks=[(lambda w:w,3),(lambda w:tuple(unit(w)),3),
            (lambda w:(unit(w)[0]+unit(w)[1],unit(w)[2]),2),
            (lambda w:len(w),1),(lambda w:len(w)%2,0),(lambda w:0,0)]
    for obs,want in checks:
        check(linear_dimension([(obs(w),unit(w)) for w in words])==want,'record rank')
    # Equal tokens without amplitudes can identify distinct transfer vectors.
    check(linear_dimension([(i,scale(a,I[i])) for i in range(3) for a in (1,2)])==0,
          'unspecified transfer amounts')
    print('Rank controls: full totals 3, two contacts merged 2, aggregate 1, parity 0.')


def fundamental_cycles():
    # Pick two spanning trees and contact zero; solve the 11 fundamental cycles.
    chosen=[]
    for k in range(31):
        cols=[r[k] for r in B]
        if rank([Bcol for i,Bcol in enumerate(transpose(B)) if i in chosen]+[cols])>len(chosen):
            chosen.append(k)
    chord=[i for i in range(34) if i not in chosen]
    check(len(chosen)==23 and chord[-3:]==[31,32,33],'spanning tree')
    Tinv=inverse([[row[k] for k in chosen] for row in B[:-1]])
    loops=[]
    for k in chord:
        j=[F(0)]*34
        j[k]=1
        for i,a in zip(chosen,mv(Tinv,[-row[k] for row in B[:-1]])):
            j[i]=a
        check(not any(mv(B,j)),'B cycle')
        loops.append(j)
    check(rank(loops)==11 and mm(loops,U)==[zero]*8+I,'independent periods')
    return loops


def harmonic(weights,select=U):
    # Solve the Poisson equation in the grounded chart. The edge solution
    # is independent of the potential constant.
    cut=B[:-1]
    BW=mm(cut,diag(weights))
    L=mm(BW,transpose(cut))
    psi=mm(inverse(L),mm(BW,select))
    return add(select,mm(transpose(cut),psi),-1)


def transfer_checks(weights,loops):
    W=diag(weights)
    H=harmonic(weights)
    check(mm(mm(B,W),H)==[zero]*24,'local balance')
    check(mm(loops,H)==[zero]*8+I,'all periods')
    # Verify unique choice under endpoint changes, re-labelling, and rescaling.
    tags=[[F(i),F(i%3),F(i*i)] for i in range(24)]
    G=add(U,mm(transpose(B),tags))
    check(harmonic(weights,G)==H,'gauge independence')
    change=[[1,2,0],[0,1,1],[0,0,1]]
    check(harmonic(weights,mm(U,change))==mm(H,change),'coordinate covariance')
    check(harmonic(scale(7,weights))==H,'common conductance scale')
    K=pull(W,H)
    Z=inverse(K)
    # Independent direct resistance computation (ER41), including external links.
    R=resistances(12,fig_edges(),range(9))
    lengths=[F(1)/w for w in weights[-4:]]
    q=plus(table(R,ports[0]),table(R,ports[1]),[lengths[i]+lengths[j] for i,j in pairs])
    check(gram(q)==Z,'independent six-cost reconstruction')
    flows=mm(mm(W,H),Z)
    check(flows[-4:]==D and mm(B,flows)==[zero]*24,'minimizer')
    contact=H[-4:]
    check(contact==mm(diag(lengths),mm(D,K)),'closed contact formula')
    check(all(rank(list(rows))==3 for rows in combinations(contact,3)),'any three contacts')
    M=pull(K,transpose(D))
    check(mv(M,[1]*4)==[0]*4 and rank(M)==3,'dual matrix')
    check(pull(Z,transpose(contact))==pull(M,diag(lengths)),'direction Gram')
    # Scale-free inverse with symbolic sqrt factors removed: the unique
    # positive null vector of normalized M is proportional to sqrt(diag M).
    # A different positive rescaling of the same four rays must undo itself.
    mult=diag([2,5,3,7])
    changed=pull(M,mult)
    null=mv(inverse(mult),[F(1)]*4)
    check(mv(changed,null)==[F(0)]*4,'null weights')
    recovered=pull(changed,diag(null))
    check(inverse([r[1:] for r in recovered[1:]])==Z,'direction inverse')
    # Direct two-step moment calculation for the stationary walk.
    incident=[[] for _ in range(24)]
    for k,(i,j,_) in enumerate(edges):
        incident[i].append((j,weights[k],H[k]))
        incident[j].append((i,weights[k],scale(-1,H[k])))
    d=[sum(w for v,w,h in row) for row in incident]
    raw=[[F()]*3 for _ in range(3)]
    for i,row in enumerate(incident):
        for j,w,h in row:
            for k,z,v in incident[j]:
                step=plus(h,v)
                raw=add(raw,outer(step,step),w*z/(sum(d)*d[j]))
    check(raw==scaled(K,F(2)/sum(weights)),'stationary two-step covariance')
    return H,Z,M


def word_costs(Z):
    # Three net returns labelled 0..2 here, then eight internal generators.
    b=I+[zero]*8
    indices=range(3)
    control=([(i,) for i in indices]+[(i,i) for i in indices]+list(combinations(indices,2))
             +[(i,j,i) for i in indices for j in indices if i!=j]
             +[(j,) for j in range(3,11)]+[(i,j,i) for i in indices for j in range(3,11)])
    check(len(set(control))==len(control)==47,'word count')
    norm=lambda v:dot(v,mv(Z,v))
    def defects(actions):
        failures={}
        for word in control:
            v=zero
            net=zero
            for i in reversed(word):
                v=plus(b[i],mv(actions[i],v))
                net=plus(net,b[i])
            gap=norm(net)-norm(v)
            if gap:
                failures[word]=gap
        return failures
    check(not defects([I]*11),'positive word control')
    # Orientation-preserving half-turn around b[0] in the Z metric.
    u=b[0]
    rotation=add(scaled(outer(u,mv(Z,u)),F(2)/norm(u)),I,-1)
    check(pull(Z,rotation)==Z and mv(rotation,u)==u,'isometry')
    for j in (0,3):
        actions=[I]*11
        actions[j]=rotation
        bad=defects(actions)
        want={(i,j,i) for i in (1,2)}
        check(set(bad)==want,'holonomy hidden in singles and pairs')
        check(bad[1,j,1]==F(2482,195) and bad[2,j,2]==F(1590,143),'half-turn gaps')
        for (i,k,l),gap in bad.items():
            check(gap==norm(sub(mv(rotation,b[i]),b[i])),'sandwich identity')
    print('47-word test: matched all positive controls. Two hidden turns detected as predicted.')


if __name__=='__main__':
    history_checks()
    loops=fundamental_cycles()
    H,Z,M=transfer_checks([F(1)]*34,loops)
    check(scaled(Z,33)==[[130,73,75],[73,146,73],[75,73,135]],'worked Z')
    check(scaled(H[-4:],102565)==[[-13140,-10590,-12045],[43143,-13140,-16863],
          [-13140,35775,-12045],[-16863,-12045,40953]],'worked contacts')
    part=[sub(H[31],H[30]),sub(plus(H[15],H[16]),plus(H[0],H[1]))]
    check(scaled(part,102565)==[[56283,-2550,-4818],[46282,2550,4818]],'route table')
    check(plus(*part)==tuple(I[0]),'route sum')
    print('24 sites, 34 edges, 11 cycles, 8 internal, 3 independent net returns.')
    print('Contact steps times 102565:',[[int(x*102565) for x in row] for row in H[-4:]])
    print('PortDual times 102565:',[[int(x*102565) for x in row] for row in M])
    transfer_checks([F(1)]*30+[F(3,2),F(2,3),F(4,5),F(7,3)],loops)
    print('Two controls passed harmonic, response, dual, gauge and stationary covariance checks.')
    word_costs(Z)
    if '--edges' in sys.argv:
        print('edge,tail,head,step_1,step_2,step_3')
        for k,((a,b,_),row) in enumerate(zip(edges,H)):
            print(k,a,b,*row,sep=',')
    print('Exact algebra checks only. No independent physical shell output is assumed.')
