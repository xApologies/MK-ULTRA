#!/usr/bin/env python3
"""ER71 | Finite algebra and sign bounds for rotation witnesses, Python 3.10+.

No arguments runs exact controls. --example NAME prints a JSON case.
--case FILE checks ONE incoming point, normal e3. Inputs on 12, 13, 23 are
two or three squared displacements of orthonormal internal arrows, already
divided by the respective area squared and taken to the smooth limit.
Use exact integers or quoted rational numbers in a common representation.
Raw finite-loop data, unverified areas and mismatched gauges cannot be made
into limiting data by this script. A supplied limit is a premise, not a fit.
The independent pointwise intervals need not be sharp in a restricted model.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import json

axes=range(3)
planes=('12','13','23')

def need(condition,msg):
    if not condition:
        raise ValueError(msg)

def number(q):
    need(type(q) in (int,str,F),'Supply integers or quoted rational values')
    v=F(q)
    need(v>=0,'A squared comparison must be nonnegative')
    return v

def limits(row):
    need(type(row)==list and len(row) in (2,3),'Need two or three comparisons per plane')
    m=list(map(number,row))
    if len(m)==2:
        return max(m),sum(m)
    s=sum(m)/2
    need(max(m)<=s,'Incompatible triad of limiting comparisons')
    return s,s

def classify(lo,hi):
    if lo>0: return 'positive'
    if hi<0: return 'negative'
    if lo==hi==0: return 'zero'
    if lo==0: return 'nonnegative'
    if hi==0: return 'nonpositive'
    return 'both signs in the independent model'

def bounds(rows):
    (a,b),(c,d),(e,f)=rows
    lo,hi=c+e-b,d+f-a
    ratios=None
    if b+d+f:
        ratios=((c+e-b)/(c+e+b),(d+f-a)/(d+f+a))
    return lo,hi,ratios

def analyze(data):
    need(type(data)==dict and set(data)=={'rotation_limits'},'Supply rotation_limits only')
    z=data['rotation_limits']
    need(type(z)==dict and set(z)==set(planes),'Need three labelled planes 12, 13, 23')
    rows=[limits(z[i]) for i in planes]
    lo,hi,ratios=bounds(rows)
    return {'rotation_squared_intervals':dict(zip(planes,rows)),
            'axial_work_in_rotation_units':(lo,hi),'normalized_curvature_work':ratios,
            'sign':classify(lo,hi),
            'scope':'conditional fixed-material curvature term, common positive scale, independent planes'}

examples={'partial':[[1,1],[3,1],[2,1]],'ambiguous':[[2,2],[1,1],[1,1]],
          'negative':[[6,5],[1,1],[1,1]],'triad':[[1,1,0],[1,1,2],[1,0,1]],'flat':[[0,0]]*3}
def example(name):
    return {'rotation_limits':dict(zip(planes,examples[name]))}

def mat(fn):
    return [[F(fn(i,j)) for j in axes] for i in axes]

I=mat(lambda i,j:int(i==j))

def tr(M):
    return sum(M[i][i] for i in axes)

def transpose(M):
    return mat(lambda i,j:M[j][i])

def mult(A,B):
    return mat(lambda i,j:sum(A[i][k]*B[k][j] for k in axes))

def inner(A,B):
    return sum(A[i][j]*B[i][j] for i in axes for j in axes)

def minus(A,B):
    return mat(lambda i,j:A[i][j]-B[i][j])

def inverse(A):
    augmented=[A[i]+I[i] for i in axes]
    for j in axes:
        k=next(i for i in range(j,3) if augmented[i][j])
        augmented[j],augmented[k]=augmented[k],augmented[j]
        augmented[j]=[v/augmented[j][j] for v in augmented[j]]
        for i in axes:
            if i!=j:
                augmented[i]=[v-augmented[i][j]*u for v,u in zip(augmented[i],augmented[j])]
    return [row[3:] for row in augmented]

def rot(v):
    x,y,z=map(F,v)
    skew=[[0,-z,y],[z,0,-x],[-y,x,0]]
    sq=mult(skew,skew)
    return mat(lambda i,j:I[i][j]+2*(skew[i][j]+sq[i][j])/(1+x*x+y*y+z*z))

def chord(T):
    return 2*(3-tr(T))

def controls():
    if not __debug__: raise RuntimeError('Use assertions, without -O')
    tests=[]
    for v in product(range(-2,3),repeat=3):
        R=rot(v)
        assert mult(transpose(R),R)==I
        M=minus(I,R)
        d=[sum(M[i][j]**2 for i in axes) for j in axes]
        D=chord(R)/2
        assert sum(d)==inner(M,M)==2*D
        assert max(d[:2])<=D<=min(4,sum(d[:2]))
        s=sum(x*x for x in v)
        assert D==F(4*s,1+s)
        assert all(d[j]==F(4*(s-v[j]**2),1+s) for j in axes)
        limits3=[s-v[j]**2 for j in axes]
        assert limits(limits3)==(s,s)
        assert limits(limits3[:2])[0]<=s<=limits(limits3[:2])[1]
        tests.append(R)
    print(len(tests),'rotation, trace, triad and endpoint controls passed.')
    for i,A in enumerate(tests):
        B=tests[(37*i+13)%len(tests)]
        assert chord(mult(transpose(A),B))==inner(minus(A,B),minus(A,B))
        Q=tests[(17*i+3)%len(tests)]
        def conj(T):return mult(mult(Q,T),transpose(Q))
        assert chord(mult(transpose(conj(A)),conj(B)))==chord(mult(transpose(A),B))
        assert (chord(A)+chord(B)-chord(mult(transpose(A),B)))/2==inner(minus(I,A),minus(I,B))
    print(len(tests),'relative-rotation and common-frame controls passed.')
    cases=list(product(range(4),repeat=2))
    for x,y in cases:
        lo,hi=limits([x,y])
        for t in [0,F(min(x,y),2),min(x,y)]:
            v2=[y-t,x-t,t]
            assert min(v2)>=0 and sum(v2)-v2[0]==x and sum(v2)-v2[1]==y
            assert lo<=sum(v2)<=hi
    n=0
    for triple in product(cases,repeat=3):
        rows=[limits(list(v)) for v in triple]
        lo,hi,ratios=bounds(rows)
        trials=[(b+c-a,a+b+c) for a,b,c in product(*rows)]
        w=[v for v,_ in trials]
        r=[v/u for v,u in trials if u]
        assert (min(w),max(w))==(lo,hi)
        assert ((min(r),max(r)) if r else None)==ratios
        n+=1
    print(n,'two-probe interval triples verified by independent corner enumeration.')
    N=[[F(1),F(0),F(3,5)],[F(0),F(1),F(0)],[F(0),F(0),F(4,5)]]
    G=mult(transpose(N),N)
    Gi=inverse(G)
    Ni=inverse(N)
    seen=0
    for x,y,z,r in product(range(-2,3),repeat=4):
        B=[[x,0,z],[y,r,1],[z,x,0]]
        D=mult(B,transpose(B))
        Y=mult(transpose(N),B)
        norms=[sum(xi*xi for xi in v) for v in Y]
        C=mat(lambda i,j:(norms[i]+norms[j]-sum((Y[i][k]-Y[j][k])**2 for k in axes))/2)
        assert mult(mult(transpose(Ni),C),Ni)==D
        assert tr(mult(Gi,C))==tr(D)
        seen+=1
    print(seen,'skew-plane Gram recoveries passed.')
    for a,b,z,target in [(1,0,0,1),(1,0,-2,F(-3,5))]:
        U=a*a+b*b+z*z
        assert (a*a,b*b,F((a+z)**2,2))==(1,0,F(1,2))
        assert 1-F(2*z*z,U)==target
    for g,target in [([F(1)]*3,F(1,3)),([F(1,2),F(1,2),F(4)],F(-3,5))]:
        assert g[0]*g[1]*g[2]==1
        readings=[1/(g[(i+1)%3]*g[(i+2)%3]) for i in axes]
        assert 1-2*readings[2]/sum(readings)==target
    # For (19), sin(pi * integer)=0 exactly. A finite polynomial with
    # the same roots and unit derivative at 0 gives an independent check.
    count=0
    for r in range(1,5):
        def f(x):
            v=F(x)
            for m in range(1,r+1):
                v*=1-F(x*x,m*m)
            return v
        for x,y,z in product(range(-r,r+1),repeat=3):
            for direction in axes:
                dx,dy,dz=I[direction]
                # A grid edge can vary freely in its tangent coordinate.
                # Only fixed transverse coordinates enter each nonzero term.
                X,Y=F(x)+dx/3,F(y)+dy/3
                assert (f(X)*dy,f(X)*dz,f(Y)*dz)==(0,0,0)
                count+=1
    print('Two ambiguity examples and',count,'grid-edge substitutions passed.')
    ans={k:analyze(example(k)) for k in examples}
    assert ans['partial']['normalized_curvature_work']==(F(3,7),F(3,4))
    assert ans['partial']['axial_work_in_rotation_units']==(3,6)
    assert ans['flat']['normalized_curvature_work'] is None
    assert ans['ambiguous']['sign'].startswith('both')
    assert ans['negative']['sign']=='negative'
    assert ans['triad']['normalized_curvature_work']==(F(1,2),F(1,2))
    bad=[{'finite':{}},{'rotation_limits':{}},dict(example('flat'),coupling=1)]
    for values in ([0,0,1],[1,-2],[1],[0.1,0.2],[True,0],['1/0',1]):
        case=example('flat')
        case['rotation_limits']['12']=values
        bad.append(case)
    for case in bad:
        try:analyze(case)
        except (ValueError,ZeroDivisionError):continue
        raise AssertionError('Invalid input accepted')
    print('PASS. Five ER71 examples and',len(bad),'input rejections. Finite controls only.')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    group=cli.add_mutually_exclusive_group()
    group.add_argument('--example',choices=examples.keys())
    group.add_argument('--case',type=Path)
    a=cli.parse_args()
    try:
        if a.example:out=example(a.example)
        elif a.case:out=analyze(json.loads(a.case.read_text(encoding='utf-8-sig')))
        else:
            controls()
            raise SystemExit(0)
        print(json.dumps(out,indent=2,default=str))
    except (TypeError,ValueError,ZeroDivisionError,OSError) as err:
        cli.error(str(err))
