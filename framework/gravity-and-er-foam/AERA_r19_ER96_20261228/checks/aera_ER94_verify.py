#!/usr/bin/env python3
"""aera ER94. Closed (O) and first-open (X) input only.
Python 3.10+, standard library, exact arithmetic. No switched graph is built.
Run without arguments for exact checks on the stated controls.
--centered L uses the change L in squared length on 2X1+X2, with
a physically established full-graph mean-zero reading and fixed context.
--endpoint L RHO uses the same L with the signed site-15 reading divided by
the signed site-1 minus site-15 reading on that direction. RHO must be nonzero.
--example emits a synthetic uncentered record. --case FILE expects JSON
{"change":[D11,D12,D22],"closed_diagonal":[C_O11,C_O22]}.
D is the opening change S_X-S_O with common non-ER block, or the independently
isolated change C_X-C_O. Inputs must be integers or quoted fractions.
The outputs require the unit ER93 site-potential model with matched marks,
the same channel calibration, common offset and gain throughout. They cannot
establish that these are the physical Time Shell lifts. AdjGain absorbs the
square of any common channel unit. h denotes the ER93 target at fixed B.
"""
import argparse
import json
import sys
import re
from fractions import Fraction as F
from itertools import product
from pathlib import Path

def require(flag, message):
    if not flag:
        raise ValueError(message)

def rat(x):
    require(type(x) in (int, str, F), 'use integers or quoted fractions')
    return F(x)

def tr(A):
    return [list(row) for row in zip(*A, strict=True)]

def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)), F(0))

def mm(A,B):
    cols=tr(B)
    return [[dot(x,y) for y in cols] for x in A]

def add(A,B,k=1):
    return [[a+k*b for a,b in zip(x,y,strict=True)] for x,y in zip(A,B,strict=True)]

def scale(k,A):
    return [[k*a for a in row] for row in A]

def outer(x,y):
    return [[a*b for b in y] for a in x]

def pair(A,U):
    return mm(tr(U),mm(A,U))

def quad(A,v):
    return dot(v,[dot(x,v) for x in A])

def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]

def zeros(n,k):
    return [[F(0)]*k for _ in range(n)]

def solve(A,B):
    n=len(A)
    rows=[list(map(F,x+y)) for x,y in zip(A,B,strict=True)]
    for j in range(n):
        p=next((i for i in range(j,n) if rows[i][j]),None)
        require(p is not None,'singular system')
        rows[p],rows[j]=rows[j],rows[p]
        f=rows[j][j]
        rows[j]=[x/f for x in rows[j]]
        for i in range(n):
            if i==j or not rows[i][j]:
                continue
            f=rows[i][j]
            rows[i]=[x-f*y for x,y in zip(rows[i],rows[j])]
    return [x[n:] for x in rows]

def adjacency(n,edges):
    W=zeros(n,n)
    for i,j in edges:
        W[i][j]+=1
        W[j][i]+=1
    return W

def lap(W):
    L=scale(-1,W)
    for i,row in enumerate(W):
        L[i][i]+=sum(row)
    return L

def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]

def vec(A):
    return [str(A[i][j]) for i,j in [(0,0),(0,1),(1,1)]]

def block(v):
    require(type(v) is list and len(v)==3,'block must be [11,12,22]')
    x,y,z=map(rat,v)
    return [[x,y],[y,z]]

def plus(x,y,k=1):
    return [i+k*j for i,j in zip(x,y,strict=True)]

def times(k,v):
    return [k*x for x in v]

def sym(x,y):
    return add(outer(x,y),outer(y,x))

def sub(A,rows,cols):
    return [[A[i][j] for j in cols] for i in rows]

def total(A):
    return list(map(sum,tr(A)))

def centered(U):
    q=times(F(-1,len(U)),total(U))
    return add(U,[q]*len(U))

ring=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
internal=ring+[(u+12,v+12) for u,v in ring]
contacts=[(12,0),(14,2),(16,4),(15,1)]
ports=[0,2,4,12,14,16,1,15]
sites=list(range(24))
def graph(opened):
    active=contacts[:3+int(opened)]
    W=adjacency(24,internal+active)
    # The nonreference contacts carry extra drives. Their oriented incidence
    # has +1 at the tail and -1 at the head. The drive on contact 0 is zero.
    J=[[F(int(i==tail)-int(i==head)) for tail,head in active[1:]] for i in sites]
    imposed=eye(2)+zeros(int(opened),2)
    return W,lap(W),J,imposed

