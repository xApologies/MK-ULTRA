#!/usr/bin/env python3
"""aera ER90. Exact rational diagnostics for the two prescribed histories.
Python 3.10+ standard library. Run without arguments for the test suite.
--example repeat|alternate|neither|mixed produces synthetic regression data.
--case PATH reads a symmetric 4 by 4 pulled-back inverse metric, in the order
(step phase, return phase 1, return phase 2, return phase 3), signature -+++,
with a timelike time covector and positive spatial block. Use JSON integers
or quoted rational numbers. Optional step_squared is independently known
GraphSpeed squared. Leaving it out returns a necessary value, never a fit or
a physical admission. This program tests only the leading scalar cone.
"""
import argparse, json, itertools as it
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

def check(ok, why):
    if not ok:
        raise ValueError(why)

def rat(q):
    check(type(q) in (int, str, F), 'Use integers or quoted fractions.')
    return F(q)

def zeros(n,m):
    return [[F(0)]*m for i in range(n)]
def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]
def dot(u,v):
    return sum(a*b for a,b in zip(u,v,strict=True))
def tr(A):
    return [list(t) for t in zip(*A,strict=True)]
def mm(A,B):
    return [[dot(row,c) for c in tr(B)] for row in A]
def scale(s,A):
    return [[s*x for x in row] for row in A]
def add(A,B):
    return [[x+y for x,y in zip(a,b,strict=True)] for a,b in zip(A,B,strict=True)]
def sub(A,B):
    return add(A,scale(-1,B))
def quad(A,u):
    return dot(u,[dot(row,u) for row in A])
def solve(A,B):
    # Exact elimination on several right sides at once.
    n=len(A)
    m=[a[:]+b[:] for a,b in zip(A,B,strict=True)]
    for j in range(n):
        k=next((i for i in range(j,n) if m[i][j]),None)
        check(k is not None,'Singular linear system')
        m[j],m[k]=m[k],m[j]
        v=m[j][j]
        m[j][j:]=[x/v for x in m[j][j:]]
        for i in range(n):
            if i==j or not m[i][j]:continue
            v=m[i][j]
            m[i][j:]=[a-v*b for a,b in zip(m[i][j:],m[j][j:],strict=True)]
    return [row[n:] for row in m]
def rank(A):
    M=[r[:] for r in A]
    k=0
    for j in range(len(M[0])):
        i=next((i for i in range(k,len(M)) if M[i][j]),None)
        if i is None:continue
        M[k],M[i]=M[i],M[k]
        for i in range(k+1,len(M)):
            r=M[i][j]/M[k][j]
            M[i]=[a-r*b for a,b in zip(M[i],M[k])]
        k+=1
    return k
def pd(A):
    if A!=tr(A):return False
    while A:
        a=A[0][0]
        if a<=0:return False
        A=[[x-y[0]*z/a for x,z in zip(y[1:],A[0][1:])] for y in A[1:]]
    return True

sites=range(24)
tips={'repeat':(15,15),'alternate':(15,13)}
w=(17,0,7)
unit=eye(3)
ring=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
closed=[(i+b,j+b) for b in (0,12) for i,j in ring]+[(12,0),(14,2),(16,4)]
def step(tip):
    edges=closed+([(tip,1)] if tip else [])
    B=[[F(j==k)-F(i==k) for k in sites] for i,j in edges]
    U=zeros(len(edges),3)
    U[31]=unit[0]
    U[32]=unit[1]
    if tip:U[33]=unit[2]
    return B,U
def ground(L,Y):
    X=zeros(1,len(Y[0]))+solve([row[1:] for row in L[1:]],Y[1:])
    check(mm(L,X)==Y,'Ungrounded row balance')
    return X

