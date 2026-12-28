#!/usr/bin/env python3
"""aera ER57 | Helicon load and local continuity. Python 3.10+, no dependencies.

Run with no options for exact arithmetic checks. No fitting, network or writes.
--step FILE or --step - reads a JSON comparison of independently supplied
orthonormal directional load triples per site, with exact integers or rational
strings. Each edge [i,j,PastAffinity] is one unordered pair, sites from 0.
Example (one algebraic example only, not an aera data record)
{"before":[[0,2,2],[0,1,1]],"after":[[0,"7/4","7/4"],[0,"5/4","5/4"]],
 "edges":[[0,1,"1/2"]]}
The app evaluates a proposed common affine reading of POINT loads. It is
also valid for additive integrated triples with the same normalization when
complete local frames and integration measures match. The program cannot
certify those assumptions, assign an ER geometry, infer missing time steps,
or demonstrate that I2 is SiteCont. M0/pi is reported to keep values exact.

Repository xApologies/MK-ULTRA at 06d9e3d28fb5f0caba91710197cc192fdbf2b19f
framework/aera/r19/edition/chapters/0032-C17.md (32.259, 262, 338-352),
N-Nature.md (N.7b), and framework/gravity-and-er-foam/
AERA_r19_ER52_20261227/checks/aera_ER43_verify.py lines 317-325.
"""
import argparse
from fractions import Fraction as Q
import json
import sys
from itertools import product


def require(test, reason):
    if not test:
        raise ValueError(reason)


def num(x):
    require(type(x) in (int, str, Q), "Expected exact integers or rational strings")
    return Q(x)


def load(row):
    require(isinstance(row, (list,tuple)) and len(row)==3, "Expected three axis loads")
    r = list(map(num,row))
    i2 = sum(r)/2
    require(0 <= min(r) and max(r) <= i2, "Inconsistent orthonormal direction loads")
    return i2


def step(before, after, edges):
    require(isinstance(before,list) and isinstance(after,list)
            and len(before)==len(after)>0 and isinstance(edges,list), "Invalid site lists")
    x,y = list(map(load,before)),list(map(load,after))
    n = len(x)
    g,d = [Q(0)]*n,[Q(0)]*n
    seen = set()
    flux = []
    for item in edges:
        require(isinstance(item,list) and len(item)==3, "Expected [i,j,affinity]")
        i,j,w = item
        require(type(i) is type(j) is int and 0<=i<n and 0<=j<n and i!=j,
                "Invalid site pair")
        key = tuple(sorted((i,j)))
        require(key not in seen, "Duplicate edge")
        seen.add(key)
        h = num(w)
        require(0<=h<=1, "Historical affinity outside [0,1]")
        v = h*(x[j]-x[i])
        g[i]+=v
        g[j]-=v
        d[i]+=h
        d[j]+=h
        flux.append((i,j,v))
    z = [b-a for a,b in zip(x,y)]
    result = dict(I2_before=x,I2_after=y,M0_before_over_pi=[t*8/3 for t in x],
                  M0_after_over_pi=[t*8/3 for t in y],delta=z,drive=g,
                  total_change=sum(z),FluxPair=None)
    if not any(g):
        result['status']="incompatible" if any(z) else "unidentified"
        return result
    i=next(i for i,v in enumerate(g) if v)
    rate=z[i]/g[i]
    residual=[v-rate*w for v,w in zip(z,g)]
    if any(residual):
        result.update(status="incompatible", residual=residual)
        return result
    result.update(status="unique algebraic multiplier", FluxPair=rate,
                  nonnegative=rate>=0,convex=0<=rate*max(d)<=1,
                  load_into_first=[(i,j,rate*v) for i,j,v in flux])
    return result


axis=range(3)


def tr(a):
    return sum(a[i][i] for i in axis)


def mat(fn):
    return [[Q(fn(i,j)) for j in axis] for i in axis]


