#!/usr/bin/env python3
"""aera ER59 | Exact ledgers and ER attachment reconstruction.
Python 3.10+, standard library. Run without options for the controls.
See aera_ER59_Ledgers.pdf. This is a conditional, retrospective calculation.
It does not generate a corridor, choose an ancestry, or assume a flux law.

--example prints the example ledger. --ledger FILE (or - for stdin) checks
one or more already screened branches with common named sites and time steps.
Example:
{"sites":["A","B"],"total":10,"observed":[[1,"A",3],[2,"A",2]],
 "branches":[[["A","B","B"],["B","B","A"],["A","A","B"]]]}

Each branch lists ALL possible single-portion paths on that branch, including
retained amounts. Each column is one unknown constant nonnegative real amount
on one path. Parallel events must be separated into distinct stages or explicitly
disambiguated before input. An unchanged site is a stay. Every step is one hop
or a stay. The system is closed. Use integers or rational strings for readings.
An observation [time,site,value] fixes the site's total at that boundary. Use
[time,[site1,site2,...],value] for a regional total. Site names are unique strings.
An omitted observation is unknown. An omitted path is impossible by hypothesis.
Optional zero columns are allowed. Do not use this diagnostic if strict positivity,
capacities, nonlinear constraints or other data further restrict this model.

The small ledger solver enumerates bases and reports exact coordinate ranges
over the union of feasible branches. Ranges need not be jointly attainable or
fill intervals across branches. Each named step reports the full site pair.
No compatible branch gives 'infeasible', never a zero transfer prediction.
The larger 24-site control uses analytic interior feasibility and exact ranks,
not basis enumeration. Its edge list follows xApologies/MK-ULTRA
06d9e3d28fb5f0caba91710197cc192fdbf2b19f, framework/gravity-and-er-foam/
AERA_r19_ER52_20261227/checks/aera_ER43_verify.py lines 68-70 and 159-162.
"""
import argparse
import json
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

EXAMPLE = {"sites":["A","B"],"total":10,"observed":[[1,"A",3],[2,"A",2]],
           "branches":[[["A","B","B"],["B","B","A"],["A","A","B"]]]}
OTHER = [["A","B","A"],["B","B","B"],["A","A","B"]]

def require(ok, text):
    if not ok:
        raise ValueError(text)

def amount(x):
    require(type(x) in (str,int), "use an integer or exact rational string")
    y=F(x)
    require(y>=0,"negative amount")
    return y

def reduce_rows(rows, n):
    """Exact elimination in columns 0..n-1. Later columns follow as RHS."""
    a=[list(map(F,row)) for row in rows]
    r=0
    for j in range(n):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None:
            continue
        a[pivot],a[r]=a[r],a[pivot]
        d=a[r][j]
        a[r]=[v/d for v in a[r]]
        for i,row in enumerate(a):
            if i!=r and row[j]:
                d=row[j]
                a[i]=[v-d*w for v,w in zip(row,a[r])]
        r+=1
        if r==len(a):
            break
    return a,r

def rank(rows):
    return reduce_rows(rows,len(rows[0]))[1] if rows else 0

def vertices(rows, rhs):
    """A total row bounds the polytope. Each vertex has an independent support."""
    n=len(rows[0])
    red,r=reduce_rows([row+[b] for row,b in zip(rows,rhs)],n)
    if any(row[-1] for row in red[r:]):
        return []
    require(comb(n,r)<=100000,"large ledger: use a separate exact LP solver")
    out=set()
    for cols in combinations(range(n),r):
        square=[[row[i] for i in cols]+[row[-1]] for row in red[:r]]
        reduced,p=reduce_rows(square,r)
        if p<r or any(row[-1]<0 for row in reduced):
            continue
        point=[F(0)]*n
        for j,row in zip(cols,reduced):
            point[j]=row[-1]
        out.add(tuple(point))
    return sorted(out)

def dot(row,x):
    return sum((v*w for v,w in zip(row,x)),F(0))