B,U=step(None)
L=mm(tr(B),B)
phi=ground(L,scale(-1,mm(tr(B),U)))
drops=add(U,mm(B,phi))
K0=mm(tr(drops),drops)
contacts=[step(j)[0][-1] for j in (15,13)]
D=add(mm(contacts,phi),[unit[2],unit[2]])
R0=mm(contacts,ground(L,tr(contacts)))

def valid(t):
    return t>0 and 2-8*t>0 and (2-8*t)**2>2

@lru_cache(None)
def response(t):
    check(valid(t),'Outside the stated sufficient stability interval')
    def contraction(k):
        return mm(contacts,solve(sub(L,scale(k/t,eye(24))),tr(contacts)))
    R2,R4=contraction(2),contraction(4)
    ans={}
    for name,ix in [('repeat',(0,0)),('alternate',(0,1))]:
        E=[D[i] for i in ix]
        R=[[(R0[x][y]+(2 if i==j else -2)*R2[x][y]+R4[x][y])/4
           for j,y in enumerate(ix)] for i,x in enumerate(ix)]
        T=add(eye(2),R)
        check(pd(T),'Contact form')
        ans[name]=add(K0,scale(F(1,4),mm(tr(E),solve(T,E))))
    return ans

def direct(t,name):
    # Independent 96-variable assembly, grounded once. No contact reduction.
    A=zeros(96,96)
    src=zeros(96,3)
    direct_cost=zeros(3,3)
    x,y=tips[name]
    for m,j in enumerate((x,None,y,None)):
        b,u=step(j)
        lap=mm(tr(b),b)
        g=mm(tr(b),u)
        direct_cost=add(direct_cost,mm(tr(u),u))
        for i in sites:
            row=m*24+i
            src[row]=g[i]
            A[row][24*m:24*m+24]=lap[i]
            A[row][row]-=2/t
            for delta in [-1,1]:
                A[row][24*((m+delta)%4)+i]+=1/t
    opt=ground(A,scale(-1,src))
    return scale(F(1,4),add(direct_cost,mm(tr(src),opt)))

def loops():
    routes=[[14,2,1,0,12,13,14],[16,4,11,9,0,12,21,23,16],[15,1,0,12,13,14,15]]
    n=0
    for name,(x,y) in tips.items():
        for j,v in enumerate(routes):
            for sign in (1,-1):
                seq=v if sign==1 else [v[1],v[0]]+list(reversed(v[1:-1]))
                check(seq[0]==seq[-1] and len(seq) in (7,9),'loop length')
                gain=[0]*3
                for m,(a,b) in enumerate(zip(seq,seq[1:])):
                    tip=(x,None,y,None)[m%4]
                    edges=closed+([(tip,1)] if tip else [])
                    u=step(tip)[1]
                    check((a,b) in edges or (b,a) in edges,'path')
                    delta=u[edges.index((a,b))] if (a,b) in edges else [-s for s in u[edges.index((b,a))]]
                    gain=[p+q for p,q in zip(gain,delta)]
                check(gain==[sign*z for z in unit[j]],'winding')
                n+=1
    for j in (15,13,None):
        b,_=step(j)
        check(max(map(sum,zip(*[list(map(abs,row)) for row in b])))<=4,'degree')
    check(rank(L)==23 and F(3,2)**2>2 and (2-F(8*2,27))**2<2,'bounds')
    return n