def quad(a,v):
    return sum(v[i]*a[i][j]*v[j] for i,j in product(axis, repeat=2))


def gram(a):
    return mat(lambda i,j: sum(a[k][i]*a[k][j] for k in axis))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def coefficients():
    # Check the moment identities on a basis of symmetric 3x3 matrices.
    # E[v_i v_j] = delta_ij/3. The fourth spherical moment is the sum
    # over three pairings divided by 15, for uniform directions on S2.
    def delta(i,j):
        return int(i==j)
    def fourth(i,j,k,l):
        return Q(delta(i,j)*delta(k,l)+delta(i,k)*delta(j,l)+delta(i,l)*delta(j,k),15)
    for a,b in product(axis,repeat=2):
        if b<a:
            continue
        G=mat(lambda i,j: int((i,j) in [(a,b),(b,a)]))
        T=mat(lambda i,j: tr(G)*delta(i,j)-G[i][j])
        m0=4*tr(T)/3  # divided by pi
        m2=mat(lambda i,j: 4*sum(T[k][l]*(fourth(i,j,k,l)-Q(delta(i,j)*delta(k,l),9))
                                 for k,l in product(axis,repeat=2)))
        require(m0==Q(8,3)*tr(G), "Zeroth moment")
        require(G==mat(lambda i,j:(m0*delta(i,j)-15*m2[i][j])/8),"Angular inversion")
        require(T==mat(lambda i,j:(2*m0*delta(i,j)+15*m2[i][j])/8),"All directions")
    print("Angular reconstruction passed on six symmetric basis matrices.")


def contacts():
    # ER43 matrix in transfer coordinates. A proposed fifth direction requires
    # a new mixed directional measurement, not an additional physical edge.
    Z=[[130,73,75],[73,146,73],[75,73,135]]
    b=[(-1,-1,-1),(1,0,0),(0,1,0),(0,0,1),(1,0,1)]
    w=[73,55,73,60,2]
    require(mat(lambda i,j:sum(v[i]*v[j]*a for v,a in zip(b,w)))==Z,"Five rays")
    D=[[0,-1,1],[-1,0,0],[1,0,0]]
    require([quad(D,v) for v in b]==[0,0,0,0,2],"Four-direction ambiguity")
    require(sum(Z[i][j]*D[j][i] for i,j in product(axis,repeat=2))==4,"Trace change")
    print("ER43 four-ray ambiguity and five-ray reconstruction passed.")


def round_checks():
    # Work in coordinates scaled by radius R. v = R grad k,
    # b=2 k(k-1). Dual divided by its common internal scale is b I + skew(v).
    # Test noncommuting directions as well as constant and vanishing profiles.
    for k,v in product([Q(0),Q(1,3),Q(1,2),Q(1),Q(5,4)],
                       [(0,0,0),(1,0,0),(-2,1,3),(Q(1,4),Q(2,5),-1)]):
        a,b,c=v
        S=[[0,-c,b],[c,0,-a],[-b,a,0]]
        y=2*k*(k-1)
        A=mat(lambda i,j:S[i][j]+(i==j)*y)
        G=gram(A)
        s=dot(v,v)
        require(G==mat(lambda i,j:(i==j)*(s+y*y)-v[i]*v[j]),"Round Gram")
        require(tr(G)/12==k*k*(1-k)**2+Q(s,6),"Round coefficient")
        require(gram(mat(lambda i,j:-S[i][j]+(i==j)*y))==G,"Complement symmetry")
        lo,hi=2*y*y+s,2*y*y+2*s
        require(tr(G)==lo+hi/2 and hi<=2*lo,"Extrema")
    print("Round family passed 20 algebraic controls. No dynamics assumed.")


