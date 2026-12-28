#!/usr/bin/env python3
"""ER85. Exact simultaneous balance for the marked ER45 comparison.
Requires Python >=3.10. No downloads or third-party modules.
No arguments runs the independent controls. To check supplied steps,
--example move > example.json, then --case example.json.
Each step uses 34 effective weights in ER45 order, with positive bead
interiors and nonnegative contacts (0 is actual absence). A and B are
LOCAL shell labels 0..8, ordered by the four contact marks. Do not
relabel sites between steps. Integers and quoted fractions only.
If s_squared is supplied for four steps, a periodic replay is performed
under the sufficient bound for that test. It is omitted outside the bound.
A schedule is a mathematical input, never a native admission decision.
Output entries use exact rational strings. All names are local controls.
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
def strength_map(E,phi):
    out=zeros(72,len(E))
    for e,(i,j,k,w) in enumerate(E):
        for l in range(3):
            z=phi[j][l]-phi[i][l]+(k==l)
            out[3*i+l][e]=-z;out[3*j+l][e]=z
    return out
def peaks(phi):
    pairs=[]
    for q in [[-1]*3]+eye(3):
        vals=[x[0]-(i<12 and q[0]==-1) for i,x in enumerate(mul(phi,tr([q])))]
        check(vals.count(max(vals))==vals.count(min(vals))==1,'ambiguous extrema')
        pairs.append((vals.index(max(vals)),vals.index(min(vals))))
    return pairs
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
def order_formula(A,B,s2,mu):
    M=mean([A,B]);D=scale(F(1,2),sub(A,B))[:24]
    H=sub(scale(F(mu)/s2,eye(24)),[r[:24]for r in M[:24]])
    correction=mul(tr(D),solve(H,D))
    return field(sub(M,scale(-1,correction)))[1]
def examine(obj):
    Es=[parse(st) for st in obj['steps']];check(Es,'no steps')
    Ms=list(map(block,Es))
    vals=[field(m) for m in Ms]
    phi,K=field(mean(Ms))
    stacked=[row for m in Ms for row in residual(m,phi)]
    r,kernel=null(stacked)
    common=[row for p,h in vals for row in sub(phi,p)]
    check(rank(common)==r and rank(common+stacked)==r,'residual kernel')
    Ks=[h for p,h in vals]
    G=sub(K,mean(Ks));check(psd(G) and rank(G)==r and rank(G+stacked)==r,'static minimum identity')
    report=dict(steps=len(Es),balanced_in_all_three=(r==0),incompatible_rank=r,
           common_dimension=3-r,common_covector_basis=kernel,instantaneous_ranks=list(map(rank,Ks)),
           static_forms_identical=all(h==Ks[0] for h in Ks),mean_graph_form=K,
           scope='Supplied labelled scalar graphs only. No claim of native admission or tensor visibility.')
    if len(Es)==4 and 's_squared' in obj:
        s2=rat(obj['s_squared']);check(s2>0,'step coefficient')
        good,d=stable(Es,s2)
        report['sufficient_periodic_bound']=good
        if good:
            D=direct(Es,s2);C=sub(D,K)
            V=scale(F(1,4),mul(tr(stacked),stacked))
            check(psd(C) and rank(C)==r and rank(C+stacked)==r,'dynamic kernel')
            check(psd(sub(C,scale(s2/4,V)))and psd(sub(scale(s2/(2-2*s2*d),V),C)),'bounds')
            report.update(periodic_form=D,correction_rank=rank(C),two_bounds_pass=True)
    return report
def example(key):
    a=step();b=step();off=step();off['weights'][33]=0
    b['weights'][31]='1/2'
    c=step(B=[0,2,4,1]);d=step(B=[0,2,4,5])
    e=step();e['weights'][5:7]=[2,'2/3']
    g=step(w=['1/2']*34)
    return dict(steps=dict(scale=[a,g,a,g],contact=[a,b,a,b],move=[a,off,c,off],
              close=[a,off,a,off],tour=[a,off,c,off,d,off],series=[a,e,a,e])[key],s_squared='1/16')
def ambient(E):
    R=[[F(10**5)]*24 for _ in range(24)]
    for i in range(24):R[i][i]=F(0)
    for i,j,k,w in E:
        if w:R[i][j]=R[j][i]=1/w
    for k,i,j in product(range(24),repeat=3):
        R[i][j]=min(R[i][j],R[i][k]+R[k][j])
    return [R[i][j] for i in range(24) for j in range(24) if i//12==j//12]
def controls():
    a=step();E=parse(a);P,K=field(block(E))
    check(scale(33,inverse(K))==[[130,73,75],[73,146,73],[75,73,135]],'ER84 reference')
    options=(1,3,5,6,7,8);counts=[0]*4;total=0
    for i,j in product(options,repeat=2):
        for w in [[1]*34,list(range(1,35))]:
            e=parse(step([0,2,4,i],[0,2,4,j],w));p,h=field(block(e))
            R=strength_map(e,p)
            check(rank(R)==33 and mul(R,tr([w]))==zeros(72,1),'rank or scaling')
            check(peaks(p)==[(x,y)for x,y,k,z in e[30:]],'label extrema')
            total+=1
            if w[0]==w[1]:counts[rank(sub(P,p))]+=1
    check(counts==[1,1,34,0],'placement ranks')
    print(total,'positive networks, rank 33 and all four endpoint pairs recovered.')
    print('Unit placement counts by incompatibility rank',counts)
    for perm in permutations(PB):
        e=parse(step(B=list(perm)));p,h=field(block(e))
        check(peaks(p)==[(x,y)for x,y,k,z in e[30:]] and (p==P)==(list(perm)==PB),'permutation')
    print('24 pairings checked.')
    for n,r in [('scale',0),('contact',1),('close',1),('move',2),('tour',3),('series',1)]:
        o=example(n);out=examine(o)
        check(out['incompatible_rank']==r,n)
        if n=='move':
            check(out['common_covector_basis']==[[F(17,7),0,1]],'surviving probe')
            check(mul(K,[[17],[0],[7]])==[[6],[-3],[0]],'surviving currents')
            check(out['instantaneous_ranks']==[3,2,3,2],'closing stages')
            check(len({tuple(ambient(parse(b)))for b in o['steps']})==1,'boundary shortcut')
            check(scale(33,inverse(field(block(parse(o['steps'][2])))[1]))==[[130,73,65],[73,146,53],[65,53,115]],'reconnected')
        if n=='series':check(out['static_forms_identical'],'series')
        print(n,'common dimension',out['common_dimension'],'periodic correction rank',out.get('correction_rank','not requested'))
    for n in ['contact','series','scale','move','close']:
        o=example(n);b=o['steps'][2 if n=='move' else 1]
        Ea,Eb=parse(a),parse(b);A,B=block(Ea),block(Eb)
        s2=F(1,16);check(stable([Ea,Eb],s2)[0],'stability')
        alt=order_formula(A,B,s2,4);pair=order_formula(A,B,s2,2)
        check(alt==direct([Ea,Eb,Ea,Eb],s2) and pair==direct([Ea,Ea,Eb,Eb],s2),'order formula')
        delta=sub(pair,alt);H=sub(field(A)[0],field(B)[0])
        check(psd(delta) and rank(delta)==rank(H)==rank(delta+H),'rank of order effect')
        check((det3(pair)>det3(alt))==(rank(H)>0),'volume')
    print('10 direct four-step vs reduced order checks passed. All exact controls passed.')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    gp=ap.add_mutually_exclusive_group()
    gp.add_argument('--case',type=Path);gp.add_argument('--basis',type=Path)
    gp.add_argument('--example',choices=['scale','contact','close','move','tour','series'])
    args=ap.parse_args()
    if args.case:print(json.dumps(examine(json.loads(args.case.read_bytes())),default=str,indent=2))
    elif args.example:print(json.dumps(example(args.example),indent=2))
    elif args.basis:
        check(json.loads(args.basis.read_bytes())['edges']==list(map(list,graph(PA,PB))),'ER45 edge labels')
        print('ER45 order and all 34 oriented labels verified.')
    else:controls()
