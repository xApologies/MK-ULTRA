#!/usr/bin/env python3
"""aera ER89. Python 3.10+, standard library. Run with no arguments.
Exact checks on the two labelled ER88 schedules, real screen examples and
four-sample phase comparisons. No fitted input or physical selection assumed.
--case FILE checks optional supplied JSON data, --example prints their format.
Use integers or quoted fractions. The screen case assumes fixed real spatial
channel columns in the same readable orthonormal frame. A nonzero direction
is normalized in the projector. The reported tensor is per unit AdjGain.
The samples case expects exactly four real readings of a fixed linear output
at corresponding cycle positions. It checks the pure paired-mode recurrence
without inferring that a source actually produces such a mode.
"""
from fractions import Fraction as F
from itertools import product
import argparse, json
from pathlib import Path

def check(c,reason):
    if not c:
        raise ValueError(reason)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def tr(A):
    return [list(r) for r in zip(*A,strict=True)]
def mm(A,B):
    cols=tr(B)
    return [[dot(row,col) for col in cols] for row in A]
def outer(x,y):
    return [[a*b for b in y] for a in x]
def minus(A,B):
    return [[a-b for a,b in zip(x,y,strict=True)] for x,y in zip(A,B,strict=True)]
def plus(A,B):
    return minus(A,scale(-1,B))
def scale(c,A):
    return [[c*x for x in row] for row in A]
def eye(n):
    return [[int(i==j) for j in range(n)]for i in range(n)]
def zeros(n):
    return [[0]*n for i in range(n)]
def rat(q):
    check(type(q) in (int,str,F),'expected integer or quoted fraction')
    return F(q)

def screen(n,tip1,tip13,tip15):
    n,a,b,c=[list(map(rat,v))for v in (n,tip1,tip13,tip15)]
    check(all(len(x)==3 for x in (n,a,b,c)) and dot(n,n)>0,'spatial inputs')
    P=minus(eye(3),scale(1/dot(n,n),outer(n,n)))
    v=[x-y for x,y in zip(b,c)]
    S=plus(outer(a,v),outer(v,a))
    U,V=tr(mm(P,tr([a,v])))
    H=minus(mm(mm(P,S),P),scale(sum(dot(x,y) for x,y in zip(P,S))/2,P))
    check(H==minus(plus(outer(U,V),outer(V,U)),scale(dot(U,V),P)),'screen formula')
    h2=sum(dot(r,r) for r in H)
    check(h2==2*dot(U,U)*dot(V,V) and all(dot(row,n)==0 for row in H)
          and sum(H[i][i] for i in range(3))==0,'screen identity')
    return {'TT_per_gain':[[str(x)for x in row]for row in H],
            'norm_squared_per_gain_squared':str(h2),'visible_term':bool(h2)}

def cosine(samples):
    z=[list(map(rat,row))for row in samples]
    check(len(z)==4 and len(z[0])>0 and len({len(row)for row in z})==1,'sample shape')
    den=2*sum(dot(row,row)for row in z[1:3])
    if den==0:
        return {'status':'zero signal' if not any(any(r) for r in z) else 'inconsistent'}
    pairs=[[a+b for a,b in zip(z[j-1],z[j+1])]for j in (1,2)]
    c=sum(dot(x,y) for x,y in zip(z[1:3],pairs))/den
    ok=all(a==2*c*b for x,y in zip(pairs,z[1:3]) for a,b in zip(x,y))
    if not ok or abs(c)>1:
        return {'status':'inconsistent'}
    return {'status':'interior' if abs(c)<1 else 'endpoint needs separate test','cosine':str(c)}

def detector_checks():
    count=0
    for n in [(0,0,1),(1,2,1),(2,1,1),(1,-1,2)]:
        for a,b in product(product(range(-1,2),repeat=3),repeat=2):
            screen(n,a,b,(0,0,0))
            count+=1
    check(not screen([0,0,1],[0,0,2],[1,0,0],[0,0,0])['visible_term'],'axial')
    check(not screen([0,0,1],[1,0,0],[2,1,3],[2,1,0])['visible_term'],'tip difference axial')
    for c in (F(-1,2),F(0),F(1,2),F(2,3)):
        z=[[-1],[0],[1],[2*c]]
        check(cosine(z)['cosine']==str(c),'fourth sample')
        for l,m in product([-1,0,1],repeat=2):
            z=[[F(l),F(m)],[F(m),-F(l)]]
            for i in range(2):
                z.append([2*c*b-a for a,b in zip(*z[-2:])])
            if l or m:
                check(cosine(z)['cosine']==str(c),'phase recovery')
            else:
                check(cosine(z)['status']=='zero signal','unobservable')
    check(cosine([[0],[0],[1],[0]])['status']=='inconsistent','unforced pulse')
    print(count,'screen identities, axial exceptions and phase tests passed.')