def full(opened):
    W,L,J,T=graph(opened)
    # Solve all site values and contact drives together. Initially ground
    # one site, then impose the mean on the complete connected graph.
    A=[r[1:]+j for r,j in zip(L[1:],J[1:])]
    A+=[j[1:]+e for j,e in zip(tr(J),eye(len(T)))]
    sol=solve(A,zeros(23,2)+T)
    V=centered(zeros(1,2)+sol[:23])
    P=sol[23:]
    require(add(mm(L,V),mm(J,P))==zeros(24,2),'full balance')
    require(add(mm(tr(J),V),P)==T,'contact transfer')
    require(plus(V[12],V[0],-1)==[-1,-1],'reference contact')
    return V,P

def shell(opened,s):
    # Independent elimination. The chosen boundary must contain all drive
    # endpoints. No source is allowed at an eliminated site in this test.
    W,L,J,T=graph(opened)
    interior=[i for i in sites if i not in s]
    require(all(not any(J[i]) for i in interior),'interior forcing')
    extension=solve(sub(L,interior,interior),scale(-1,sub(L,interior,s)))
    E=zeros(24,len(s))
    for i,row in zip(s+interior,eye(len(s))+extension):
        E[i]=row
    K=pair(L,E)
    M=pair(eye(24),E)
    G=pair(W,E)
    Js=[J[i] for i in s]
    # Solve the reduced system using the zero-mean condition
    # 1_s^T M z = 0. Omit one dependent balance equation.
    A=[k+j for k,j in zip(K[1:],Js[1:])]
    A+=[total(M)+[F(0)]*len(T)]
    A+=[j+e for j,e in zip(tr(Js),eye(len(T)))]
    solution=solve(A,zeros(len(s),2)+T)
    z,P=solution[:len(s)],solution[len(s):]
    require(add(mm(K,z),mm(Js,P))==zeros(len(s),2),'reduced balance')
    require(total(mm(M,z))==[0,0],'weighted centering')
    require(all(sum(row)==1 for row in E),'constant extension')
    require(G==add(pair(add(W,L),E),K,-1),'reduced adjacency')
    return mm(E,z),P,pair(G,z),times(F(-1,len(s)),total(z))

V,drivesO=full(False)
VX,drivesX=full(True)
require(V==VX,'common centered site values')
WO=graph(False)[0]
WX=graph(True)[0]
R=pair(WO,V)
RX=pair(WX,V)
a=V[1]
b=times(-1,plus(V[1],V[15]))
c=times(F(1,2),plus(V[1],V[15],-1))
r=[2,1]
v=[73,-75]
K=add(add(R,outer(c,c),66),outer(b,b),F(33,2))
Pdiag=[[K[i][i],66*b[i]*c[i]] for i in range(2)]
def project(q,gain):
    U=add(V,[q]*24)
    return tuple(scale(gain,pair(W,U)) for W in (WO,WX))

def predict(CO,CX):
    # ER93 equation 13, evaluated using just O and X.
    M=add(CX,CO,-F(34,33))
    return F(60893,71511)*quad(M,[2,-1])-M[0][1]

def endpoint(length_change,rho):
    require(rho!=0,'site-15 reading is zero, use full observations')
    require(rho!=-1 or length_change==0, 'zero site-1 value requires zero opening')
    return F(5,223)*length_change/rho

def mean_zero(length_change):
    gain=-F(726,16043)*length_change
    CO=scale(gain,R)
    CX=scale(gain,RX)
    h=-F(10,263)*length_change
    require(h==predict(CO,CX),'centered projection')
    return gain,[F(0),F(0)] if gain else None,CO,CX,h