def analyze(data):
    require(set(data)<=set(("sites","total","observed","branches")),"unknown field")
    sites=data["sites"]
    valid=lambda v:isinstance(v,list) and len(v)>0
    require(valid(sites) and all(type(s)==str and s for s in sites)
            and len(set(sites))==len(sites),"invalid sites")
    bs=data["branches"]
    require(valid(bs) and all(valid(b) and all(valid(p) for p in b) for b in bs),
            "supply at least one nonempty branch with a complete path")
    nt=len(bs[0][0])
    require(nt>=2 and all(len(p)==nt and all(v in sites for v in p)
            for b in bs for p in b),"incompatible paths")
    obs=[]
    for t,reg,q in data.get("observed",[]):
        reg=[reg] if type(reg)==str else reg
        require(type(t)==int and 0<=t<nt and valid(reg) and all(s in sites for s in reg)
                and len(reg)==len(set(reg)),"invalid observation index or region")
        obs.append((t,reg,amount(q)))
    targets=[["initial",s] for s in sites]+[["transfer",t,s,d]
             for t in range(nt-1) for s in sites for d in sites if s!=d]
    outputs=[]
    info=[]
    for k,paths in enumerate(bs):
        a=[[1]*len(paths)]+[[int(p[t] in reg) for p in paths] for t,reg,_ in obs]
        b=[amount(data["total"])]+[z for _,_,z in obs]
        extremes=vertices(a,b)
        if not extremes:
            info.append({"branch":k,"status":"infeasible"})
            continue
        T=[[int(p[0]==s) for p in paths] for s in sites]
        T+=[[int((p[t],p[t+1])==(s,d)) for p in paths]
             for _,t,s,d in targets[len(sites):]]
        S=[i for i in range(len(paths)) if any(x[i]>0 for x in extremes)]
        restrict=lambda r:[[row[i] for i in S] for row in r]
        extra=rank(restrict(a+T))-rank(restrict(a))
        vals=[]
        for x in extremes:
            require([dot(r,x) for r in a]==b,"inconsistent vertex")
            vals.append(tuple(dot(r,x) for r in T))
        require((extra==0)==(len(set(vals))==1),"rank and vertex tests disagree")
        outputs+=vals
        info.append({"branch":k,"vertices":len(extremes),"potentially_positive":S,
                     "unfixed_output_dimensions":extra})
    result={"branches":info}
    if not outputs:
        return dict(result,status="infeasible")
    result["ranges"]=[{"target":t,"min":str(min(v)),"max":str(max(v))}
                      for t,v in zip(targets,zip(*outputs))]
    return dict(result,status="unique" if len(set(outputs))==1 else "ambiguous")

