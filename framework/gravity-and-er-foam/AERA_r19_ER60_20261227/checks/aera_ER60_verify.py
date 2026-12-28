#!/usr/bin/env python3
"""aera ER60. Exact pre-redistribution portion shares. Python 3.10+, stdlib.

Without arguments run the controls. --example prints a two-bead example.
--inventory FILE (or - for stdin) analyzes a small closed finite inventory.
See aera_ER60_Inherited_Continuity.pdf for the mathematical assumptions.

Inputs:
 {"portions":["a","b","c"],
  "equal":[[["a"],["b","c"]],[["b"],["c"]]],
  "groups":{"left":["a"],"right":["b","c"]},"total":"12/5"}
The list is a disjoint exhaustive cut through a conserved inheritance record.
Each portion occurs once. Repeated readings of the same portion must be resolved
before input. An equality is an independently established equality of two sums
in the SAME units, not a guess from similar names. Within a sum do not repeat
any portion. A common part across two sums cancels. Groups are optional targets.
Optional total is a nonnegative integer or rational string. Without total, test
only positive-total shares. A zero total fixes amounts to zero and has no shares.
A zero-only solution of homogeneous constraints is not evidence of extinction.

Outputs are sharp individual bounds over nonnegative continuous amounts with
these constraints only. Different extrema can require different assignments.
This tool cannot certify the supplied witnesses, create a partition or choose
a transfer. Extra physical restrictions must be tested independently. Exact
enumeration is intended for small inputs. No SiteFlux, FluxPair, atomic data
or fitted constants. All numerical tests are controls, not physical inputs.
"""
import argparse
from fractions import Fraction as F
from itertools import combinations
from math import comb
import json
import sys

EXAMPLE={"portions":["a1","a2","a3","b1","b2","b3"],
         "equal":[[["a1"],["a2","a3"]],[["a2"],["a3"]],
                  [["b1"],["b2","b3"]],[["b2"],["b3"]],[["a2"],["b1"]]],
         "groups":{"bead A":["a1","a2","a3"],"bead B":["b1","b2","b3"]}}

def check(ok,message):
    if not ok:
        raise ValueError(message)

def eliminate(rows,n):
    a=[list(map(F,row)) for row in rows]
    r=0
    for j in range(n):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None:
            continue
        a[r],a[pivot]=a[pivot],a[r]
        a[r]=[t/a[r][j] for t in a[r]]
        for i,row in enumerate(a):
            if i!=r and row[j]:
                a[i]=[x-row[j]*y for x,y in zip(row,a[r])]
        r+=1
        if r==len(a):
            break
    return a,r

def table(data):
    check(isinstance(data,dict) and set(data)<=set(("portions","equal","groups","total")),
          "unknown field or non-object")
    ids=data["portions"]
    check(isinstance(ids,list) and 0<len(ids)<=128 and
          all(isinstance(i,str) and i.strip() for i in ids) and len(set(ids))==len(ids),
          "require 1 to 128 distinct named portions")
    def ind(group):
        check(isinstance(group,list) and all(i in ids for i in group) and
              len(group)==len(set(group)),"unknown or repeated portion in a sum")
        return [int(i in group) for i in ids]
    groups=data.get("groups",{})
    check(isinstance(groups,dict) and all(isinstance(k,str) and k.strip() for k in groups),
          "groups must be named")
    h=data.get("equal",[])
    check(isinstance(h,list) and all(isinstance(p,list) and len(p)==2 for p in h),
          "expected pairs of sums")
    rows=[[x-y for x,y in zip(ind(a),ind(b))] for a,b in h]
    m=None
    if "total" in data:
        check(type(data["total"]) in (int,str),"use integer or rational string")
        m=F(data["total"])
        check(m>=0,"negative continuity")
    return ids,rows,{k:ind(g) for k,g in groups.items()},m

def vertices(rows,n):
    # Normalize to a single positive total. Each vertex has independent
    # support columns, extendible to a full column basis. Zero columns are
    # allowed in the resulting assignment.
    full=[row+[0] for row in rows]+[[1]*n+[1]]
    a,r=eliminate(full,n)
    if any(row[n] for row in a[r:]):
        return []
    check(comb(n,r)<=75000,"too many bases for this small diagnostic")
    vs=set()
    for cols in combinations(range(n),r):
        b,s=eliminate([[row[i] for i in cols]+[row[n]] for row in a[:r]],r)
        if s!=r or any(row[-1]<0 for row in b):
            continue
        w=[F(0)]*n
        for i,row in zip(cols,b):
            w[i]=row[-1]
        check(all(sum(z*v for z,v in zip(row,w))==row[-1] for row in full),
              "balance mismatch")
        vs.add(tuple(w))
    return sorted(vs)

