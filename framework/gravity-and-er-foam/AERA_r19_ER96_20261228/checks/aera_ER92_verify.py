#!/usr/bin/env python3
"""aera ER92 | Python 3.10+, standard library, exact arithmetic.
No arguments: reproduce the checks. --example: synthetic input for --case FILE.
A case is a nonempty list of projected local records on the SAME pair of
ordered marks. Use integers or quoted fractions. The two 2x2 matrices are
pullbacks. The two channel rows are Xi^T X_i transposed. The program assumes
the projections are supplied. No graph dynamics, speed, fit or native
admission is inferred. Comparison covers the listed records only.
"""
import argparse
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations_with_replacement as pairs

def require(ok, message):
    if not ok:
        raise ValueError(message)

def num(x):
    require(type(x) in (int, str, F), 'use integers or quoted fractions')
    return F(x)

def vec(v,n):
    require(isinstance(v,list) and len(v)==n,'wrong row length')
    return list(map(num,v))

def mat(m,n):
    require(isinstance(m,list) and len(m)==n,'wrong matrix size')
    a=[vec(row,n) for row in m]
    require(a==tr(a),'matrix must be symmetric')
    return a

def tr(a):
    return list(map(list,zip(*a,strict=True)))

def dot(a,b):
    return sum((x*y for x,y in zip(a,b,strict=True)),F(0))

def mv(a,b):
    return [dot(row,b) for row in a]

def mm(a,b):
    return [mv(tr(b),row) for row in a]

def scale(s,a):
    return [[s*x for x in row] for row in a]

def add(*args):
    return [[sum(values) for values in zip(*rows,strict=True)]
            for rows in zip(*args,strict=True)]

def sub(a,b):
    return add(a,scale(-1,b))

def outer(v):
    return [[x*y for x in v]for y in v]

def pull(rows,a):
    return mm(mm(rows,a),tr(rows))

def quad(v,a):
    return dot(v,mv(a,v))

def ratio(s):
    a,b=s[0]
    c,d=s[1]
    require(b==c and a>0 and a*d>b*b,'return plane is not positive definite')
    return F(d,a)

def evaluate(case):
    fields={'background','chromatic','phase','alpha','AdjGain','channels','W'}
    require(isinstance(case,dict) and set(case)==fields,'wrong case fields')
    w=case['W']
    require(isinstance(w,list) and w,'empty W')
    n=len(w)
    w=mat(w,n)
    require(all(v>=0 for row in w for v in row),'negative weight')
    u=case['channels']
    require(isinstance(u,list) and len(u)==2,'two channel rows required')
    u=[vec(v,n) for v in u]
    b=add(mat(case['background'],2),mat(case['chromatic'],2),
          scale(num(case['alpha']),outer(vec(case['phase'],2))))
    s=add(b,scale(num(case['AdjGain']),pull(u,w)))
    ratio(s)
    return s

def compare(cases):
    require(isinstance(cases,list) and cases,'no supplied records')
    blocks=list(map(evaluate,cases))
    r0=ratio(blocks[0])
    readings=[]
    for s in blocks:
        r=ratio(s)
        readings.append(dict(S=[[str(a) for a in row]for row in s],
                        squared_ratio=str(r),length_ratio='sqrt('+str(r)+')',
                        imbalance=str(2*s[0][1]-s[1][1]),
                        residual_vs_first=str(s[1][1]-r0*s[0][0])))
    return dict(readings=readings,listed_ratios_agree=all(ratio(s)==r0 for s in blocks),
                scope='Supplied marked planes only. No lift, physics or wave certification.')

def solve(rows,y,n):
    # One solution of rows*x=y. Free variables are set to zero.
    a=[list(map(F,r))+[F(z)]for r,z in zip(rows,y,strict=True)]
    require(all(len(v)==n+1 for v in a),'inconsistent row size')
    pivots=[]
    for j in range(n):
        i=len(pivots)
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i]
        a[i]=[v/a[i][j] for v in a[i]]
        for k in range(len(a)):
            if k!=i and a[k][j]:
                a[k]=[v-a[k][j]*q for v,q in zip(a[k],a[i])]
        pivots.append(j)
    if any(not any(row[:-1]) and row[-1] for row in a):return None
    ans=[F(0)]*n
    for i,j in enumerate(pivots):ans[j]=a[i][-1]
    return ans

def certificate(b1,b2,a1,a2,rows,y):
    """Fixed context. S_ii=b_i+a_i dot w. Independent observations rows*w=y.
    Return (r, multipliers) for the affine space or None. Caller must verify
    a nonempty physical domain, S11>0 and admissibility independently."""
    n=len(a1)
    m=len(y)
    require(len(a2)==n and m==len(rows) and all(len(row)==n for row in rows),'shape')
    require(solve(rows,y,n) is not None,'inconsistent observations')
    lhs=[[a1[j]]+[v[j] for v in rows] for j in range(n)]+[[b1]+[-v for v in y]]
    ans=solve(lhs,list(a2)+[b2],m+1)
    if ans is None:return None
    r,lam=ans[0],ans[1:]
    require(b2-r*b1+dot(lam,y)==0,'constant in certificate')
    for i in range(n):
        require(a2[i]-r*a1[i]==dot(lam,[v[i] for v in rows]),'linear part')
    return r,lam