def recover(D,diag):
    # Two absolute O entries plus the opening change. Background cross
    # term not needed. Replay checks exact membership of this reduced model.
    require(det(D)<=0,'positive determinant cannot come from one opening')
    y=[diag[i]-33*D[i][i] for i in range(2)]
    if det(D)<0:
        e=quad(D,v)
        require(e!=0,'nonzero determinant with a forbidden null direction')
        gain=-66**2*det(D)/(2*e)
        w=[(y[i]-gain*K[i][i])/(66*b[i]) for i in range(2)]
    else:
        sol=solve(Pdiag,[[x] for x in y])
        gain,k=sol[0][0],sol[1][0]
        w=times(k,c)
    if gain==0:
        require(D==zeros(2,2) and diag==[0,0],'zero gain conflicts with data')
        return gain,None,zeros(2,2),zeros(2,2),F(0)
    q=plus(times(F(1,2),b),times(1/gain,w))
    CO,CX=project(q,gain)
    require(add(CX,CO,-1)==D and [CO[i][i] for i in range(2)]==diag,
            'incompatible closed diagonals and opening change')
    h=gain*F(10,33)*dot(r,plus(a,q))
    require(h==predict(CO,CX),'two reference check')
    return gain,q,CO,CX,h

def record(q,gain):
    CO,CX=project(q,gain)
    return {'change':vec(add(CX,CO,-1)),
            'closed_diagonal':[str(CO[i][i]) for i in range(2)]}

def read_record(data):
    require(type(data) is dict and set(data)=={'change','closed_diagonal'},
            'only change and closed_diagonal are accepted')
    diag=data['closed_diagonal']
    require(type(diag) is list and len(diag)==2,'provide both closed diagonals')
    return recover(block(data['change']),list(map(rat,diag)))

def summary(answer):
    gain,q,CO,CX,h=answer
    return {'scope':'conditional ER93 site model, O and X only',
            'effective_gain':str(gain),'offset':list(map(str,q)) if q is not None else None,
            'closed_11_12_22':vec(CO),'open15_11_12_22':vec(CX),'h':str(h)}