def harmonic():
    # Entire polynomial in m and u in the antipodal first-harmonic example.
    # Each key (r,s,j) represents m**r u**s x**j. Integrate x over S3.
    from collections import defaultdict
    from math import comb
    moments=[Q(1),Q(0),Q(1,4),Q(0),Q(1,8)]
    terms=defaultdict(Q)
    for n,coeff in [(2,1),(3,-2),(4,1)]:
        for j in range(n+1):
            terms[n-j,j,j]+=coeff*comb(n,j)
    terms[0,2,0]+=Q(1,6)
    terms[0,2,2]-=Q(1,6)
    mean=defaultdict(Q)
    for (r,s,j),val in terms.items():
        mean[r,s]+=val*moments[j]
    exact={(2,0):1,(3,0):-2,(4,0):1,(2,2):Q(3,2),(1,2):Q(-3,2),
           (0,2):Q(3,8),(0,4):Q(1,8)}
    require({key:v for key,v in mean.items() if v}==exact,"Mean polynomial")
    # Difference between hemispheres, multiplied by pi and divided by volume.
    odd=[0,Q(4,3),0,Q(8,15),0]
    delta=defaultdict(Q)
    for (r,s,j),val in terms.items():
        delta[r,s]+=val*odd[j]
    require({k:v for k,v in delta.items() if v}==
            {(1,1):Q(8,3),(2,1):-8,(3,1):Q(16,3),(0,3):Q(-16,15),(1,3):Q(32,15)},
            "Hemisphere contrast")
    print("Antipodal total and signed hemisphere contrast passed as polynomials.")


def balance():
    # Algebraic checks. Neither initial weights nor observed rates are fitted.
    for ratio in (Q(0),Q(1,2),Q(1),Q(2,3),Q(1,4)):
        for mix in (Q(0),Q(1,4),Q(1,2),Q(1)):
            def response(x):
                return (ratio*x[0]+(1-ratio)*x[1],(1-ratio)*x[0]+ratio*x[1])
            def exchange(x):
                return ((1-mix)*x[0]+mix*x[1],mix*x[0]+(1-mix)*x[1])
            charges=[Q(3),Q(1)]
            x=response(charges)
            y=response(exchange(charges))
            require(y==exchange(x),"Commuting two-cell response")
            if x[0]!=x[1]:
                require((y[0]-x[0])/(x[1]-x[0])==mix,"Pair cancellation")
    def triples(r):
        return [[0,n,n] for n in r]
    edges=[[0,1,"1/2"]]
    for x,y,target in [([2,1],[Q(7,4),Q(5,4)],Q(1,2)),([2,1],[2,1],0),
                       ([2,1],[1,2],2),([2,1],[3,0],-2)]:
        res=step(triples(x),triples(y),edges)
        require(res['FluxPair']==target,"Step recovery")
    require(step(triples([1,1]),triples([1,1]),edges)['status']=="unidentified","Flat")
    require(step(triples([1,1]),triples([2,1]),edges)['status']=="incompatible","Flat change")
    require(step(triples([1,2,3]),triples([2,1,3]),[[0,1,1],[1,2,1]])['status']
            =="incompatible","Vector equality")
    print("Screened pair cancellation, sign, equality and flat-step tests passed.")


if __name__=='__main__':
    parser=argparse.ArgumentParser(description="ER57 load tests with exact rationals")
    parser.add_argument("--step",help="JSON file or - for stdin")
    args=parser.parse_args()
    try:
        if args.step is None:
            coefficients()
            contacts()
            round_checks()
            harmonic()
            balance()
            print("Exact checks passed. Analytic claims and hypotheses are in the report.")
        else:
            if args.step=="-":
                data=json.load(sys.stdin)
            else:
                with open(args.step,encoding='utf-8') as f:
                    data=json.load(f)
            require(isinstance(data,dict) and set(data)=={'before','after','edges'},
                    "Expected before, after, edges")
            print(json.dumps(step(**data),default=str,indent=2))
    except (ValueError,ZeroDivisionError,OSError,TypeError) as exc:
        parser.error(str(exc))