# Integer Bareiss elimination with row swaps.
def det(M):
    a=[list(row)for row in M];n=len(a);old=sgn=1
    for k in range(n-1):
        i=next((i for i in range(k,n)if a[i][k]),None)
        if i is None:return 0
        if i!=k:
            a[k],a[i]=a[i],a[k];sgn=-sgn
        pivot=a[k][k]
        for i in range(k+1,n):
            b=a[i][k]
            for j in range(k+1,n):
                a[i][j],r=divmod(pivot*a[i][j]-b*a[k][j],old)
                check(not r,'fraction-free division')
        old=pivot
    return sgn*a[-1][-1]

ring=[(j,(j+1)%9)for j in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
base=[(i+k,j+k)for i,j in ring for k in (0,12)]+[(12,0),(14,2),(16,4)]
def col(i,j,z=1):
    return [int(k==i)-z*int(k==j)for k in range(24)]
def site_checks():
    L=zeros(24)
    for i,j in base:
        d=col(i,j,-1 if (i,j) in [(14,2),(16,4)]else 1)
        L=plus(L,outer(d,d))
    d,h=col(15,1),col(13,1)
    D=tr([d,h]);G=mm(tr(D),D)
    check(G==[[2,1],[1,2]],'Gram')
    delta=minus(outer(h,h),outer(d,d))
    check(mm(delta,delta)==mm(mm(D,[[2,-1],[-1,2]]),tr(D)),'3 times contact projector')
    check(mm(mm(delta,delta),delta)==scale(3,delta),'rank-two spectrum')
    block=D;K=D
    for k in range(11):
        block=mm(L,block)
        K=[r+s for r,s in zip(K,block)]
    witness=det(K)
    check(witness==5427324518400,'Krylov witness')
    print('Exact 24-site determinant:',witness,'and contact identities passed.')

def solve_gram(E):
    M=[[F(0)]*25 for _ in range(24)]
    for a,b,d,w in E:
        M[a][a]+=w
        M[b][b]+=w
        M[a][b]-=w
        M[b][a]-=w
        M[a][-1]+=w*d
        M[b][-1]-=w*d
    for i in range(1,24):
        pivot=M[i][i]
        check(pivot>0,'grounded Laplacian')
        M[i]=[v/pivot for v in M[i]]
        for j in range(1,24):
            if j!=i and M[j][i]:
                m=M[j][i]
                M[j]=[u-m*v for u,v in zip(M[j],M[i])]
    return [F(0)]+[row[-1] for row in M[1:]]
def energy(E,v):
    div=[F(0)]*24
    total=F(0)
    for a,b,d,w in E:
        drop=d+v[b]-v[a]
        total+=w*drop**2
        div[a]-=w*drop
        div[b]+=w*drop
    check(not any(div),'site imbalance at candidate minimizer')
    return total
def edges(p,x,y):
    E=[(i,j,F(0),F(1)) for i,j in base[:-2]]
    E.extend([(14,2,F(p[0]),F(1)),(16,4,F(p[1]),F(1))])
    E.extend((j,1,F(p[2]),F(w))for j,w in [(15,x),(13,y)]if w)
    return E
def static(p,x=0,y=0):
    E=edges(p,x,y)
    v=solve_gram(E)
    return energy(E,v),v
def forms():
    # Verify the two closed linear drop rows on a basis.
    for p in eye(3):
        _,v=static(p)
        x,y,z=p
        check(z+v[1]-v[15]==z-F(7*x+5*y,17),'drop X')
        check(z+v[1]-v[13]==z-F(7*x,17)-F(195*y,1241),'drop Y')
    data={}
    for p in ((1,2,1),(2,1,1),(17,0,7)):
        o,v=static(p);dx=p[2]+v[1]-v[15];dy=p[2]+v[1]-v[13]
        r,_=static(p,F(1,2))
        a,_=static(p,F(1,4),F(1,4))
        upper=o+F(21,76)*(dx*dx+dy*dy)
        check(o<=a<=upper and o<=r,'mean and upper inequalities')
        data[p]=(o,dx,dy,r,a,upper)
        print(p,'closed, D15, D13, mean repeat, mean alternate, upper alt:',*data[p])
        if not dx:
            check(energy(edges(p,1,0),v)==o,'common X')
        if not dy:
            check(energy(edges(p,0,1),v)==o,'common Y')
    o,x,y,r,a,u=data[1,2,1]
    check(x==0 and y==F(20,73) and o==r==F(66,73) and a==F(4379662,4769311),'positive')
    check((a-r)/r==F(2470400,157387263),'relative gap')
    o,x,y,r,a,u=data[2,1,1]
    check(x==-F(2,17) and y==F(24,1241) and o==F(1266,1241),'negative probe')
    # 0 < 8t < 2-sqrt(2) gives t < 2/27 since (38/27)^2 < 2.
    check(F(38,27)**2<2 and F(2,27)/(2-8*F(2,27))==F(1,19),'uniform range')
    check(u-o==F(114933,29261539)<F(66,16711)==r-o,'strict negative')
    check(r-u==F(624483,28764092837),'negative gap')
    check(data[17,0,7]==(102,0,0,102,102,102),'common zero line')
    print('Sign comparison and common kernel witness passed.')

def fdet(M):
    A=[list(map(F,row))for row in M];n=len(A);ans=F(1)
    for i in range(n):
        k=next((k for k in range(i,n)if A[k][i]),None)
        if k is None:return F(0)
        if k!=i:A[i],A[k]=A[k],A[i];ans=-ans
        b=A[i][i];ans*=b
        for j in range(i+1,n):
            x=A[j][i]/b
            if x:
                for l in range(i,n):A[j][l]-=x*A[i][l]
    return ans

def probe(z):
    # Evaluate Laurent polynomials, replacing conjugate z by 1/z.
    # Nonunit z witnesses are algebraic tests, never propagation settings.
    z=F(z);L=zeros(24)
    for i,j in base:
        u={(14,2):z,(16,4):z*z}.get((i,j),F(1))
        L=plus(L,outer(col(i,j,u),col(i,j,1/u)))
    a=[int(i==10)-int(i==2) for i in range(12)]
    b=[int(i in (9,11))-int(i in (1,3)) for i in range(12)]
    UV=tr([[z*k for k in w]+w for w in (a,b)])
    check(mm(L,UV)==mm(UV,[[4,-2],[-1,2]]),'hidden eigenpair')
    check(mm([col(j,1,1/z)for j in (15,13)],UV)==zeros(2),'old and new tip drops')
    D=tr([col(j,1,z)for j in (15,13)])
    K=D
    for i in range(10):
        D=mm(L,D)
        K=[u+v for u,v in zip(K,D)]
    return fdet(K[:22])
def exceptional():
    witness=probe(2)
    check(witness==-F(222084321406155,8),'rank 22 witness')
    # L(z) times UV(z) has exponents within [-2,3]. Six samples
    # suffice for that identity after multiplying by z squared.
    for p in (-3,-2,-1,1,3):probe(p)
    print('Original probe: exact hidden pair and 22-row minor',witness)

def run():
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    opts=parser.add_mutually_exclusive_group()
    opts.add_argument('--example',action='store_true')
    opts.add_argument('--case',type=Path)
    opt=parser.parse_args()
    if opt.example:
        print(json.dumps({'screen':{'n':[0,0,1],'tip1':[1,0,0],'tip13':[0,1,1],'tip15':[0,0,1]},
                          'samples':[[-1],[0],[1],['4/3']]},indent=2))
    elif opt.case:
        obj=json.loads(opt.case.read_text(encoding='utf-8-sig'))
        check(bool(obj) and set(obj)<={'screen','samples'},'case fields')
        out={}
        if 'screen'in obj:out['screen']=screen(**obj['screen'])
        if 'samples'in obj:out['samples']=cosine(obj['samples'])
        print(json.dumps(out,indent=2))
    else:
        site_checks();exceptional();forms();detector_checks()
        print('ER89 checks passed. No native selection or gravitational measurement is inferred.')
if __name__=='__main__':run()