def tests():
    require(scale(33,drivesX)==[[130,73],[73,146],[75,73]],'first-open drives')
    require(drivesO==drivesX[:2],'original contact drives')
    require(plus(drivesX[2],drivesX[1],-1)==[F(2,33),-F(73,33)],'idle gap on mark 1')
    idle_values=[66*V[i][0] for i in (4,16,1,15)]
    require(idle_values==[73,-73,65,-85],'idle site readings')
    require(dot(idle_values,[-1,1,1,-1])==4,'site contrast')
    require(a==[F(65,66),F(53,66)] and b==[F(10,33),F(20,33)] and
            c==[F(75,66),F(73,66)] and dot(c,v)==0,'endpoint data')
    require(scale(2178,R)==[[115043,129887],[129887,149763]],'closed block')
    require(scale(2178,RX)==[[109518,124612],[124612,144834]],'opening block')
    require(det(Pdiag)==F(8621740,3267),'singular decoder')
    for opened,s in [(False,ports[:6]),(False,ports),(True,ports),
                     (False,list(range(9))+list(range(12,21))),
                     (True,list(range(9))+list(range(12,21)))]:
        U,P,C,shift=shell(opened,s)
        require(U==V and P==(drivesX if opened else drivesO),'full and reduced solutions')
        require(C==(RX if opened else R),'shell contraction')
        require(shift==(times(F(1,8),b) if len(s)==8 else [0,0]),'plain boundary mean')
    require(V[12:]+V[:12]==scale(-1,V),'exchange action on O')
    require(quad(add(RX,R,-1),r)==-F(16043,726),'opening scalar')
    require(det(add(RX,R,-1))==-F(1225,9801),'centered determinant')
    require(dot(V[15],r)/dot(plus(V[1],V[15],-1),r)==-F(263,446),'centered endpoint')
    # Interval identity from local timelike readings. The time covector
    # and temporal-spatial cross terms are deliberately unequal.
    def measured(S,d,mix,eps):
        def reading(factor):
            val=d-2*factor*dot(r,mix)-factor**2*quad(S,r)
            require(val>0,'timelike interval')
            return val
        return (2*reading(0)-reading(eps)-reading(-eps))/(2*eps**2)
    for eps in (F(1,20),F(1,40),F(1,50)):
        N=add(eye(2),R)
        A=add(eye(2),RX)
        length=measured(A,5,[2,-1],eps)-measured(N,4,[-1,3],eps)
        require(length==quad(add(RX,R,-1),r),'timelike reconstruction')
    require(predict(R,RX)==F(305,363),'centered ratio')
    # Change nothing except the common offset, with gain fixed.
    def opening(q):
        CO,CX=project(q,F(1))
        return add(CX,CO,-1),predict(CO,CX)
    D0,h0=opening([F(0)]*2)
    Db,hb=opening(b)
    require(D0==Db and hb==F(1315,1089) and hb!=h0,'equal openings, different targets')
    require(opening(times(F(-1),a))[0]==opening(plus(a,b))[0]==zeros(2,2),
            'blind first opening')
    require(opening(times(F(-1),a))[1]==0 and opening(plus(a,b))[1]==F(2230,1089),
            'blind target ambiguity')
    # Cover indefinite, singular and zero openings, both gain signs, and
    # cases in which the scalar shortcut cannot divide by the site value.
    offsets={(F(i,7),F(j,5)) for i,j in product(range(-4,5),repeat=2)}
    offsets.update(tuple(plus(times(F(1,2),b),times(F(i,2),c))) for i in range(-6,7))
    offsets.update([tuple(b),tuple(times(F(1,8),b)),(F(0),F(263,66))])
    counts={'indefinite':0,'rank_one':0,'zero':0,'endpoint':0,'zero_denominator':0}
    for coords,gain in product(sorted(offsets),[F(-3,5),F(1),F(7,3),F(0)]):
        q=list(coords)
        CO,CX=project(q,gain)
        D=add(CX,CO,-1)
        counts['indefinite' if det(D)<0 else 'zero' if D==zeros(2,2) else 'rank_one']+=1
        check=read_record(record(q,gain))
        require(check==(gain,q if gain else None,CO,CX,predict(CO,CX)),'diagonal reconstruction')
        z=dot(r,plus(V[15],q))
        if z:
            rho=z/dot(r,plus(V[1],V[15],-1))
            require(endpoint(quad(D,r),rho)==check[-1],'signed scalar recovery')
            counts['endpoint']+=1
        else:
            require(quad(D,r)==0,'zero denominator opening')
            counts['zero_denominator']+=1
        if not any(q):
            require(mean_zero(quad(D,r))==check,'centered reconstruction')
    require(endpoint(F(0),F(-1))==0,'zero site-1 test')
    rejected=0
    for x,y in [(1,-1),(1,0),(0,0)]:
        try:
            endpoint(F(x),F(y))
        except ValueError:
            rejected+=1
        else:
            raise AssertionError('invalid or indeterminate scalar pair accepted')
    bad=[dict(change=[1,0,1],closed_diagonal=[1,1]),
         dict(change=[1,0,0],closed_diagonal=[1,1]),
         dict(change=[0,0,0],closed_diagonal=[1,-1]),
         dict(change=vec(D0),closed_diagonal=[0,0]),
         dict(change=vec(D0),closed_diagonal=[0,0],extra=[1,2,3])]
    for data in bad:
        try:
            read_record(data)
        except ValueError:
            rejected+=1
        else:
            raise AssertionError('invalid input accepted')
    print('PASS | two complete networks and five independent shell reductions')
    print('PASS | exact currents, idle drives, blocks, centering and offset ambiguity')
    print('PASS |',4*len(offsets),'two-block recoveries',counts)
    print('PASS |',rejected,'invalid or indeterminate inputs rejected')
    print('Conditional only. No switched configuration or wave data used.')

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--example',action='store_true')
    g.add_argument('--case',type=Path)
    g.add_argument('--centered',metavar='L')
    g.add_argument('--endpoint',nargs=2,metavar=('L','RHO'))
    # argparse treats a negative fraction as an option. Strip the added
    # leading space in the rational parser so the original value is retained.
    argv=[' '+x if re.fullmatch(r'-[0-9]+/[0-9]+',x) else x for x in sys.argv[1:]]
    args=p.parse_args(argv)
    try:
        if args.example:
            print(json.dumps(record([F(1,7),-F(2,5)],F(3,2)),indent=2))
        elif args.case:
            print(json.dumps(summary(read_record(json.loads(args.case.read_text(encoding='utf-8')))),indent=2))
        elif args.centered is not None:
            print(json.dumps(summary(mean_zero(rat(args.centered))),indent=2))
        elif args.endpoint:
            print(json.dumps({'scope':'conditional endpoint prediction only',
                              'h':str(endpoint(*map(rat,args.endpoint)))},indent=2))
        else:
            tests()
    except (OSError,ZeroDivisionError,ValueError) as exc:
        p.error(str(exc))

if __name__=='__main__':
    main()
