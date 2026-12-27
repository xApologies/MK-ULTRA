#!/usr/bin/env python3
"""aera ER53 · exact inverse for one simultaneous weighted-gradient update.

Python 3.10+, standard library. With no arguments run the finite checks.
With --network FILE read a JSON object, for example
{"changes":[1,0,-1,-1,0,1],
 "edges":[[0,1,"1/2"],[1,2,"1/2"],[2,3,"1/2"],[3,4,1],[4,5,1],[5,0,"1/2"]]}
Each entry is [tail, head, incoming weight] on a known, symmetric, closed
finite network. The direction fixes the reporting sign. Specify each edge
once. Zero weight gives zero current. Use integers or rational strings.
The output gives the signed pair currents in that order and their absolute
loads at the sites. The weights can be relative. Only positive support
components must balance separately. Contracted nodes, source terms and
changing support require their own justified preprocessing.

With --loop FILE use the isolated six-edge ER48 comparison of ER53 pp. 5–7.
{"q":1,"stress_A":"12/5","stress_B":"8/5"}
The signed changes in the order B0,B1,B2,A2,A1,A0 must already be known
to be q times (1,0,-1,-1,0,1). Supply both midpoint stresses on the same
scale. The result is signed B2 to A2 and B0 to A0 respectively. The
optional loop check presumes a genuine gradient step and nonzero q.

These inverse checks use no fitted parameters. They do not determine the
forward drive, identify the two physical carriers, or validate a particular
ER transfer witness. The numerical inputs in the checks are mathematical
test cases only. Exit 0 for success, 2 for invalid or inconsistent data.
Sources xApologies/MK-ULTRA 6acaca5811352b8b0cde277e6c9e309421794ed2,
N-Nature.md (N.7a–c, N.28), 0034-C19.md (34.10, 34.186–188, 34.2461)
and 0032-C17.md (32.193–196). See the ER53 note for conditions.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from pathlib import Path
import argparse
import json
import sys

def require(ok, why):
    if not ok:
        raise ValueError(why)

def exact(x):
    require(type(x) in (int,str), "Use integers or rational strings.")
    return F(x)

def fields(pairs):
    out={}
    for k,v in pairs:
        require(k not in out,"Duplicate key "+k)
        out[k]=v
    return out

def components(n,edges):
    nb=[set() for _ in range(n)]
    for i,j,w in edges:
        if w>0:
            nb[i].add(j)
            nb[j].add(i)
    unvisited=set(range(n))
    while unvisited:
        todo=[min(unvisited)]
        group=set()
        while todo:
            v=todo.pop()
            if v in group:
                continue
            group.add(v)
            todo.extend(nb[v]-group)
        unvisited-=group
        yield sorted(group)

def solve(a):
    # Rational elimination with one grounded vertex per component.
    for k in range(len(a)):
        pivot=next((r for r in range(k,len(a)) if a[r][k]),None)
        require(pivot is not None,"Singular grounded block.")
        a[k],a[pivot]=a[pivot],a[k]
        scale=a[k][k]
        a[k]=[v/scale for v in a[k]]
        for r,row in enumerate(a):
            if r!=k and row[k]:
                a[r]=[v-row[k]*z for v,z in zip(row,a[k])]
    return [r[-1] for r in a]

def balances(n,edges,f):
    d=[F(0)]*n
    for (i,j,w),v in zip(edges,f,strict=True):
        d[i]-=v
        d[j]+=v
    return d

def loads(n,edges,f):
    m=[F(0)]*n
    for (i,j,w),v in zip(edges,f,strict=True):
        m[i]+=abs(v)
        m[j]+=abs(v)
    return m

def inverse(d,edges):
    n=len(d)
    mat=[[F(0)]*n for _ in range(n)]
    for i,j,w in edges:
        require(w>=0 and 0<=i<n and 0<=j<n and i!=j,"Invalid edge.")
        mat[i][i]+=w
        mat[j][j]+=w
        mat[i][j]-=w
        mat[j][i]-=w
    p=[F(0)]*n
    for comp in components(n,edges):
        require(sum(d[k] for k in comp)==0,"Nonzero balance on a positive-support component.")
        ids=comp[1:]
        a=[[mat[k][j] for j in ids]+[F(d[k])] for k in ids]
        for k,v in zip(ids,solve(a)):
            p[k]=v
    f=[w*(p[j]-p[i]) for i,j,w in edges]
    require(balances(n,edges,f)==d,"Balance check failed.")
    return f

def network(obj):
    require(type(obj) is dict and set(obj)=={"changes","edges"},"Bad network fields.")
    require(type(obj["changes"]) is list and obj["changes"] and type(obj["edges"]) is list,"Need changes and edges.")
    d=list(map(exact,obj["changes"]))
    edges=[]
    seen=set()
    for e in obj["edges"]:
        require(type(e) is list and len(e)==3,"Bad edge entry.")
        i,j,w=e
        require(type(i) is type(j) is int,"Site indices must be integers.")
        pair=tuple(sorted((i,j)))
        require(pair not in seen,"Use one edge per unordered pair.")
        seen.add(pair)
        edges.append((i,j,exact(w)))
    f=inverse(d,edges)
    return dict(currents=f,absolute_loads=loads(len(d),edges,f))

def loop(q,sa,sb):
    require(q!=0 and sa>0 and sb>0,"Need a nonzero signed anchor and two positive stresses.")
    x=q*(sa-sb)/(sa+sb)
    return {"B2_to_A2":x,"B0_to_A0":-x}

def tree_mean(n,edges,d):
    # Independent combinatorial inverse. Each tree uses only cut sums.
    cum=[F(0)]*len(edges)
    total=F(0)
    for ids in combinations(range(len(edges)),n-1):
        tree=[edges[i] for i in ids]
        if len(list(components(n,tree)))!=1:
            continue
        wt=prod(t[2] for t in tree)
        total+=wt
        for k,e in enumerate(ids):
            cut=tree[:k]+tree[k+1:]
            head=edges[e][1]
            side=next(c for c in components(n,cut) if head in c)
            cum[e]+=wt*sum(d[v] for v in side)
    require(total,"Need connected support.")
    return [z/total for z in cum]

def cycle(ws):
    return [(k,(k+1)%6,F(w)) for k,w in enumerate(ws)]

def controls():
    links=list(combinations(range(4),2))
    graphs=tests=0
    for weights in product((0,F(1,2),1),repeat=6):
        edges=[(i,j,F(w)) for (i,j),w in zip(links,weights) if w]
        if len(list(components(4,edges)))!=1:
            continue
        graphs+=1
        for k in range(3):
            d=[F(i==k)-F(i==3) for i in range(4)]
            f=inverse(d,edges)
            require(f==tree_mean(4,edges,d),"Tree identity.")
            tests+=1
    require((graphs,tests)==(624,1872),"Incomplete tree controls.")
    print("PASS. 624 connected weighted graphs, 1,872 independent tree comparisons.")
    cases=cuts=differ=0
    mask_cases=0
    for ws in product((F(1,4),F(1,2),F(1)),repeat=6):
        e=cycle(ws)
        rb=1/ws[0]+1/ws[1]
        ra=1/ws[3]+1/ws[4]
        rk=1/ws[2]+1/ws[5]
        for q in (F(1),F(-1)):
            d=[q,0,-q,-q,0,q]
            f=inverse(d,e)
            x=q*(rb-ra)/(ra+rb+rk)
            require(f==[x-q,x-q,x,x+q,x+q,x],"Six-edge identity.")
            m=loads(6,e,f)
            require(loop(q,m[4],m[1])=={"B2_to_A2":x,"B0_to_A0":-x},"Stress inversion.")
            require(abs(x)<abs(q),"Boundary.")
            # Zero plus every distinct observed load covers all nonnegative
            # common strict-threshold masks, including exact ties.
            for tau in sorted(set([F(0)]+m)):
                flip=[int(v>tau) for v in m]
                if flip[4]!=flip[1]:
                    require((flip[4]-flip[1])*x*q>0,"Flip contrast.")
                    differ+=1
                for i,j,w in e:
                    odd=flip[i]!=flip[j]
                    aft=1-w if odd else w
                    require((1-aft if odd else aft)==w,"Support parity.")
                    mask_cases+=1
                cuts+=1
            cases+=1
    print(f"PASS. {cases} loop cases, {cuts} threshold masks, {differ} informative midpoint contrasts, {mask_cases} edge parity checks.")
    # Same site changes and chirality signs. Swap internal relative affinities.
    pattern=[1,0,-1,-1,0,1]
    half=F(1,2)
    alt=[cycle([half,half,half,1,1,half]),cycle([1,1,half,half,half,half])]
    require([inverse(pattern,e)[2] for e in alt]==[F(1,5),F(-1,5)],"Direction collision.")
    # Same changes, initial continuity, stress and every flip for the two
    # orientation assignments. Test unequal alternating edge weights.
    r=[]
    c=[F(k%2) for k in range(6)]
    for u,v in [(F(1),F(1,4)),(F(1,4),F(1))]:
        e=cycle([u,v]*3)
        f=[w*(c[i]-c[j]) for i,j,w in e]
        d=balances(6,e,f)
        require(inverse(d,e)==f,"Alternating gradient.")
        r.append((d,loads(6,e,f),f[2]))
    require(r[0][:2]==r[1][:2] and r[0][2]!=r[1][2],"Stress collision.")
    print("PASS. Reversed contact direction and equal-stress unequal-current examples.")
    # Two copies of the Figure 6.8 graph and the four diagnostic contacts.
    internal=[(k,(k+1)%9) for k in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    links=internal+[(a+12,b+12) for a,b in internal]+[(12,0),(14,2),(16,4),(15,1)]
    for e in ([(i,j,F(1)) for i,j in links],[(i,j,F(1,1+k%3)) for k,(i,j) in enumerate(links)]):
        for k in range(23):
            c=[F(v==k) for v in range(24)]
            f=[w*(c[i]-c[j]) for i,j,w in e]
            d=balances(24,e,f)
            require(inverse(d,e)==f and sum(d[:12])==sum(f[-4:]),"Two-bead basis.")
    # A small two-cycle network with an independent cut edge.
    e=[(0,1,1),(1,2,1),(0,2,1),(2,3,1),(3,4,1),(4,5,1),(3,5,1)]
    w=[(i,j,F(z,2 if t<3 else 3 if t==3 else 4)) for t,(i,j,z) in enumerate(e)]
    for k in range(5):
        d=[F(i==k)-F(i==5) for i in range(6)]
        require(inverse(d,e)==inverse(d,w),"Cycle scaling.")
    require(inverse([0,1,-1,0],[(0,1,0),(1,2,1)])==[0,-1],"Disconnected support.")
    try:
        inverse([1,-1],[(0,1,0)])
    except ValueError:
        pass
    else:
        raise ValueError("Component imbalance accepted.")
    print("PASS. 46 two-bead probes, block scales, zero affinities and disconnected tests.")
    print("Scope: one simultaneous weighted-gradient branch. No physical identification assumed.")

def main():
    p=argparse.ArgumentParser(description="aera ER53. See the file header for exact input formats.")
    g=p.add_mutually_exclusive_group()
    g.add_argument("--network",type=Path)
    g.add_argument("--loop",type=Path)
    args=p.parse_args()
    if not (args.network or args.loop):
        controls()
        return
    obj=json.loads((args.network or args.loop).read_text(encoding="utf-8-sig"),object_pairs_hook=fields)
    if args.network:
        result=network(obj)
    else:
        require(type(obj) is dict and set(obj)=={"q","stress_A","stress_B"},"Bad loop fields.")
        result=loop(*(exact(obj[k]) for k in ("q","stress_A","stress_B")))
    print(json.dumps(result,default=str,indent=2))
if __name__=="__main__":
    try:
        main()
    except (ValueError,OSError,ZeroDivisionError) as exc:
        print("Stopped. "+str(exc),file=sys.stderr)
        sys.exit(2)