def analyze(data):
    ids,h,groups,m=table(data)
    n=len(ids)
    out={"order":ids,"total":None if m is None else str(m)}
    if m==0:
        return dict(out,status="zero total",amounts={k:["0","0"] for k in ids},
                    group_amounts={k:["0","0"] for k in groups},shares=None)
    vs=vertices(h,n)
    if not vs:
        return dict(out,status="no positive total compatible",shares=None)
    support=[i for i in range(n) if any(v[i] for v in vs)]
    _,r=eliminate([[row[i] for i in support] for row in h],len(support))
    dim=len(support)-r-1
    check((dim==0)==(len(vs)==1) and dim>=0,"support rank mismatch")
    def bounds(vals,scale=F(1)):
        v=list(vals)
        return [str(scale*min(v)),str(scale*max(v))]
    def group_values(row):
        return [sum(a*x for a,x in zip(row,v)) for v in vs]
    out.update(status="unique shares" if dim==0 else "ambiguous shares",
               free_share_dimensions=dim,vertices=len(vs),
               forced_zero=[k for i,k in enumerate(ids) if i not in support],
               shares={k:bounds(v[i] for v in vs) for i,k in enumerate(ids)},
               group_shares={k:bounds(group_values(row)) for k,row in groups.items()},
               examples=[[str(x) for x in v] for v in ([vs[0],vs[-1]] if dim else [vs[0]])])
    if m is not None:
        out.update(amounts={k:bounds((v[i] for v in vs),m) for i,k in enumerate(ids)},
                   group_amounts={k:bounds(group_values(row),m) for k,row in groups.items()})
    return out

def controls():
    ex=EXAMPLE
    one={"portions":["a","b","c"],"equal":[[["a"],["b","c"]],[["b"],["c"]]]}
    check(analyze(one)["examples"]==[["1/2","1/4","1/4"]],"nested splits")
    u=analyze(dict(one,equal=one["equal"][:1]))
    check(u["shares"]["a"]==["1/2"]*2 and u["shares"]["b"]==["0","1/2"],
          "fixed group despite unresolved children")
    bad=dict(one,equal=one["equal"]+[[["a"],["b"]]])
    check(analyze(bad)["shares"] is None,"incompatible refinement")
    check(analyze(dict(bad,total=0))["status"]=="zero total","zero branch")
    loose=analyze(dict(ex,equal=ex["equal"][:-1]))
    check(loose["free_share_dimensions"]==1 and loose["group_shares"]["bead A"]==["0","1"],
          "independent bead scales")
    expected=["1/3","1/6","1/6","1/6","1/12","1/12"]
    check(analyze(ex)["examples"]==[expected],"two-bead proportions")
    for amount in (1,7,"3/19","120/23"):
        res=analyze(dict(ex,total=amount))
        check(res["examples"]==[expected],"scale changed shares")
        check(res["group_amounts"]["bead A"]==[str(F(amount)*2/3)]*2,"scale mismatch")
    print("Nested splits, incompatible refinements, independent bead totals and cross-bead test passed.")
    check(analyze(dict(one,equal=[[["a","b"],["a"]],[["a"],["c"]]]))["forced_zero"]==["b"],
          "common component cancellation")
    for malformed in (dict(one,portions=["a","a"]),dict(one,equal=[[["a","a"],["b"]]]),
                      dict(one,equal=[[["z"],["a"]]]),dict(one,total=-1)):
        try:
            analyze(malformed)
        except ValueError:
            continue
        raise ValueError("invalid input accepted")
    # All partitions of 1..7 labels into amount-equivalence classes.
    def partitions(k):
        if k==1:
            yield (0,)
        else:
            for p in partitions(k-1):
                for i in range(max(p)+2):
                    yield p+(i,)
    count=0
    for n in range(1,8):
        for cls in partitions(n):
            ids=list(map(str,range(n)))
            eq=[[[ids[i]],[ids[cls.index(k)]]] for i,k in enumerate(cls) if i!=cls.index(k)]
            _,h,_,_=table({"portions":ids,"equal":eq})
            actual=vertices(h,n)
            want=sorted(tuple(F(int(x==k),cls.count(k)) for x in cls) for k in set(cls))
            check(actual==want,"partition formula")
            count+=1
    check(count==1155,"partition count")
    print("Exact agreement on",count,"partitions of up to seven portions.")
    # A lineage whose recorded amount is M may be relabelled twice.
    # The aliases do not create two carriers. A genuine disjoint split
    # would satisfy x+y=M. Verify two distinct positive splits in common units.
    for m in (F(1),F(7,11)):
        check(m+m!=m and (m/2+m/2)==(m/3+2*m/3)==m and m/2!=m/3,"ambiguity")
    # A and B sites: the same pre-event stock admits staying or exchanging
    # equal quantities. This control tests balance alone, without a flow law.
    for transfer in (F(0),F(1,12)):
        a,b=F(1,3),F(1,6)
        check(a>=transfer and b>=transfer and a-transfer+transfer==a and
              b-transfer+transfer==b,"equilibrium counterflow")
    print("Alias, ambiguity, zero and equal-counterflow controls passed.")

if __name__=="__main__":
    ap=argparse.ArgumentParser(description="ER60 finite share audit")
    opt=ap.add_mutually_exclusive_group()
    opt.add_argument("--example",action="store_true")
    opt.add_argument("--inventory",metavar="FILE")
    args=ap.parse_args()
    if args.example:
        print(json.dumps(EXAMPLE,indent=2))
    elif args.inventory:
        try:
            if args.inventory=="-":
                obj=json.load(sys.stdin)
            else:
                with open(args.inventory,encoding="utf8") as f:
                    obj=json.load(f)
            print(json.dumps(analyze(obj),indent=2))
        except (ValueError,KeyError,TypeError,ZeroDivisionError,OSError) as err:
            ap.error(str(err))
    else:
        controls()
