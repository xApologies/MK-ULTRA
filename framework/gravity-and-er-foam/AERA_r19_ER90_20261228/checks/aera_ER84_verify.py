#!/usr/bin/env python3
"""ER84. Exact checks for the periodic four-contact scalar comparison.
Python >=3.10, standard library. With no arguments run all controls.
--numeric runs a separate optional independent floating-point replay using NumPy.
--basis FILE checks edge order against the JSON output of ER45 --basis.
--example NAME emits a pair, --case FILE compares two supplied cells.
Use integers or quoted rational strings. Each configuration has four
distinct shell sites on each bead in order 0,1,2,3 and one or four rows
of four positive crossing strengths. Internal edges have unit weight.
All comparisons fix period labels relative to contact 0. Each update
uses the same s squared and clock. This tests algebra on supplied graphs.
No fitted coefficients, inferred native admission or physical calibration.
"""
from fractions import Fraction as F
from itertools import product,permutations
from math import gcd,lcm
from pathlib import Path
import json,argparse
def check(c,m):
    if not c: raise ValueError(m)
def rat(v):
    check(type(v) in (int,str,F),'expected integer or rational string')
    return F(v)
def zeros(n,m):return [[F(0) for _ in range(m)] for _ in range(n)]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def scale(q,A):return [[q*x for x in row] for row in A]
def sub(A,B):return [[a-b for a,b in zip(x,y,strict=True)] for x,y in zip(A,B,strict=True)]
def solve(A,Y):
    n=len(A)
    M=[list(map(F,a+y)) for a,y in zip(A,Y,strict=True)]
    for i in range(n):
        j=next((j for j in range(i,n) if M[j][i]),None)
        check(j is not None,'singular')
        M[j],M[i]=M[i],M[j]
        pivot=M[i][i];M[i]=[x/pivot for x in M[i]]
        for j in range(n):
            if j!=i and M[j][i]:
                b=M[j][i];M[j]=[x-b*y for x,y in zip(M[j],M[i])]
    return [r[n:] for r in M]
def inverse(A):return solve(A,eye(len(A)))
def schur(A,n):
    # Fraction-free elimination of the first n unknowns. Last three
    # rows/columns describe phase increments. Divide out the final pivot.
    unit=lcm(*(x.denominator for row in A for x in row))
    M=[[int(x*unit) for x in r] for r in A];m=len(M);last=1
    for k in range(n):
        j=next((j for j in range(k,n) if M[j][k]),None)
        check(j is not None,'singular space-time complement')
        M[k],M[j]=M[j],M[k];r=M[k];pivot=r[k]
        for i in range(k+1,m):
            a=M[i];f=a[k]
            for t in range(k+1,m):
                a[t],rem=divmod(pivot*a[t]-f*r[t],last)
                check(rem==0,'Bareiss division')
        last=pivot
    return [[F(x,unit*last) for x in r[n:]] for r in M[n:]]
def det3(A):
    return sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]-A[1][(i+2)%3]*A[2][(i+1)%3]) for i in range(3))
def rank3(M):
    if det3(M):return 3
    if any(M[a][c]*M[b][d]!=M[b][c]*M[a][d] for a,b in permutations(range(3),2) for c,d in permutations(range(3),2)):return 2
    return int(any(any(row) for row in M))
def add_square(A,terms,w):
    for i,x in terms:
        for j,y in terms:A[i][j]+=w*x*y
