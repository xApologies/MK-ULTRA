#!/usr/bin/env python3
"""aera ER93. Python 3.10+, standard library, exact arithmetic.

No arguments: run all checks. --example: emit a synthetic 24-site case.
--case FILE: read JSON {"closed": [11,12,22], "open15": [11,12,22]}
with actual entries replacing the indices. These are absolute ER blocks
obtained by subtracting the non-ER terms from S, in common units.
Use integers or quoted fractions. --gap D1 D2: check a nonzero contact
1-minus-0 contrast over marks 1 and 2, under the two pure hypotheses.
--contacts FILE: use {"tip":15, "readings":[[-1,-1],[1,0],[0,1],[0,0]]}
for a calibrated 4 by 2 row test. Tip is 15 or 13. Optional key "offset"
supplies an independently known potential offset pair. Without it every
potential row must have the same residual. T denotes transfer and P drive.
This tool tests algebra only. It cannot establish a physical channel map,
a common lift, identifiability of a field, or admission of a state.

The bead edges and marks are those of ER42 and ER90. No wave data enter.
O is closed, X adds 1--15, Y adds 1--13. The prediction is Y minus X.
"""
import argparse
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json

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

ring=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
base=ring+[(i+12,j+12) for i,j in ring]+[(12,0),(14,2),(16,4)]
W={k:adjacency(24,base+([(k,1)] if k else [])) for k in (0,15,13)}
L=lap(adjacency(12,ring))
R0=[ [F(0)]*12 ]+[[F(0)]+row for row in solve([row[1:] for row in L[1:]],eye(11))]
H=[[-F(1)]*3]+eye(3)
T=[r[:2] for r in H]
G=mm(tr(H),H)
D=[[0,1,-2,1],[1,0,1,-2],[-2,1,0,1],[1,-2,1,0]]

def response(tip):
    Z=G
    for ports in ([2,4,1],[2,4,tip-12]):
        Z=add(Z,[[R0[i][j] for j in ports] for i in ports])
    return Z

def full_network(tip):
    # Independent nodal solution. Hold site 0 at zero. Impose conservation
    # at the other 23 sites. Unknown additive drives on all nonreturn
    # contacts enforce their prescribed signed currents. The return drive is 0.
    ports=[(14,2),(16,4)]+([(tip,1)] if tip else [])
    n=len(ports)
    C=[[F((i==b)-(i==a)) for b,a in ports] for i in range(24)]
    A=[r[1:]+c for r,c in zip(lap(W[tip])[1:],C[1:])]
    A += [r[1:]+u for r,u in zip(tr(C),eye(n))]
    sol=solve(A,zeros(23,n)+eye(n))
    U=zeros(1,n)+sol[:23]
    drives=sol[23:]
    require(add(mm(lap(W[tip]),U),mm(C,drives))==zeros(24,n),'nodal balance')
    require(U[12]==[-F(1)]*n,'reference current')
    require(add(mm(tr(C),U),drives)==eye(n),'imposed contact currents')
    return drives,U

def classify(d1,d2):
    x,y=map(rat,(d1,d2))
    if x==0 and y==0: return 'zero contrast, neither calibrated prediction'
    if x==2*y: return 'transfer ratio'
    if 73*x==130*y: return 'potential ratio'
    return 'neither pure ratio'

def classify_rows(data):
    require(type(data) is dict and set(data) in ({"tip","readings"},{"tip","readings","offset"}),
            'supply tip, readings and optionally offset')
    tip=data['tip']
    require(type(tip) is int and tip in (15,13),'tip must be 15 or 13')
    def two(row):
        require(type(row) is list and len(row)==2,'need two entries per row')
        return list(map(rat,row))
    obs=data['readings']
    require(type(obs) is list and len(obs)==4,'need four rows')
    obs=list(map(two,obs))
    known=two(data['offset']) if 'offset' in data else None
    P=zeros(1,2)+[r[:2] for r in response(tip)]
    shifts=add(obs,P,-1)
    candidates=[]
    for types in product('TP',repeat=4):
        shift=known
        for i,t in enumerate(types):
            if t=='T' and obs[i]!=T[i]:
                break
            if t=='P':
                if shift is None:
                    shift=shifts[i]
                elif shift!=shifts[i]:
                    break
        else:
            candidates.append(''.join(types))
    return {'compatible_assignments':candidates,'order':[0,1,2,3],
            'scope':'calibrated row equalities only, before the metric offset test'}