def er43():
    one=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    contacts=[(12,0),(14,2),(16,4),(15,1)]
    edges=one+[(i+12,j+12) for i,j in one]+contacts
    sites=range(24)
    arcs=[(i,i) for i in sites]+edges+[(j,i) for i,j in edges]
    require(len(set(arcs))==len(arcs)==92,"ER43 placement")
    before=[[int(a==i) for a,b in arcs] for i in sites]
    after=[[int(b==i) for a,b in arcs] for i in sites]
    net=[[int((a,b)==(i,j))-int((a,b)==(j,i)) for a,b in arcs] for i,j in edges]
    start=[before[i] for e in contacts for i in e]
    gross=[[int((a,b)==v) for a,b in arcs] for e in contacts for v in (e,e[::-1])]
    # Equations (12)-(14) as identities for every individual path column.
    # Each contact has a unique opposite-bead source at either end.
    for k,(i,j) in enumerate(contacts):
        q=net[30+k]
        f,r=gross[2*k:2*k+2]
        for u,y,sign in ((i,r,1),(j,f,-1)):
            by_origin=[int(b==u and (a//12)!=(u//12)) for a,b in arcs]
            require(by_origin==y,"incoming opposite-bead contribution")
            for l,(a,b) in enumerate(arcs):
                internal=int(a//12==b//12)*(int(b==u)-int(a==u))
                require(before[u][l]==after[u][l]-internal+sign*q[l],"initial recovery")
                both=f[l]+r[l]
                require(both+q[l]==2*f[l] and both-q[l]==2*r[l],"gross recovery")
    print("Origin, internal balance and directed reconstruction verified on every path.")
    # A strictly positive witness, with unit transport on every arc and stay.
    # This choice tests existence of an interior, never sets a model coefficient.
    require([sum(r) for r in before]==[sum(r) for r in after],"interior")
    tests=[("final",after,(68,8,8,16)),
           ("final + four contact nets",after+net[-4:],(64,8,4,12)),
           ("final + eight directed crossings",after+gross,(60,8,0,8)),
           ("final + initial at eight ends",after+start,(60,0,8,8)),
           ("final + all initial",after+before,(45,0,7,7)),
           ("both + contact nets",after+before+net[-4:],(42,0,4,4)),
           ("final + all signed nets",after+net,(34,0,4,4)),
           ("both + contact nets + one direction each",after+before+net[-4:]+gross[::2],
            (38,0,0,0))]
    for label,rows,expected in tests:
        r=rank(rows)
        actual=(len(arcs)-r,)+(tuple(rank(rows+q)-r for q in (start,gross,start+gross)))
        require(actual==expected,f"{label}: {actual}")
        print(label,actual)

def small_check():
    # Independent direct enumeration of small two-site boundary readings.
    # Here the attainable extrema are integers for integer margins by (7).
    n=0
    for mask in range(1,16):
        paths=[list(p) for i,p in enumerate(product("AB",repeat=2)) if mask&(1<<i)]
        for total in range(5):
            found={}
            for w in product(range(total+1),repeat=len(paths)):
                if sum(w)!=total:
                    continue
                a,c=[sum(t for p,t in zip(paths,w) if p[i]=='A') for i in (0,1)]
                f,r=[sum(t for p,t in zip(paths,w) if p==list(v)) for v in ('AB','BA')]
                found.setdefault((a,c),[]).append((a,total-a,f,r))
            for a,c in product(range(total+1),repeat=2):
                vals=found.get((a,c),[])
                res=analyze(dict(sites=['A','B'],total=total,observed=[[0,'A',a],[1,'A',c]],
                                 branches=[paths]))
                require(bool(vals)==(res['status']!='infeasible'),"one-step feasibility")
                if vals:
                    for v,z in zip(zip(*vals),res['ranges']):
                        require((min(v),max(v))==(F(z['min']),F(z['max'])),"one-step extrema")
                n+=1
    require(n==825,"enumeration size")
    print("Ranges and feasibility checked against direct enumeration in",n,"one-hop cases.")

def controls():
    # M, u, v are independent symbols. Route weights have coefficient rows below.
    M,U,V=(1,0,0),(0,1,0),(0,0,1)
    X=(1,-1,-1)
    add=lambda *rows:tuple(map(sum,zip(*rows)))
    for paths,weights,want in [(EXAMPLE["branches"][0],[X,V,U],(1,0,-1)),
                               (OTHER,[V,X,U],(0,1,1))]:
        require(add(*weights)==M,"total")
        for t,test in enumerate([want,U,V]):
            require(add(*(w for p,w in zip(paths,weights) if p[t]=="A"))==test,
                    "symbolic boundary")
        require([add(*(w for p,w in zip(paths,weights) if p[t:t+2]==["A","B"]))
                 for t in (0,1)]==[weights[0],U],"symbolic outward")
    require(all(sorted(p[t:t+2] for p in OTHER)==sorted(p[t:t+2] for p in EXAMPLE["branches"][0])
                for t in (0,1)),"same transition labels")
    get=lambda result:[(x["min"],x["max"]) for x in result["ranges"]]
    a=analyze(EXAMPLE)
    require(a["status"]=="unique" and get(a)==[(x,x) for x in ("8","2","5","0","3","2")],
            "linked example")
    tied=analyze(dict(EXAMPLE,branches=EXAMPLE["branches"]+[OTHER]))
    require(get(tied)==[("5","8"),("2","5"),("2","5"),("0","0"),("3","3"),("2","2")],
            "unlinked or tied")
    require(analyze(dict(EXAMPLE,total=4))["status"]=="infeasible","impossible readings")
    require(analyze(dict(EXAMPLE,total=7,branches=EXAMPLE["branches"]+[OTHER]))["status"]=="unique",
            "agreement across distinct paths")
    dup=EXAMPLE["branches"][0]+[["A","B","B"]]
    d=analyze(dict(EXAMPLE,branches=[dup]))
    require(d["status"]=="unique" and d["branches"][0]["vertices"]==2,"irrelevant split")
    paths=[[a,b] for a,b in product("AB",repeat=2)]
    for a,b in product(range(5),repeat=2):
        for c in range(a+b+1):
            d=a+b-c
            r=analyze(dict(sites=["A","B"],branches=[paths],total=a+b,
                           observed=[[0,"A",a],[1,"A",c]]))
            require(get(r)[2:]==[(str(max(0,a-c)),str(min(a,d))),(str(max(0,c-a)),str(min(b,c)))],
                    "sharp bounds")
            require(min(a,d)-max(0,a-c)==min(a,b,c,d),"interval width")
    f=analyze(dict(sites=["A","B"],branches=[paths],total="3/2",
                   observed=[[0,"A","3/2"],[1,"B","1/3"]]))
    require(get(f)[2:]==[("1/3","1/3"),("0","0")],"fraction and forced zeros")
    print("Matched paths, competing matches, exact ranges, ties and feasibility checks passed.")
    small_check()
    print("ER43 dimensions (all unknowns, eight starts, eight crossings, joint target)")
    er43()
    print("All ER59 controls passed.")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description="ER59 exact finite path-ledger tests")
    opt=ap.add_mutually_exclusive_group()
    opt.add_argument("--ledger",metavar="FILE")
    opt.add_argument("--example",action="store_true")
    args=ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE,indent=2))
    elif args.ledger:
        try:
            if args.ledger=="-":
                obj=json.load(sys.stdin)
            else:
                with open(args.ledger,encoding="utf-8") as f:
                    obj=json.load(f)
            print(json.dumps(analyze(obj),indent=2))
        except (ValueError,TypeError,ZeroDivisionError,OSError,KeyError) as exc:
            ap.error(str(exc))
    else:
        controls()
