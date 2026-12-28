#!/usr/bin/env python3
"""aera ER91. Python 3.10+, standard library. Exact rational controls only.
Run without arguments for all checks. --example prints a synthetic input.
--case FILE reconstructs a marked covariant metric and checks its shape.
Add --cone to return just a JSON input for the ER90 verifier on this frame.
Input q values are squared timelike interval rates on a common scale. Use
integers or quoted rational numbers, order 1,2,3 for plus and minus and
12,13,23 for pairs. h is one common nonzero displacement in return units.
A case needs a witnessed differentiable realization of the marked increments.
The program cannot certify admissibility, absolute time, or a physical branch.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations,product
import argparse,json

def need(ok,msg):
    if not ok: raise ValueError(msg)
def rat(a):
    need(type(a) in (int,str,F),'use integer or quoted rational')
    return F(a)
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def mv(A,x):
    return [dot(row,x) for row in A]
def q(A,x):
    return dot(x,mv(A,x))
def tr(A):
    return [list(row) for row in zip(*A,strict=True)]
def mm(A,B):
    return [[dot(row,col) for col in tr(B)] for row in A]
def scale(a,A):
    return [[a*v for v in row] for row in A]
def add(A,B):
    return [[a+b for a,b in zip(u,v,strict=True)] for u,v in zip(A,B,strict=True)]
def eye(n):
    return [[F(i==j) for j in range(n)]for i in range(n)]
def diag(v):
    return [[F(a)*(i==j)for j in range(len(v))]for i,a in enumerate(v)]
def inv(A):
    n=len(A)
    X=[list(map(F,row))+u for row,u in zip(A,eye(n))]
    for j in range(n):
        k=next((i for i in range(j,n) if X[i][j]),None)
        need(k is not None,'singular')
        X[j],X[k]=X[k],X[j]
        a=X[j][j]
        X[j]=[z/a for z in X[j]]
        for i in range(n):
            if j==i or not X[i][j]: continue
            a=X[i][j]
            X[i]=[v-a*z for v,z in zip(X[i],X[j])]
    return [row[n:] for row in X]
def positive(A):
    if A!=tr(A):return False
    while A:
        d=A[0][0]
        if d<=0:return False
        A=[[x-r[0]*y/d for x,y in zip(r[1:],A[0][1:])] for r in A[1:]]
    return True
def show(M):
    return [[str(x) for x in row] for row in M]
def col(M,i):
    return [r[i] for r in M]

# These fractions are consequences of the fixed graph. No empirical inputs.
rep=F(73,65)
lo=F(4497776,4032855)
hi=F(22211,19905)
pairs=list(combinations(range(3),2))
def assemble(d,m,S):
    return [[-d]+m]+[[a]+u for a,u in zip(m,S)]
def read(G,h):
    def value(u):
        return -q(G,[F(1)]+u)
    unit=scale(h,eye(3))
    return dict(h=str(h),q0=str(-G[0][0]),plus=[str(value(u))for u in unit],
                minus=[str(value([-a for a in u]))for u in unit],
                pairs=[str(value([a+b for a,b in zip(unit[i],unit[j])])) for i,j in pairs])
def recover(data):
    need(isinstance(data,dict) and set(data)=={'q0','h','plus','minus','pairs'},'input fields')
    h,d=rat(data['h']),rat(data['q0'])
    need(h!=0 and d>0,'nonzero h and timelike base required')
    def row(key):
        r=data[key]
        need(isinstance(r,list) and len(r)==3,'expected three entries for '+key)
        vals=list(map(rat,r))
        need(min(vals)>0,'only squared timelike rates are accepted')
        return vals
    p,n,b=map(row,['plus','minus','pairs'])
    m=[(y-x)/(4*h)for x,y in zip(p,n)]
    S=diag([(2*d-x-y)/(2*h*h) for x,y in zip(p,n)])
    for (i,j),v in zip(pairs,b):
        S[j][i]=S[i][j]=(p[i]+p[j]-d-v)/(2*h*h)
    need(positive(S),'spatial block must be positive definite')
    return assemble(d,m,S)
def report(G):
    d=-G[0][0]
    m=G[0][1:]
    S=[r[1:]for r in G[1:]]
    need(d>0 and positive(S),'frame')
    scale0=inv(S)
    shift=mv(scale0,m)
    lapse2=d+dot(m,shift)
    C=inv(G)
    need(C[0][0]==-1/lapse2 and C[0][1:]==[x/lapse2 for x in shift],'block inverse')
    ratio=S[1][1]/S[0][0]
    x=mv(S,[6,-3,0])
    common=x[0]>0 and x[1]==0 and 17*x[2]==7*x[0]
    tag='neither'
    if common and not any(m):
        if ratio==rep:tag='repeat'
        if lo<ratio<hi:tag='alternate'
    return dict(covariant=show(G),inverse=show(C),marked_rate_squared=str(d),
                lapse_squared=str(lapse2),shift=list(map(str,shift)),
                spatial_ratio=str(ratio),common_direction_pass=common,
                necessary_screen=tag,physical_identification='unresolved',
                domain='ER90 leading cone, fixed phase frame and stated graph interval only')
def contraction(R,D):
    return mm(tr(D),mm(inv(R),D))
def graph():
    # Assemble every interior edge independently from the two ring cycles.
    E=[(j,(j+1)%9) for j in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    E=[(i+k,j+k) for k in [0,12] for i,j in E]+[(12,0),(14,2),(16,4)]
    def edge(i,j):
        return [F(j==k)-F(i==k) for k in range(24)]
    B=[edge(i,j) for i,j in E]
    L=mm(tr(B),B)
    need(max(L[i][i] for i in range(24))==4,'degree')
    U=[[F(0)]*3 for _ in E]
    U[-2:]=eye(3)[:2]
    V=[edge(15,1),edge(13,1)]
    # Site 0 grounded for zero-sum columns.
    H=[[F(0)]*24]+[[F(0)]+u for u in inv([r[1:]for r in L[1:]])]
    phi=scale(-1,mm(H,mm(tr(B),U)))
    drops=add(U,mm(B,phi))
    need(not any(any(r) for r in mm(tr(B),drops)),'site balance')
    A=mm(tr(drops),drops)
    D=add([eye(3)[2]]*2,mm(V,phi))
    R0=mm(V,mm(H,tr(V)))
    need(A==[[F(6,17),-F(3,17),0],[-F(3,17),F(390,1241),0],[0,0,0]],'closed form')
    need(D==[[-F(7,17),-F(5,17),1],[-F(7,17),-F(195,1241),1]],'drop rows')
    need(R0==[[F(844,561),F(29,34)],[F(29,34),F(1764,1241)]],'static resistance')
    return A,D,L,V,R0

def shapes(base,t):
    A,D,L,V,R0=base
    need(0<t and 2-8*t>0 and (2-8*t)**2>2,'t outside range')
    def block(j):
        G=inv(add(L,scale(-j/t,eye(24))))
        return mm(V,mm(G,tr(V)))
    R2,R4=block(2),block(4)
    J=diag([1,-1])
    M=add(add(scale(4,eye(2)),R0),add(scale(2,mm(J,mm(R2,J))),R4))
    need(positive(M) and M[0][1]>R0[0][1],'cross-contact term')
    z=q(M,[1,-1])
    z0=F(22211,2409)
    need(z0-F(12,19)-F(1,23)<z<z0,'strict bounds')
    resistance=2+R4[0][0]
    need(1<resistance<2,'repeating equivalent resistance')
    Kr=add(A,contraction([[resistance+R0[0][0]]],D[:1]))
    Ka=add(A,contraction(M,D))
    for key,K in [('repeat',Kr),('alternate',Ka)]:
        S=inv(K)
        ztest=report(assemble(F(1),[F(0)]*3,S))
        need(ztest['necessary_screen']==key,'shape')
        delta=0 if key=='repeat' else F(10,73)**2/z
        need(S[1][1]/S[0][0]==F(6,17)/(F(390,1241)+delta),'ratio formula')
        need(2*S[0][1]==S[1][1] and q(K,[17,0,7])==102,'common direction')
    return Kr,Ka,z

def tests():
    base=graph()
    A,D,L,V,R0=base
    z0=q(add(scale(4,eye(2)),R0),[1,-1])
    r=lambda z:F(6,17)/(F(390,1241)+F(10,73)**2/z)
    need(z0==F(22211,2409) and r(z0)==hi and r(z0-F(12,19)-F(1,23))==lo,'exact enclosing interval')
    need(0<lo<hi<rep and F(38,27)**2<2,'separated thresholds')
    need(F(3,2)**2>2 and F(9,2)>2*F(3,2),'spectral positivity bounds')
    expected=[[F(130,33),F(73,33)],[F(73,33),F(146,33)]]
    need(inv([row[:2] for row in A[:2]])==expected,'closed pair')
    for i,conductance in product([0,1],[F(1,2),F(1),F(3,2)]):
        S=inv(add(A,contraction([[1/conductance+R0[i][i]]],[D[i]])))
        need([row[:2]for row in S[:2]]==expected,'instantaneous pair')
    zs=[]
    for t in [F(1,128),F(1,32),F(1,14),F(73,1000)]:
        Kr,Ka,z=shapes(base,t)
        zs.append(z)
    need(all(x>y for x,y in zip(zs,zs[1:])),'monotonicity controls')
    print('Verified the 24-site closed graph, six static checks and eight dynamic shapes.')
    print('Repeat',str(rep),'alternate strictly between',str(lo),'and',str(hi))
    n=0
    for a,b,c,d in product(range(-1,2),repeat=4):
        H=[[F(1),F(a),F(b)],[0,F(1),F(c)],[0,0,F(1)]]
        S=mm(tr(H),H)
        G=assemble(F(4),list(map(F,[a,b,d])),S)
        for h in [F(1,8),F(1,16)]:
            data=read(G,h)
            need(recover(data)==G,'ten intervals')
            need(F(report(G)['spatial_ratio'])==S[1][1]/S[0][0],'ratio')
            need((2*F(data['q0'])-F(data['plus'][1])-F(data['minus'][1]))/
                 (2*F(data['q0'])-F(data['plus'][0])-F(data['minus'][0]))==S[1][1]/S[0][0],'five readings')
            n+=1
    print(n,'ten-interval and five-reading reconstructions, including nonzero shift.')
    H=diag([-1,1,1,1])
    for x,y in product(range(-2,3),repeat=2):
        v=[[F(0),F(y),F(x),F(0)]]
        G=add(H,mm(tr(v),v))
        need(q(inv(G),v[0])==F(x*x+y*y,1+x*x+y*y),'r19 phase example')
    for a in [F(1,2),F(1,3)]:
        v=[[a,0,0,0]]
        G=add(H,mm(tr(v),v))
        need(-1/q(inv(G),v[0])==1/a**2-1,'phase lapse')
        need(-G[0][0]==1-a*a,'marked lapse')
    for bad in [{},read(diag([-1,1,1,1]),F(2)),read(diag([-2,-1,1,1]),F(1,8))]:
        try:recover(bad)
        except ValueError:continue
        raise AssertionError('invalid input accepted')
    print('25 off-shell phase checks, two lapse examples and three rejections.')
    print('PASS. ER91 finite controls. No independently supplied physical geometry inferred.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--case',type=Path)
    g.add_argument('--example',action='store_true')
    p.add_argument('--cone',action='store_true',help='Only emit the ER90 cone input')
    a=p.parse_args()
    if a.cone and not a.case:p.error('--cone requires --case')
    if a.example:
        print(json.dumps(read(diag([-1,1,1,1]),F(1,4)),indent=2))
    elif a.case:
        try:
            result=report(recover(json.loads(a.case.read_bytes())))
            print(json.dumps({'cone':result['inverse']} if a.cone else result,indent=2))
        except (ValueError,ZeroDivisionError) as exc:p.error(str(exc))
    else:tests()