base=[(i,(i+1)%9)for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
internal=base+[(a+12,b+12) for a,b in base]
PA=[0,2,4,1];PB=[0,2,4,3]
def graph(A,B):return internal+[(12+b,a)for a,b in zip(A,B)]
def lap(m,edges,w):
    L=zeros(m,m)
    for (i,j),x in zip(edges,w,strict=True):add_square(L,[(i,1),(j,-1)],x)
    return L
L=lap(12,base,[1]*len(base))
ground=inverse([r[:11] for r in L[:11]])
def cost(A,B,w):
    # Unit currents at i and negative at reference 0, both beads.
    Z=zeros(3,3)
    for i,j in product(range(3),repeat=2):
        Z[i][j]=F(1,w[0])+(F(1,w[i+1]) if i==j else 0)
        for p in (A,B):
            u,v,r=p[i+1],p[j+1],p[0]
            Z[i][j]+=ground[u][v]-ground[u][r]-ground[r][v]+ground[r][r]
    return Z
def spacetime(A,B,rows,s2):
    # Direct constrained stationary form. Ground vertex 0 at t=0 only.
    q=len(rows);n=24*q-1;D=zeros(n+3,n+3)
    for t,w in enumerate(rows):
        for k,(i,j) in enumerate(graph(A,B)):
            v=[(24*t+i-1,-1),(24*t+j-1,1)]
            if k>30:v.append((n+k-31,1))
            add_square(D,[(a,b) for a,b in v if a>=0],1 if k<30 else w[k-30])
        if q>1:
            for i in range(24):
                v=[(24*t+i-1,-1),(24*((t+1)%q)+i-1,1)]
                add_square(D,[(a,b) for a,b in v if a>=0],-F(1)/s2)
    return scale(F(1,q),schur(D,n))
def shifted(A,B,w,link,delta,s2,mu):
    E=graph(A,B);i,j=E[30+link]
    L0=lap(24,E,[1]*30+w)
    H=sub(scale(F(mu)/s2,eye(24)),L0)
    y=solve(H,[[int(a==j)-int(a==i)] for a in range(24)])
    gain=delta**2*(y[j][0]-y[i][0]);new=w[:];new[link]+=gain
    return gain,inverse(cost(A,B,new))
def bound(A,B,rows,s2):
    ds=[]
    for row in rows:
        deg=[F(0)]*24
        for (i,j),w in zip(graph(A,B),[1]*30+row):
            deg[i]+=w;deg[j]+=w
        ds.extend(deg)
    gap=2-2*s2*max(ds)
    check(gap>0 and gap**2>2,'outside the sufficient four-step stability bound. No instability inferred.')
def pair(o):
    s2=rat(o['s_squared']);check(s2>0,'s_squared must be positive')
    out={};M=[]
    for which in ('first','second'):
        d=o[which];A,B,rs=d['A'],d['B'],d['weights']
        for p in (A,B):
            check(type(p)==list and len(p)==4 and all(type(z)==int and 0<=z<9 for z in p) and len(set(p))==4,'four distinct shell ports per bead')
        check(type(rs)==list and len(rs) in (1,4) and all(type(r)==list and len(r)==4 for r in rs),'one or four rows of four weights')
        rows=[list(map(rat,r))for r in rs];check(min(map(min,rows))>0,'positive weights')
        bound(A,B,rows,s2)
        K=spacetime(A,B,rows,s2);M.append(K)
        check(K[0][0]>0 and K[0][0]*K[1][1]>K[0][1]**2 and det3(K)>0,'positive stiffness')
        out[which]=dict(K=K,phase_squared_form=scale(s2/24,K),determinant=det3(K))
    ratio=M[1][0][0]/M[0][0][0]
    out.update(common_labelled_shape=M[1]==scale(ratio,M[0]),same_leading_form=M[0]==M[1],
               rank_of_difference=rank3(sub(M[1],M[0])),
               scope='Matched transfer labels and clock, unit internal graph, prepared scalar low band. No native admission or physical tensor certification.')
    return out
def fixture(name):
    def rec(B,rs):return dict(A=PA,B=B,weights=rs)
    a=rec(PB,[[1]*4]);b=rec(PB,[[1,'1/2',1,1]])
    if name=='reconnect':b=rec(PA,[[1]*4])
    if name=='order':
        hi=[1]*4;lo=[1,'1/2',1,1]
        a=rec(PB,[hi,lo,hi,lo]);b=rec(PB,[hi,hi,lo,lo])
    if name=='repeat':b=rec(PB,[[1]*4]*4)
    return dict(s_squared='1/16',first=a,second=b)
def contrast(Z):
    a,b=Z[0][2]-Z[0][1],Z[1][2]-Z[0][1]
    t=lcm(a.denominator,b.denominator);u,v=int(t*a),int(t*b)
    return (u,v) if u==v==0 else (u//gcd(u,v),v//gcd(u,v))
def sign_test():
    # Conditional sign-twisted scalar model, not the unsigned recurrence.
    # Gauge-fix a spanning tree with all internal tree edges and crossing 0.
    edges=graph(PA,PB);tree=[];chords=[];labels=list(range(24))
    for k,(i,j) in enumerate(edges):
        a,b=labels[i],labels[j]
        if a==b:chords.append(k);continue
        tree.append(k);labels=[a if x==b else x for x in labels]
    check(len(tree)==23 and len(chords)==11 and chords[-3:]==[31,32,33],'tree')
    anyphase=origin=0
    for word in product((-1,1),repeat=11):
        # A spanning-tree-constant mode must satisfy each residual edge.
        signs=[1]*34
        for k,s in zip(chords,word):signs[k]=s
        zeros_at=[]
        for phase in product((-1,1),repeat=3):
            if all(signs[i]*(phase[i-31] if i>30 else 1)==1 for i in range(34)):
                zeros_at.append(phase)
        check(len(zeros_at)==int(all(x==1 for x in word[:8])),'hidden sign test')
        anyphase+=len(zeros_at);origin+=(1,1,1) in zeros_at
    check((anyphase,origin)==(8,1),'twisted class count')
    print('2048 optional signed classes. 8 gapless, 1 at the original zero phase.')
def test():
    sign_test()
    w=[F(1)]*4;ss=F(1,16)
    Z=cost(PA,PB,w);K=inverse(Z)
    check(scale(33,Z)==[[130,73,75],[73,146,73],[75,73,135]],'ER45 Z')
    check(scale(33,cost(PA,PA,w))==[[130,73,65],[73,146,53],[65,53,115]],'changed endpoint')
    rays={}
    for a,b in product([1,3,5,6,7,8],repeat=2):
        P,R=PA[:3]+[a],PB[:3]+[b]
        Z1=cost(P,R,w);r=contrast(Z1);rays.setdefault(r,[]).append((a,b))
        check(inverse(Z1)==spacetime(P,R,[w],ss),'direct 24-site form')
        check(r==contrast(cost(P,R,[F(1,2),F(2,3),F(4,5),F(1,7)])),'contrast')
    check((0,0)not in rays and len(rays)==18 and rays[1,0]==[(1,3),(3,1)],'36 placements')
    print('36 placements, 18 contrast rays. Only (1,3) and (3,1) have the reference ray.')
    for i in range(4):
        for d in [F(-1,2),F(1),F(1,3)]:
            W=w[:];W[i]=1/(1+d)
            Kp=spacetime(PA,PB,[W],ss)
            check(Kp==inverse(cost(PA,PB,W)) and rank3(sub(Kp,K))==1,'single bridge')
            h=K[i-1][i-1] if i else sum(map(sum,K))
            check(det3(Kp)*(1+d*h)==det3(K),'determinant ratio')
    check(K[0][0]==F(591,1405),'first response')
    print('12 single-bridge shifts passed. Doubling resistance 1 gives determinant ratio 1405/1996.')
    for name in ('repeat','reconnect','weight','order'):
        x=pair(fixture(name))
        check(x['common_labelled_shape']==x['same_leading_form']==(name=='repeat'),'case '+name)
    for i in range(4):
        avg=w[:];avg[i]=F(3,4);delta=F(1,4);gains=[];dets=[]
        for mu,signs in [(4,(1,-1,1,-1)),(2,(1,1,-1,-1))]:
            gain,formula=shifted(PA,PB,avg,i,delta,ss,mu)
            rows=[]
            for f in signs:
                row=avg[:];row[i]+=delta*f;rows.append(row)
            bound(PA,PB,rows,ss)
            direct=spacetime(PA,PB,rows,ss)
            check(formula==direct,'space-time elimination')
            gains.append(gain);dets.append(det3(direct))
        check(gains[1]>gains[0]>0 and dets[1]>dets[0]>0,'order and equal-volume effect')
        print('Link',i,'alternating / paired positive shifts',*(format(float(t),'.10g') for t in gains))
    print('8 full 96-variable space-time reductions agree exactly with the closed formula.')
    # All four-step words with two visits to each strength on contact 1.
    choices=sorted(set(permutations([F(1),F(1),F(1,2),F(1,2)])))
    forms=set()
    for row in choices:
        W=[[F(1),v,F(1),F(1)]for v in row]
        forms.add(tuple(map(tuple,spacetime(PA,PB,W,ss))))
    check(len(forms)==2,'order classes')
    print('Six orders at contact 1 give two distinct forms. PASS. ER84 finite controls only.')
def numeric():
    import numpy as np
    E=graph(PA,PB)
    def direct(rows,p,eps,s2):
        L=np.eye(48,dtype=complex);I=np.eye(24,dtype=complex);O=I*0
        for w in rows:
            C=np.zeros((34,24),complex)
            for k,(i,j) in enumerate(E):
                C[k,i]=-1
                C[k,j]=np.exp(1j*eps*p[k-31]) if k>30 else 1
            L=np.block([[2*I-s2*C.conj().T@np.diag([1]*30+[float(t) for t in w])@C,-I],[I,O]])@L
        roots=np.linalg.eigvals(L)
        check(max(abs(abs(roots)-1))<1e-7,'spectral radius check')
        return np.min(np.abs(np.angle(roots)))**2/(len(rows)*eps)**2
    for n in ('order','repeat'):
        obj=fixture(n);ans=pair(obj)
        for key in ('first','second'):
            R=[[rat(x) for x in row] for row in obj[key]['weights']]
            for p in [np.array([1,0,0]),np.array([1,1,1]),np.array([1,-2,2])]:
                want=p@np.array(ans[key]['phase_squared_form'],float)@p
                err=[abs(1-direct(R,p,e,1/16)/want) for e in [.2,.1,.05,.025]]
                check(all(err[i+1]<err[i]*.30 for i in range(3)),'refinement control')
                print(n,key,list(map(int,p)),format(want,'.11g'),[format(v,'.4g') for v in err])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);g=parser.add_mutually_exclusive_group()
    g.add_argument('--numeric',action='store_true')
    g.add_argument('--basis',type=Path);g.add_argument('--case',type=Path)
    g.add_argument('--example',choices=['repeat','reconnect','weight','order'])
    a=parser.parse_args()
    if a.numeric:numeric()
    elif a.basis:
        check(json.loads(a.basis.read_bytes())['edges']==list(map(list,graph(PA,PB))),'ER45 edge mismatch')
        print('Matched all 34 directed edge labels from ER45.')
    elif a.example:print(json.dumps(fixture(a.example),indent=2))
    elif a.case:print(json.dumps(pair(json.loads(a.case.read_bytes())),default=str,indent=2))
    else:test()