def diagnose(obj):
    check(isinstance(obj,dict) and set(obj) in ({'cone'},{'cone','step_squared'}),'Input schema')
    matrix=obj['cone']
    check(isinstance(matrix,list) and len(matrix)==4 and
          all(isinstance(r,list) and len(r)==4 for r in matrix),'Expected a 4x4 array')
    M=[list(map(rat,row)) for row in matrix]
    check(M==tr(M) and M[0][0]<0,'Symmetric with negative time entry required')
    Q=scale(-1/M[0][0],[row[1:] for row in M[1:]])
    check(pd(Q),'Spatial block must be positive definite')
    t=24*quad(Q,w)/102
    target=scale(24/t,Q)
    residual=sub(target,K0)
    report=dict(leading_match='neither',physical_status='unresolved',
                normalization=str(t),residual_rank=rank(residual),
                mixed_term=any(M[0][1:]),in_test_interval=valid(t),
                independent_step='step_squared' in obj,
                residual=[[str(v) for v in row]for row in residual])
    supplied=rat(obj['step_squared']) if 'step_squared' in obj else None
    if report['mixed_term']:
        report['reason']='time-space term is nonzero'
    elif supplied is not None and supplied!=t:
        report['reason']='independent step disagrees with common-direction normalization'
    elif not valid(t):
        report.update(leading_match='outside_test_domain',reason='sufficient interval does not apply')
    else:
        matches=[h for h,K in response(t).items() if K==target]
        check(len(matches)<=1,'inconsistent ranks')
        report['reason']='all six entries tested'
        if matches:report['leading_match']=matches[0]
    return report

def example(name):
    # Synthetic algebra checks only. No measured parameter or calibration.
    t=F(1,32)
    M=zeros(4,4)
    M[0][0]=F(-1)
    K=response(t)[name if name in tips else 'repeat']
    if name=='neither':
        # Same rank and null space as repeat, wrong magnitude.
        K=add(K,sub(K,K0))
    if name=='mixed':M[0][1]=M[1][0]=F(1,32)
    for i,row in enumerate(scale(t/24,K)):
        M[i+1][1:]=row
    return dict(cone=[[str(z)for z in row]for row in M],step_squared=str(t))

def tests():
    check(K0==[[F(6,17),-F(3,17),0],[-F(3,17),F(390,1241),0],[0,0,0]],'closed')
    check(D==[[-F(7,17),-F(5,17),1],[-F(7,17),-F(195,1241),1]],'affine drops')
    check(rank(D)==2 and quad(K0,w)==102 and all(dot(d,w)==0 for d in D),'anchor')
    print('Exact closed form, two contact rows and common direction verified.')
    print(loops(),'signed winding paths, degree and connectivity checks.')
    count=0
    for t in (F(1,128),F(1,32),F(1,14),F(73,1000)):
        for name,K in response(t).items():
            check(K==direct(t,name),'96-site saddle mismatch')
            check(pd(K) and quad(K,w)==102 and rank(sub(K,K0))==(1 if name=='repeat' else 2),'rank')
            check((quad(K,(1,2,1))==F(66,73))==(name=='repeat'),'first probe')
            count+=1
    print(count,'independent exact periodic cell solves agree with the two-contact formula.')
    for name in ('repeat','alternate','neither','mixed'):
        data=example(name)
        expected=name if name in tips else 'neither'
        check(diagnose(data)['leading_match']==expected,'case')
        data.pop('step_squared')
        data['cone']=[[F(v)*37 for v in row] for row in data['cone']]
        check(diagnose(data)['leading_match']==expected,'scale')
    data=example('repeat')
    data['step_squared']='1/33'
    check(diagnose(data)['leading_match']=='neither','independent calibration')
    data.pop('step_squared')
    data['cone'][0][0]='-1/4'
    check(diagnose(data)['leading_match']=='outside_test_domain','domain')
    for bad in ({},{'cone':[[0]*4]*4},{'cone':[[float(1)]*4]*4}):
        try:diagnose(bad)
        except ValueError:continue
        raise AssertionError('bad input accepted')
    print('PASS. ER90 exact finite controls. No physical branch assigned.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    g=ap.add_mutually_exclusive_group()
    g.add_argument('--example',choices=['repeat','alternate','neither','mixed'])
    g.add_argument('--case',type=Path)
    a=ap.parse_args()
    if a.example:print(json.dumps(example(a.example),indent=2))
    elif a.case:print(json.dumps(diagnose(json.loads(a.case.read_bytes())),indent=2))
    else:tests()