def packed_form(u,v):
    # Coefficients on independent upper triangular entries of W.
    return [u[i]*v[j]+(u[j]*v[i] if i!=j else 0)for i,j in pairs(range(len(u)),2)]

def weights(x,p0,p1,p3,diag=(0,0,0,0)):
    k=F(p3-p1,2)
    y,z,w=x+k,p0-2*x-k,p1-2*x
    a,b,c,d=diag
    require(a==c and min(x,y,z,w,*diag)>=0,'reflected weight domain')
    return [[a,x,z,y],[x,b,x,w],[z,x,c,y],[y,w,y,d]]

Q=[[-1,1,0,0],[-1,0,1,0],[-1,0,0,1]]
D=[[0,1,-2,1],[1,0,1,-2],[-2,1,0,1],[1,-2,1,0]]
def example():
    return [dict(background=[[20,14],[14,28]],chromatic=[[0,0],[0,0]],
                 phase=[0,0],alpha=1,AdjGain=1,channels=Q[:2],
                 W=[[int(z) for z in row]for row in weights(x,5,5,5)]) for x in [1,2]]

def structural_checks():
    # Exact basis for the free change of a four-contact adjacency.
    # Off-diagonal slots in order 01,02,03,12,13,23. Fix all row sums
    # and the reflection. A nonzero null vector and rank 5 give dimension 1.
    edges=[(i,j) for i,j in pairs(range(4),2) if i!=j]
    constraints=[[int(i in edge) for edge in edges] for i in range(4)]
    constraints += [[1,0,0,-1,0,0],[0,0,1,0,0,-1]]
    v=[D[i][j] for i,j in edges]
    require(mv(constraints,v)==[0]*6 and v[0]==1,'D preserves constraints')
    # Exhibit five independent row combinations by proving that the first
    # six coordinate forms are generated after x is fixed.
    augmented=constraints+[[1,0,0,0,0,0]]
    for j in range(6):
        e=[int(i==j) for i in range(6)]
        require(solve(tr(augmented),e,len(augmented)) is not None,'one free direction')
    odd=[-1,0,1,0]
    even=[-1,2,-1,0]
    require(pull([odd,even],D)==[[4,0],[0,-12]],'restricted quadratic form')
    # Verify the reflection + exchange on the original edge set.
    ring=[(i,(i+1)%9)for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    edges=[(i+k,j+k) for k in (0,12) for i,j in ring]+[(12,0),(14,2),(16,4)]
    def flip(i):
        side,j=divmod(i,12)
        return (1-side)*12+((4-j)%9 if j<9 else 20-j)
    flip_edge=lambda e:tuple(map(flip,e))
    require(all(flip(flip(i))==i for i in range(24)),'involution')
    require({frozenset(flip_edge(e))for e in edges}==set(map(frozenset,edges)),'preserved graph')
    require(flip_edge((15,1))==(1,15) and flip_edge((13,1))==(3,15),'optional edges')
    # Coordinates [c0,c1,c2] act by the signed inverse order.
    require([-x for x in reversed([-1,1,0])]==[0,-1,1],'mark exchange')
    print('Reflected graph, exact remaining dimension and restricted form passed.')

def tests():
    structural_checks()
    a,b=map(evaluate,example())
    require(ratio(a)==F(11,9) and ratio(b)==F(13,8),'fixed totals')
    require(sub(b,a)==pull(Q[:2],D)==[[-2,2],[2,4]],'one free variation')
    # Reassemble (2.16) in 4D and use (2.17) at fixed arrays. No reference is counted twice.
    I=[[int(i==j)for j in range(4)]for i in range(4)]
    X=[[0,1,0,0],[0,0,1,0]]
    Xi=[[1,1,1,1]]+Q
    G0=[[-250,0,0,0],[0,20,14,0],[0,14,28,0],[0,0,0,100]]
    n=0
    for x,k,f,h in product([1,2,3],[-1,0,1],[-1,0,1],[-1,0,1]):
        w=weights(x,9,8,8+2*k)
        ref=weights(1,9,8,8+2*k)
        v=[1,f,h,0]
        c=outer([0,h,f,1])
        g=add(G0,c,scale(2,outer(v)),pull(Xi,w))
        gr=add(G0,pull(Xi,ref))
        require(g==add(gr,c,scale(2,outer(v)),pull(Xi,sub(w,ref))),'(2.17)')
        actual=evaluate(dict(background=pull(X,G0),chromatic=pull(X,c),
                       phase=mv(X,v),alpha=2,AdjGain=1,channels=mm(X,Xi),W=w))
        require(actual==pull(X,g),'pullback')
        n+=1
    print(n,'full component and reference reconstructions')
    # Fixed W and relative movement of the covectors. Includes zero first derivative.
    for z in [[1,0,0,0],[0,0,0,1],[1,-1,1,-1]]:
        for t in [F(1,32),-F(1,32)]:
            u=[Q[0],[a+t*b for a,b in zip(Q[1],z)]]
            delta=sub(pull(u,I),pull(Q[:2],I))
            require(delta[0][0]==0 and delta[1][1]==2*t*dot(z,Q[1])+t*t*dot(z,z),'fixed W')
    # GraphObs: different channel settings on one constant matrix.
    v=[[int(i==j) for j in range(5)]for i in range(5)]
    w=[[F(2*int(i==j)+1)for j in range(5)]for i in range(5)]
    ww=[w[i][j] for i,j in pairs(range(5),2)]
    A1,A2=[packed_form(x,x)for x in v[1:3]]
    for s in [-3,-1,0,1,2]:
        R=[[1,0,0,0,s]]+v[1:4]
        rows=[packed_form(R[i],R[j]) for i,j in pairs(range(4),2)]
        y=mv(rows,ww)
        require(y==[pull(R,w)[i][j] for i,j in pairs(range(4),2)],'packed observation')
        require(certificate(4,6,A1,A2,rows,y)[0]==F(9,7),'five channels')
        unseen=packed_form(v[4],v[4])
        require(certificate(4,6,A1,unseen,rows,y) is None,'unseen weight')
    require(certificate(5,10,[0,1],[1,2],[[1,0]],[0])[0]==2,'ratio without magnitudes')
    require(certificate(1,2,[0,1],[1,1],[[1,0]],[0]) is None,'unfixed ratio')
    print('Fixed graph perturbations and 12 observation tests passed')
    # Reflected four-channel family, with and without equal off-diagonal totals.
    count=0
    for p0,p1,p3,d0 in product([7,8,9],[6,8],[6,8],[0,1]):
        for x in [F(1),F(3,2),F(2)]:
            t=F(1,4)
            diag=(d0,1,d0,2)
            w1=weights(x,p0,p1,p3,diag)
            w2=weights(x+t,p0,p1,p3,diag)
            require(sub(w2,w1)==scale(t,D),'reflection')
            require([sum(row)-row[i]for i,row in enumerate(w2)]==[p0,p1,p0,p3],'totals')
            G=[[40,20],[20,40]]
            for gain in [F(-1),F(1),F(2)]:
                S,T=[add(G,scale(gain,pull(Q[:2],w)))for w in (w1,w2)]
                diff=T[0][1]-S[0][1]
                pair=lambda M: (quad([1,1],M)-quad([1,-1],M))/4
                require(pair(T)-pair(S)==diff,'polarization')
                require(ratio(T)==F(S[1][1]+2*diff,S[0][0]-diff),'one mixed reading')
                require(ratio(T)-ratio(S)==2*gain*t*(2+ratio(S))/T[0][0],'slope')
                count+=1
    print(count,'exact reflected comparisons')
    # General localized covectors on the three common contacts.
    count=0
    for a,b in product(range(-3,4),repeat=2):
        u2=[-a,0,a,0]
        d=[-b,2*b,-b,0]
        u1=[F(i+j,2)for i,j in zip(d,u2)]
        require(quad(u2,D)==4*a*a and quad(u1,D)==a*a-3*b*b,'balanced response')
        if a or b:
            for r in (F(1,2),F(3,2),F(7,2)):
                require(quad(u2,D)-r*quad(u1,D)==(4-r)*a*a+3*r*b*b>0,'strict change')
                count+=1
    print(count,'local reflection checks')
    for r in (F(11,10),F(3,2),F(19,10)):
        S=[[1,r/2-1],[r/2-1,1]]
        short=[(i,j) for i,j in product(range(-6,7),repeat=2)
               if (i or j) and quad([i,j],S)<=1]
        require(set(short)=={(-1,0),(0,-1),(1,0),(0,1)},'short vectors')
    for bad in [[],[dict(example()[0],W=[[0,-1],[-1,0]])],
                [dict(example()[0],channels=[[1],[1]])],
                [dict(example()[0],background=[[0,0],[0,0]])]]:
        try: compare(bad)
        except ValueError:continue
        raise ValueError('invalid input accepted')
    print('Lattice checks and four invalid-input rejections passed.')
    print('PASS | algebra only. No physical ratio or propagation selected.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group()
    mode.add_argument('--example',action='store_true')
    mode.add_argument('--case',type=Path)
    a=p.parse_args()
    try:
        if a.example:print(json.dumps(example(),indent=2))
        elif a.case:print(json.dumps(compare(json.loads(a.case.read_bytes())),indent=2))
        else:tests()
    except (ValueError,ZeroDivisionError,TypeError,OSError) as exc:
        p.error(str(exc))