def invariant_masks(P):
    # A 1 in the mask selects an ungrounded potential slot. For each
    # assignment test the three nonconstant coefficients of the mixed entry.
    good=[]
    for mask in product((0,1),repeat=4):
        U=[p if m else t for m,p,t in zip(mask,P,T)]
        linear=mm([list(mask)],mm(D,U))[0]
        ok=(quad(D,mask)==0 and linear==[0,0])
        # A bilinear shift polynomial is fixed by its four corner values.
        def mixed(q):
            return pair(D,add(U,outer(mask,q)))[0][1]
        require(ok==(len({mixed(q) for q in product((0,1),repeat=2)})==1),'mask polynomial')
        if ok:
            good.append(''.join(map(str,mask)))
    return good

# Static site readings with contact-0 drive zero. The unknown common
# shift is one linear functional on the two marks, shared by O, X and Y.
A=[[row[j]+F(1,2) for j in (2,4)] for row in R0]
V=A+scale(-1,A)
a=V[1]
b=[x-y for x,y in zip(V[13],V[15])]
m=[2,-1]
rho=F(34,33)
R=pair(W[0],V)
K=add(pair(W[13],V),R,-rho)
f=quad(K,m)

def project(tip,q,gain):
    return scale(gain,pair(W[tip],add(V,[q]*24)))

def recover(C0,C15):
    # Predict C13 without reading it, then require an exact representation
    # of both input blocks. Works at either gain sign and handles zero.
    M=add(C15,C0,-rho)
    gain=quad(M,m)/f
    C13=add(scale(rho,C0),K,gain)
    delta=add(C13,C15,-1)
    h=delta[0][1]
    require(h==F(60893,71511)*quad(M,m)-M[0][1],'two-scalar identity')
    if gain==0:
        require(C0==C15==zeros(2,2),'zero gain is incompatible with these ER blocks')
        return gain,None,C13,h
    q=[delta[i][i]/(2*gain*b[i])-a[i] for i in range(2)]
    require(project(0,q,gain)==C0 and project(15,q,gain)==C15,
            'incompatible blocks for the fixed 24-site potential hypothesis')
    require(project(13,q,gain)==C13,'predicted switch')
    return gain,q,C13,h

def evaluate(data):
    require(type(data) is dict and set(data)=={'closed','open15'},'expected closed and open15')
    C0,C15=map(block,(data['closed'],data['open15']))
    gain,q,C13,h=recover(C0,C15)
    return {'scope':'conditional fixed 24-site potential model, Y minus X',
            'effective_gain':str(gain),'offset':None if q is None else list(map(str,q)),
            'predicted_open13':vec(C13),'h':str(h)}

