#!/usr/bin/env python3
"""ER86. Exact controls for the ER85 X,O,Y,O move. Python 3.10+.
Default: stdlib verification. --waves: optional independent NumPy checks.
--example: JSON input for --screen FILE (readable TT, 2 symmetric real 3x3
matrices at one nonzero direction, already in a Euclidean rest frame).
Use integers and quoted fractions. --basis FILE checks ER45 --basis.
No graph admission, native tensor lift or physical calibration is assumed.
"""
from fractions import Fraction as F
from itertools import permutations
from math import lcm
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
def add_square(A,terms,w):
    for i,x in terms:
        for j,y in terms:A[i][j]+=w*x*y
base=[(i,(i+1)%9)for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
internal=base+[(a+12,b+12) for a,b in base]
PA=[0,2,4,1];PB=[0,2,4,3]
def graph(A,B):return internal+[(12+b,a)for a,b in zip(A,B)]
def tr(A):return list(map(list,zip(*A,strict=True)))
def mul(A,B):
    cols=tr(B)
    return [[sum(x*y for x,y in zip(r,c,strict=True)) for c in cols] for r in A]
def mean(seq):
    return [[sum(c)/len(seq) for c in zip(*r,strict=True)] for r in zip(*seq,strict=True)]
def null(A):
    # RREF. Return rank and basis in the original column order.
    m=[list(map(F,row))for row in A];N=len(m[0]);p=[]
    for j in range(N):
        i=len(p)
        h=next((t for t in range(i,len(m)) if m[t][j]),None)
        if h is None:continue
        m[i],m[h]=m[h],m[i];v=m[i][j]
        m[i]=[x/v for x in m[i]]
        for t,r in enumerate(m):
            if t!=i and r[j]:m[t]=[x-r[j]*y for x,y in zip(r,m[i])]
        p.append(j)
    basis=[]
    for j in range(N):
        if j in p:continue
        v=[F(int(k==j))for k in range(N)]
        for i,t in enumerate(p):v[t]=-m[i][j]
        basis.append(v)
    return len(p),basis
def rank(A):return null(A)[0]
def psd(M):
    return (M==tr(M) and all(M[i][i]>=0 for i in range(3)) and det3(M)>=0 and
            all(M[i][i]*M[j][j]>=M[i][j]**2 for i,j in permutations(range(3),2)))
def step(A=PA,B=PB,w=None):
    return dict(A=A,B=B,weights=([1]*34 if w is None else w))
def parse(row):
    a,b=row['A'],row['B']
    for v in (a,b):
        check(type(v)==list and len(v)==4 and all(type(i)==int and 0<=i<9 for i in v)
              and len(set(v))==4,'four distinct local shell ports per bead')
    w=list(map(rat,row['weights']))
    check(len(w)==34 and min(w[:30])>0 and min(w[30:])>=0 and max(w[30:])>0,'invalid weights or disconnected step')
    return [(i,j,k-31,t) for k,((i,j),t) in enumerate(zip(graph(a,b),w,strict=True))]
def block(E):
    M=zeros(27,27)
    for i,j,k,w in E:
        add_square(M,[(i,-1),(j,1)]+([(24+k,1)]if k>=0 else []),w)
    return M
def field(M):
    # Vertex 0 grounded. Return the 24 x 3 adjustment and 3 x 3 response.
    phi=zeros(1,3)+solve([r[1:24] for r in M[1:24]],scale(-1,[r[24:]for r in M[1:24]]))
    F0=mul(M,phi+eye(3))
    check(F0[:24]==zeros(24,3) and psd(F0[24:]),'static equations')
    return phi,F0[24:]
def residual(M,phi):
    return mul(M[:24],phi+eye(3))
def stable(Es,s2):
    maximum=F(0)
    for E in Es:
        deg=[F(0)]*24
        for i,j,k,w in E:deg[i]+=w;deg[j]+=w
        maximum=max(maximum,max(deg))
    gap=2-2*s2*maximum
    return gap>0 and gap**2>2,maximum
def direct(Es,s2):
    # Independent 96-profile calculation. Ground site 0 of the first slice.
    size=24*4-1
    T=zeros(size+3,size+3)
    for t,E in enumerate(Es):
        for i,j,k,w in E:
            a=[(24*t+i-1,-1),(24*t+j-1,1)]+([(size+k,1)]if k>=0 else [])
            add_square(T,[z for z in a if z[0]>=0],w)
        for i in range(24):
            a=[(24*t+i-1,-1),(24*((t+1)%4)+i-1,1)]
            add_square(T,[z for z in a if z[0]>=0],-F(1)/s2)
    return scale(F(1,4),schur(T,size))
def sequence():
    old=step();off=step();off["weights"][33]=0
    new=step(B=[0,2,4,1])
    return list(map(parse,[old,off,new,off]))
def add(A,B):return sub(A,scale(-1,B))
def rows(n,*idx):return [[F(i==j) for j in idx] for i in range(n)]
def closed(z1,z2):
    E=sequence()[1]
    L=zeros(24,24)
    for i,j,k,w in E:
        add_square(L,[(i,-1),(j,{0:z1,1:z2}.get(k,1))],w)
    D=sub(rows(24,1,1),rows(24,15,13))
    return L,D
def horiz(A,B):return [x+y for x,y in zip(A,B,strict=True)]
def krylov(L,D,n):
    C=D
    for k in range(1,n):
        D=mul(L,D);C=horiz(C,D)
    return C
def det(A):
    M=[row[:] for row in A];n=len(M);p=F(1)
    for i in range(n):
        k=next((k for k in range(i,n)if M[k][i]),None)
        if k is None:return F(0)
        if k!=i:M[i],M[k]=M[k],M[i];p=-p
        t=M[i][i];p*=t
        for k in range(i+1,n):
            if M[k][i]:
                z=M[k][i]/t
                for j in range(i,n):M[k][j]-=z*M[i][j]
    return p
def sector_check():
    L,D=closed(1,1);M=mul(tr(D),D)
    check(M==[[2,1],[1,2]],'contact Gram')
    # Zero-phase invisible complement = same profile on both beads, even in reflection.
    C=krylov(L,D,12);check(rank(C)==17,'origin')
    classes=[0,1,2,1,0,3,4,4,3,5,6,5]
    Z=[eye(7)[k]for k in 2*classes]
    check(rank(Z)==7 and mul(tr(Z),C)==zeros(7,24),'complement')
    moments=[(2,1,2),(4,2,4),(12,7,12),(50,35,52)]
    X=D
    for a,b,c in moments:
        check(mul(tr(D),X)==[[a,b],[b,c]],'closed moment')
        X=mul(L,X)
    # Compression entry is a polynomial of degree at most 4. Five rational
    # arguments verify the complete coefficients, without inversion or roots.
    S=[[1,0],[0,-1]];E=[[1,0],[0,0]]
    for t in map(F,[-2,-1,0,1,2]):
        A=sub(scale(2,eye(24)),scale(t,L))
        G=mul(tr(D),mul(A,D))
        H=sub(mul(tr(D),mul(A,mul(A,mul(A,D)))),scale(t,mul(mul(G,E),G)))
        C0=sub(mul(mul(G,S),H),mul(mul(H,S),G))
        check(C0[0][1]==4*t*(t-1)*(25*t*t-24*t+6),'periodic moving sector polynomial')
    L,D=closed(-1,-1)
    witness=det(krylov(L,D,12))
    check(witness==5427324518400,'rank witness')
    print('Krylov ranks 17 and 24, exact determinant',witness)
    print('Compressed commutator polynomial verified.')
def square_count(E):
    edges={tuple(sorted((i,j)))for i,j,k,w in E if w}
    adj=[{b for a,b in edges if a==i}|{a for a,b in edges if b==i}for i in range(24)]
    num=sum((m:=len(adj[i]&adj[j]))*(m-1)//2 for i in range(24) for j in range(i))
    return len(edges),num//2
def compare(s2):
    Es=sequence()
    check(stable(Es,s2)[0],'outside four-step sufficient range')
    Ms=list(map(block,Es));P,K=field(mean(Ms))
    R=[row for m in Ms for row in residual(m,P)]
    H=direct(Es,s2);C=sub(H,K)
    target=(2,[[F(17,7),0,F(1)]])
    check(null(R)==null(C)==target and psd(C) and det3(H)>0,'ER85 correction')
    return H,K,C
def tt(obj):
    n=list(map(rat,obj['direction']))
    check(len(n)==3 and any(n),'nonzero 3-vector required')
    P=sub(eye(3),scale(1/sum(x*x for x in n),mul(tr([n]),[n])))
    def proj(h):
        t=mul(mul(P,h),P)
        return sub(t,scale(sum(t[i][i]for i in range(3))/2,P))
    out=[]
    for H in obj['tensors']:
        T=[list(map(rat,r))for r in H]
        check(len(T)==3 and T==tr(T),'symmetric 3 by 3 tensors')
        V=proj(T)
        check(V==proj(V) and mul([n],V)==zeros(1,3) and sum(V[i][i]for i in range(3))==0,'TT')
        out.append(sum(V,[]))
    check(len(out)==2,'expected two tensor responses')
    gram=mul(out,tr(out))
    return dict(gram=gram,determinant=det(gram),readable_rank=rank(gram),
         scope='Supplied real tensor columns in a readable orthonormal frame at one common covector. No native identification.')
def sample():
    return dict(direction=[0,0,1],tensors=[[[1,0,0],[0,-1,0],[0,0,0]],[[0,1,0],[1,0,0],[0,0,0]]])
def controls():
    es=sequence()
    counts=[square_count(E) for E in es]
    check(counts==[(34,1),(33,0),(34,2),(33,0)],'cycles')
    print('Finite graph (edge count, squares)',counts)
    word=[tuple(sorted((i,j) for i,j,k,w in graph_step if w)) for graph_step in es]
    check(word[1]==word[3] and word[0]!=word[2],'repeated closed context')
    check(len(set(zip(word,word[1:]+word[:1])))==4,'two-gap history')
    print('A deterministic graph-only successor cannot yield this cycle.')
    sector_check()
    for s2 in (F(1,16),F(1,32)):
        H,K,C=compare(s2)
        print('s^2',s2,'relative to static mean: rank 2, kernel (17,0,7).')
        print('Spatial correction top block (rounded)',*(format(float(C[i][j]),'.10g')for i,j in [(0,0),(0,1),(1,1)]))
    p=sample();first,second=p['tensors']
    k=[[0,0,1],[0,0,2],[1,2,6]]
    for t,r in [([first,second],2),([first,add(first,k)],1),([k,eye(3)],0)]:
        check(tt(dict(direction=[0,0,1],tensors=t))['readable_rank']==r,'TT rank')
    check(tt(dict(direction=[1,1,1],tensors=[first,second]))['readable_rank']==2,'tilted TT rank')
    print('Screen examples of ranks 0, 1 and 2 and tilted check passed.')
def waves():
    import numpy as np
    Es=sequence();s2=F(1,16)
    correction=compare(s2)[2]
    I=np.eye(24);Z=0*I
    W=1j*np.block([[Z,I],[-I,Z]])
    def run(p,eps):
        mats=[]
        for E in Es:
            L=np.zeros((24,24),dtype=complex)
            for i,j,k,w in E:
                r=-I[:,i]+(np.exp(-1j*eps*p[k])if k>=0 else 1)*I[:,j]
                L+=float(w)*np.outer(r,r.conj())
            mats.append(L)
        R=np.eye(48)
        for L in mats:
            A=np.block([[2*I-float(s2)*L,-I],[I,Z]])
            R=A@R
            check(np.max(abs(R.conj().T@W@R-W))<1e-11,'two-slice form')
        z,V=np.linalg.eig(R);a=np.angle(z)/4
        h=np.argsort(abs(a))[:2]
        check(np.prod(a[h])<0 and np.max(abs(abs(z)-1))<1e-7,'low pair')
        for j in h:
            charge=(V[:,j].conj()@W@V[:,j]).real
            check(charge*a[j]>0,'signed low mode')
        t=a[h].max()
        la=np.linalg.eigvalsh(sum(mats)/4)[0]
        tm=2*np.arcsin(np.sqrt(float(s2)*max(la,0))/2)
        return (t*t-tm*tm)/eps**2
    for direction in [[1,0,0],[0,1,0],[1,0,F(7,17)]]:
        p=np.array(direction,dtype=float)
        goal=float(s2*mul(mul([direction],correction),tr([direction]))[0][0]/24)
        estimates=[run(p,e)for e in (.2,.1,.05)]
        print('probe',p,'limit',format(goal,'.7g'),'four-step estimates',*[format(a,'.7g')for a in estimates])
        err=[abs(w-goal)for w in estimates]
        check(err[-1]<err[0]*.11+2e-12,'convergence')
    print('Two-slice current and branch signs passed. These numerical controls do not decide admissibility.')
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    g=a.add_mutually_exclusive_group()
    g.add_argument('--waves',action='store_true')
    g.add_argument('--example',action='store_true')
    g.add_argument('--screen',type=Path)
    g.add_argument('--basis',type=Path)
    o=a.parse_args()
    if o.basis:
        check(json.loads(o.basis.read_bytes())['edges']==list(map(list,graph(PA,PB))),'basis')
        print('All 34 ER45 edge orientations match.')
    elif o.example:print(json.dumps(sample(),indent=2))
    elif o.screen:print(json.dumps(tt(json.loads(o.screen.read_bytes())),default=str,indent=2))
    elif o.waves:waves()
    else:controls()
