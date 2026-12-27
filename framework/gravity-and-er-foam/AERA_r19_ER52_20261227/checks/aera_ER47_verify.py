#!/usr/bin/env python3
"""aera ER47 | exact algebra checks. Python >=3.10, no packages needed.

python aera_ER47_verify.py
python aera_ER47_verify.py --lags example.json
python aera_ER47_verify.py --slope example.json

The two input modes test one bead, with the three anchors in order 0,2,4.
Use JSON integers or rational strings. Each matrix is 3 by 3.
  --lags:  {"K1": ..., "K2": ...}    anchor blocks of lag 1 and lag 2.
  --slope: {"K": ..., "M": ...}      hidden branch static stiffness K,
              after removing shell edges, and M = minus the derivative
              of the complete surface stiffness on anchors MINUS identity.
Thus M=T^T T. In both modes only rational, strictly positive radial and
core edge coefficients are accepted. For non-rational inputs or noise
these exact checks are inapplicable. The script does not validate physical
identifications, units, calibrations, gauge choices or empirical data.
Topology from xApologies/MK-ULTRA at 6acaca5811352b8b0cde277e6c9e309421794ed2,
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
ER46 layout with four diagnostic contacts. Coefficients in the modal
calculation include GraphSpeed squared. All numerical cases are controls.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import combinations
import argparse
import json

EDGES=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
ANCHORS=(0,2,4)
CORE=(9,10,11)

def require(ok,reason):
    if not ok:
        raise ValueError(reason)

def rootsq(x):
    x=F(x)
    require(x>=0,'negative radicand')
    y=F(isqrt(x.numerator),isqrt(x.denominator))
    require(y*y==x,'exact rational square root required')
    return y

def diag(v):
    return [[F(t) if i==j else F(0) for j in range(len(v))] for i,t in enumerate(v)]

def eye(n): return diag([1]*n)
def tr(A): return list(map(list,zip(*A)))
def dot(v,w): return sum(x*y for x,y in zip(v,w))
def mv(A,v): return [dot(row,v) for row in A]
def mul(A,B):
    t=tr(B)
    return [[dot(a,b) for b in t] for a in A]
def diff(A,B): return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(k,A): return [[k*x for x in row] for row in A]
def inner(A,B): return sum(dot(a,b) for a,b in zip(A,B))
def block(A,rows,cols): return [[A[i][j] for j in cols] for i in rows]
def minus(v,w): return [x-y for x,y in zip(v,w)]

def reduce_rows(A):
    Z=[[F(x) for x in row] for row in A]
    i=0
    for j in range(len(Z[0])):
        p=next((k for k in range(i,len(Z)) if Z[k][j]),None)
        if p is None:
            continue
        Z[p],Z[i]=Z[i],Z[p]
        Z[i]=[v/Z[i][j] for v in Z[i]]
        for k in range(len(Z)):
            if k!=i and Z[k][j]:
                Z[k]=minus(Z[k],[Z[k][j]*v for v in Z[i]])
        i+=1
        if i==len(Z): break
    return Z,i

def inv(A):
    n=len(A)
    R,_=reduce_rows([a+b for a,b in zip(A,eye(n))])
    require([row[:n] for row in R]==eye(n),'singular')
    return [row[n:] for row in R]

def lap(n,edges,w):
    L=diag([0]*n)
    for (i,j),v in zip(edges,w):
        L[i][i]+=v
        L[j][j]+=v
        L[i][j]-=v
        L[j][i]-=v
    return L

def validate(G,A):
    require(G==diag([G[i][i] for i in range(3)]) and
            all(G[i][i]>0 for i in range(3)),'positive diagonal spokes required')
    C=diff(A,G)
    require(C==tr(C) and mv(C,[1]*3)==[0]*3 and
            all(C[i][j]<0 for i,j in combinations(range(3),2)),'invalid core triangle')
    return G,A

def data(G,A):
    T=mul(inv(A),G)
    K=mul(G,diff(eye(3),T))
    M=mul(tr(T),T)
    K1=mul(G,G)
    K2=mul(G,mul(diff(scale(2,eye(3)),A),G))
    return T,K,M,K1,K2

def lags(K1,K2):
    G=diag([rootsq(K1[i][i]) for i in range(3)])
    require(mul(G,G)==K1,'lag 1 must be diagonal')
    R=inv(G)
    A=diff(scale(2,eye(3)),mul(R,mul(K2,R)))
    return validate(G,A)

def slope(K,M):
    one=[1]*3
    require(K==tr(K) and M==tr(M) and mv(K,one)==[0]*3,'incompatible matrices')
    # The row sum of M determines the spoke resistances up to a common shift.
    v=minus(one,mv(M,one))
    r0=mv(inv([K[0],K[1],one]),[v[0],v[1],0])
    require(mv(K,r0)==v,'inconsistent row sums')
    T0=diff(eye(3),mul(diag(r0),K))
    a,b=inner(T0,K),inner(K,K)
    m=sum(M[i][i] for i in range(3))
    c0=inner(T0,T0)-m
    h=(a-rootsq(a*a-b*c0))/b
    G=inv(diag([x+h for x in r0]))
    T=diff(T0,scale(h,K))
    A=mul(G,inv(T))
    validate(G,A)
    require(data(G,A)[1:3]==(K,M),'incompatible slope and static matrices')
    return G,A

def setup(w):
    L=lap(12,EDGES,w)
    A=block(L,CORE,CORE)
    G=scale(-1,block(L,CORE,ANCHORS))
    validate(G,A)
    T,K,M,k1,k2=data(G,A)
    require(lags(k1,k2)==slope(K,M)==(G,A),'two reconstructions')
    P=block(L,range(9),range(9))
    E=block(L,range(9),CORE)
    S=diff(P,mul(E,mul(inv(A),tr(E))))
    ring=lap(9,EDGES[:9],w[:9])
    require(block(diff(S,ring),ANCHORS,ANCHORS)==K,'static extraction')
    # Independently construct the first two lag kernels and a shell trajectory.
    B=diff(scale(2,eye(12)),L)
    R=block(B,range(9),CORE)
    require(block(mul(R,tr(R)),ANCHORS,ANCHORS)==k1,'first lag')
    require(block(mul(R,mul(block(B,CORE,CORE),tr(R))),ANCHORS,ANCHORS)==k2,'second lag')
    for z in eye(12):
        prev=list(range(12))
        nxt=minus(mv(B,z),prev)
        rhs=minus([a+b for a,b in zip(nxt[:9],prev[:9])],mv(block(B,range(9),range(9)),z[:9]))
        require(mv(inv(G),[rhs[i] for i in ANCHORS])==z[9:],'three shell samples')
    return L,S,T,K,M,k1,k2

def static_map(L,side):
    grounded=inv([r[:-1] for r in L[:-1]])
    grounded=[r+[0] for r in grounded]+[[0]*12]
    H=block(grounded,CORE,[0,2,4,side])
    # Subtract the first column so each excitation has zero net injection.
    return [[z-row[0] for z in row] for row in (minus(x,H[0]) for x in H[1:])]

def rank_ports(L,P):
    H=[eye(12)[p] for p in P]
    stack=[]
    for _ in range(12):
        stack+=H
        H=mul(H,L)
    return reduce_rows(stack)[1]

def graph_checks():
    unit=[F(1)]*15
    other=unit[:9]+[F(3,2)]*3+[F(1,2)]*3
    bad=list(map(F,[1,1,'4/5','1/5',2,'1/3',3,6,4,'4/3','4/3','1/2',1,1,1]))
    a,b,d=map(setup,(unit,other,bad))
    require(a[1]==b[1] and a[2]!=b[2] and all(a[i]!=b[i] for i in (4,5,6)),'static ambiguity')
    x=[-1,1,0,0]
    for side in (1,3):
        U,V=static_map(a[0],side),static_map(b[0],side)
        require(V==scale(2,U),'doubled core reading')
        require(mv(U,x)==[F(32,132),F(20,132)],'ER46 return')
    print('Identical 9-port static matrices. Core differences doubled. Slope and lag tests separate.')
    print('Exact lag and slope inversions on three interiors. 36 basis-state reconstructions passed.')
    v=[0,0,0,-10,0,-1,-4,-3,-2,6,6,8]
    require(mv(d[0],v)==v and all(v[k]==0 for k in (0,1,2,4)) and v[11]-v[9]==2,'invisible eigenvector')
    for j in (1,3):
        P=[0,2,4,j]
        require(rank_ports(a[0],P)==12 and rank_ports(d[0],P+[5])==12,'port rank')
    require(rank_ports(d[0],[0,1,2,4])==11,'exceptional port rank')
    print('Contact observation rank falls from 12 to 11. Adding shell site 5 gives 12.')
    # Unit modal weights here are algebraic controls, not stability claims.
    contacts=[(12,0),(14,2),(16,4),(15,1)]
    edges=EDGES+[(i+12,j+12) for i,j in EDGES]+contacts
    w=[F(1,8)]*34
    D=lap(24,edges,w)
    B=diff(scale(2,eye(24)),D)
    Inc=[[int(i==u)-int(i==v) for u,v in edges] for i in range(24)]
    require(reduce_rows(Inc)[1]==23 and reduce_rows(Inc[:12])[1]==12,'whole incidence rank')
    require(reduce_rows(block(Inc,range(12),range(15)))[1]==11,'bead rank')
    for first in eye(24):
        prev=[0]*24
        z=first[:]
        js=[0]*34
        acc=[0]*24
        for _ in range(5):
            nxt=minus(mv(B,z),prev)
            js=[t+k*(z[u]-z[v]) for t,k,(u,v) in zip(js,w,edges)]
            acc=[t+x for t,x in zip(acc,z)]
            prev,z=z,nxt
        dv=minus(minus(z,prev),first)
        require(minus([0]*24,mv(Inc,js))==dv,'modal conservation')
        require(mv(D,acc)==mv(Inc,js),'summed recurrence')
        for side,sites in enumerate(([0,2,4,1],[0,2,4,3])):
            load=[-r for r in dv[12*side:12*side+12]]
            for p,v in zip(sites,js[-4:]):
                load[p]+=(-1)**side*v
            require(mv(lap(12,EDGES,w[:15]),acc[12*side:12*side+12])==load,'modal cut')
    # Each balanced contact basis vector extends to a divergence-free full flow.
    for x in eye(3):
        t=[-1]+x
        v=mv(block(Inc,range(24),range(30,34)),t)
        f=[]
        for i in (0,12):
            z=mv(inv([r[:-1] for r in a[0][:-1]]),[-q for q in v[i:i+11]])+[0]
            f.extend([z[u]-z[b] for u,b in EDGES])
        require(mv(Inc,f+t)==[0]*24,'circulation extension')
    print('24 five-step trajectories passed. Three independent closed contact currents verified.')
    print('PASS | conditional network algebra only. No physical S3 input assumed.')

def readmat(r):
    require(type(r)==list and len(r)==3 and all(type(x)==list and len(x)==3 for x in r),'3 by 3 required')
    require(all(type(x) in (int,str) for row in r for x in row),'integer or rational string required')
    return [[F(x) for x in row] for row in r]

def main():
    p=argparse.ArgumentParser(description='ER47 exact verifier. See file header for input format.')
    g=p.add_mutually_exclusive_group()
    g.add_argument('--lags',metavar='FILE')
    g.add_argument('--slope',metavar='FILE')
    a=p.parse_args()
    if not (a.lags or a.slope):
        graph_checks()
        return
    try:
        with open(a.lags or a.slope,encoding='utf-8') as f: obj=json.load(f)
        alg,keys=(lags,['K1','K2']) if a.lags else (slope,['K','M'])
        G,A=alg(*[readmat(obj[k]) for k in keys])
        for label,U in [('radial',G),('interior block',A),('anchor to core',data(G,A)[0])]:
            print(label,[[str(e) for e in r] for r in U])
    except (OSError,ValueError,KeyError,TypeError,ZeroDivisionError) as exc:
        p.error(str(exc))

if __name__=='__main__': main()