def tests():
    require(pair(D,T)==[[-2,2],[2,4]],'transfer coefficient')
    require(all(sum(r)==0 for r in D),'fixed totals')
    check_z={15:[[130,73,75],[73,146,73],[75,73,135]],
             13:[[130,73,65],[73,146,53],[65,53,115]]}
    check_k={15:[[-9070,10658],[10658,21316]],13:[[-5330,14398],[14398,21316]]}
    for tip in (15,13,0):
        z,U=full_network(tip)
        require([r[:2] for r in U]==add(V,[[-F(1,2)]*2]*24),'common potential shape')
        require(scale(33,z)==[r[:len(z)] for r in check_z[15 if not tip else tip][:len(z)]],
                'independent direct network')
        if not tip:
            continue
        Z=response(tip)
        require(Z==z,'grounded reduction vs full network')
        P=zeros(1,2)+[r[:2] for r in Z]
        require(classify(*P[1])=='potential ratio' and classify(2,1)=='transfer ratio','ratios')
        require(P[1][0]-2*P[1][1]==-F(16,33),'signed contrast')
        require(P[3][0]-P[2][0]==F(2 if tip==15 else -8,33),'idle contact diagnostic')
        require(T[3][0]-T[2][0]==0,'idle transfers')
        for flags in product('TP',repeat=4):
            cc=[F(0),F(0)]
            obs=[x if t=='T' else y for x,y,t in zip(T,P,flags)]
            known=classify_rows(dict(tip=tip,readings=obs,offset=cc))
            require(known['compatible_assignments']==[''.join(flags)],'known offset')
            implied=classify_rows(dict(tip=tip,readings=obs))
            require(''.join(flags) in implied['compatible_assignments'],'unspecified offset')
        require(len(classify_rows(dict(tip=tip,readings=T))['compatible_assignments'])==5,
                'single potential slot can mimic direct transfer')
        require(invariant_masks(P)==['0000','1111'],'gauge classification')
        require(scale(1089,pair(D,P))==check_k[tip],'potential coefficient')
        dual=mm(H,solve(Z,tr(H)))
        require(all(dual[i][j]<0 for i in range(4) for j in range(4) if i!=j),'dual signs')
        require(dual[0][0]=={15:F(7155,20513),13:F(235,601)}[tip],'degree test')
        require((dual[0][0]==dual[2][2])==(tip==15),'reflection check')
        print('Tip',tip,'| 33 Z =',[[int(v) for v in r] for r in scale(33,Z)])
    require([sum(map(sum,W[k])) for k in (0,15,13)]==[66,68,68],'degree sums')
    require(a==[F(65,66),F(53,66)] and b==[F(10,33),F(20,33)] and dot(b,m)==0,'site differences')
    require(R[0][0]==F(115043,2178) and det(R)==F(740810,9801),'positive reference')
    require(f==-F(394,99) and K[0][1]==-F(121786,35937),'projection coefficients')
    for tip,target in ((0,[0,0]),(15,[-x for x in b]),(13,[0,0])):
        require(mm([[F(1)]*24],mm(W[tip],V))[0]==target,'offset moment')
    q0=[-x for x in a]
    q1=[x+y/34 for x,y in zip(a,b)]
    require(project(15,q0,1)==project(15,q1,1),'same open reference')
    require(project(0,q0,1)==project(0,a,1),'same closed reference')
    for q,expected in [(q0,0),(q1,F(31310,18513)),(a,F(610,363)),([0,0],F(305,363))]:
        require(recover(project(0,q,1),project(15,q,1))[3]==expected,'reference ambiguity')
    def opening(q):
        return add(project(15,q,1),project(0,q,1),-1)
    require(opening([0,0])==opening(b),'relative reference ambiguity')
    require(recover(project(0,b,1),project(15,b,1))[3]==F(1315,1089),'alternative mixed metric')
    passed=0
    rejected=0
    for i,j,gain in product(range(-3,4),range(-3,4),(F(1),F(-2,3),F(5,9),F(0))):
        q=[F(i,4),F(j,5)]
        C0,C15,C13=[project(k,q,gain) for k in (0,15,13)]
        delta=add(C13,C15,-1)
        recovered,offset,pred,h=recover(C0,C15)
        require(recovered==gain and pred==C13 and (offset==q or not gain),'blind recovery')
        require(h==delta[0][0]+delta[1][1]/4,'diagonal change identity')
        require(add(C0,R,-gain)==scale(66*gain,outer(q,q)),'closed rank one')
        # Alter one reference entry, preserving m^T M m via matched change
        # of the other input. Delta and the recovered offset must stay fixed.
        bump=[[F(1),F(0)],[F(0),F(0)]]
        try:
            recover(add(C0,bump),add(C15,bump,rho))
        except ValueError as exc:
            require('incompatible' in str(exc),'unexpected rejection reason')
            rejected+=1
        else:
            raise AssertionError('accepted a corrupted pair')
        passed+=1
    require(classify(0,0).startswith('zero') and classify(1,1).startswith('neither'),'out of class')
    print('PASS | 3 nodal solves, 2 independent bead reductions, 32 mask tests')
    print('PASS | 32 known-offset and 32 unspecified-offset tests of individual channel roles')
    print('PASS | pure fixed-reading contractions, reference ambiguities and offset cancellation')
    print('PASS |',passed,'withheld 13 predictions and',rejected,'inconsistent pairs rejected')
    print('No physical lift or channel assignment is certified by these checks.')

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    group=p.add_mutually_exclusive_group()
    group.add_argument('--case',type=Path)
    group.add_argument('--contacts',type=Path)
    group.add_argument('--example',action='store_true')
    group.add_argument('--gap',nargs=2,metavar=('D1','D2'))
    args=p.parse_args()
    try:
        if args.example:
            d={k:vec(project(j,[F(0),F(0)],1)) for k,j in [('closed',0),('open15',15)]}
            print(json.dumps(d,indent=2))
        elif args.case:
            print(json.dumps(evaluate(json.loads(args.case.read_text(encoding='utf-8'))),indent=2))
        elif args.contacts:
            print(json.dumps(classify_rows(json.loads(args.contacts.read_text(encoding='utf-8'))),indent=2))
        elif args.gap:
            print(classify(*args.gap))
        else:
            tests()
    except (OSError,ValueError,ZeroDivisionError) as exc:
        p.error(str(exc))
if __name__=='__main__':
    main()
