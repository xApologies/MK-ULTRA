#!/usr/bin/env python3
"""aera ER61 | Finite pre-redistribution tests. Python 3.10+, standard library.

Run with no arguments to reproduce the note. --example prints an illustrative
input. --case FILE (or - for stdin) audits one declared refinement.
Use integer or rational-string amounts. Indexing starts at zero.

Required:
  q[i] is the parent of fine cell i. Parents are named 0 through m-1.
  fine and coarse give extensive amounts, OR each is a dictionary with
  volume and density vectors, in compatible units. Density must already
  measure the proposed quantity per unit volume. No unit is chosen here.
Optional:
  visible is a Boolean mask. False marks an omitted fine amount. The main
  comparison always uses the FULL input, including any hidden inventory.
  channels is a fine cell by channel table of nonnegative additive loads
  on the stipulated structured branch. Its weights are allowed to vary.
  region is a subset of coarse indices for the following three tests.
  depths lists [PersShare, [permitted fine cells]] pairs. Endpoints of the
  reported bounds require independent feasible assignments. These are in
  Persistence units, with no conversion to stored continuity.
  next_q, K must appear together. K[new fine][old fine] is a nonnegative,
  column-stochastic inheritance map. next_q describes the new grouping.
  The descent test covers ALL nonnegative input inventories. It does not
  infer K from a later transfer record.

All entries describe conditional mathematics. The source does not identify
structured Occupancy, cell volume or Persistence with stored ER continuity.
Figure 7.10 is a mathematical comparison, not an R2 update.
Source: xApologies/MK-ULTRA at 06d9e3d28fb5f0caba91710197cc192fdbf2b19f,
framework/aera/r19/edition/chapters/0007-Chirality.md lines 283-294, 318,
0006-Mass.md lines 33-48 and 155-163, 0010-Transduction.md lines 2495-2508.
"""
import argparse
from fractions import Fraction as Q
from itertools import combinations, product
import json
import sys


EXAMPLE = dict(q=[0,0,1], fine={"volume":[1,1,1],"density":["1/2","1/2",1]},
               coarse={"volume":[1,1],"density":[1,1]}, visible=[True,False,True],
               channels=[[1,0],[0,1],[1,1]], region=[0],
               depths=[["1/2",[0,1]],["1/4",[1,2]],["1/4",[2]]],
               next_q=[0,0,1], K=[[1,0,0],[0,0,1],[0,1,0]])


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def number(x):
    need(type(x) in (int,str,Q),"use integers or rational strings")
    v=Q(x)
    need(v>=0,"negative amount")
    return v


def vector(items,n):
    need(isinstance(items,list) and len(items)==n,"bad vector length")
    return [number(v) for v in items]


def groups(q):
    need(isinstance(q,list) and q and all(type(i)==int and 0<=i<len(q) for i in q),
         "expected a finite parent map")
    m=len(set(q))
    need(set(q)==set(range(m)),"parent IDs must be consecutive from zero")
    return m


def subset(ids,n):
    need(isinstance(ids,list) and all(type(i)==int and 0<=i<n for i in ids)
         and len(ids)==len(set(ids)),"invalid, repeated or unknown cell")
    return set(ids)


def amounts(v,n):
    if isinstance(v,dict):
        need(set(v)=={"volume","density"},"supply volume and density")
        vol=vector(v["volume"],n)
        need(min(vol)>0,"volumes must be positive")
        return [x*y for x,y in zip(vol,vector(v["density"],n))]
    return vector(v,n)


def push(q,x):
    need(len(x)==len(q),"map length")
    out=[Q(0)]*groups(q)
    for parent,v in zip(q,x):
        out[parent]+=v
    return out


def normalized(x):
    t=sum(x)
    return [v/t for v in x] if t else None


def compare(q,f,c):
    y=push(q,f)
    need(len(c)==len(y),"coarse vector length")
    sf,sc=normalized(y),normalized(c)
    return dict(pushed=y, fine_total=sum(f),coarse_total=sum(c),
                fine_minus_coarse=[u-v for u,v in zip(y,c)], amounts_agree=(y==c),
                fine_shares=sf,coarse_shares=sc,
                shares_agree=(sf==sc if sf is not None and sc is not None else None))


def region_range(rows,indices):
    # For arbitrary nonnegative common linear valuations, omitting zero columns.
    vals=[]
    for k,col in enumerate(zip(*rows)):
        total=sum(col)
        if total:
            vals.append((k,sum(col[i] for i in indices)/total))
    if not vals:
        return {"share":None}
    values=[v for k,v in vals]
    return dict(active_channels=vals,share=[min(values),max(values)],
                unique=min(values)==max(values))


def depth_bounds(records,selected,n):
    need(isinstance(records,list),"depth rows expected")
    lower=upper=total=Q(0)
    for value,ids in records:
        x=number(value)
        loc=subset(ids,n)
        need(loc or x==0,"positive depth with no permitted location")
        total+=x
        if loc<=selected:
            lower+=x
        if loc & selected:
            upper+=x
    return dict(total=total,regional_persistence=[lower,upper],
                share=[lower/total,upper/total] if total else None)


def descent(q,r,K):
    m=groups(q)
    groups(r)
    need(isinstance(K,list) and len(K)==len(r),"K needs a row per next fine cell")
    K=[vector(row,len(q)) for row in K]
    cols=list(zip(*K))
    need(all(sum(col)==1 for col in cols),"each column must conserve its input")
    seen={}
    for j,col in enumerate(cols):
        val=push(r,col)
        if q[j] in seen and seen[q[j]][1]!=val:
            old,first=seen[q[j]]
            return dict(descends=False,witness=[old,j],coarse_images=[first,val])
        seen[q[j]]=(j,val)
    L=list(map(list,zip(*(seen[i][1] for i in range(m)))))
    return dict(descends=True,coarse_transport=L)


def analyze(data):
    fields={'q','fine','coarse','region','channels','visible','depths','K','next_q'}
    need(isinstance(data,dict) and set(data)<=fields,"unexpected fields")
    q=data["q"]
    m=groups(q)
    n=len(q)
    f=amounts(data["fine"],n)
    c=amounts(data["coarse"],m)
    report=compare(q,f,c)
    region=subset(data.get("region",list(range(m))),m)
    selected={j for j,t in enumerate(q) if t in region}
    report["region_fine_cells"]=sorted(selected)
    if "visible" in data:
        vis=data["visible"]
        need(isinstance(vis,list) and len(vis)==n and all(type(x)==bool for x in vis),
             "expected one true or false per cell")
        report["omitted_by_parent"]=push(q,[x if not b else Q(0) for x,b in zip(f,vis)])
    if "channels" in data:
        rows=data["channels"]
        need(isinstance(rows,list) and len(rows)==n and isinstance(rows[0],list) and rows[0],
             "require one nonempty row per fine cell")
        report["channel_test"]=region_range([vector(row,len(rows[0])) for row in rows],selected)
    if "depths" in data:
        report["depth_test"]=depth_bounds(data["depths"],selected,n)
    need(("K" in data)==("next_q" in data),"give both K and next_q")
    if "K" in data:
        report["transport"]=descent(q,data["next_q"],data["K"])
    return report


def ring(rows):
    return [[max(Q(0),Q(2,5)*(a+b)-Q(1,10)*x) for a,b,x in
             zip(rows[i-1],rows[(i+1)%4],rows[i])] for i in range(4)]


def figure():
    X=[[Q(v,10) for v in row] for row in [(10,0),(0,10),(7,2),(1,8)]]
    Xs=[X]
    for _ in range(4):
        Xs.append(ring(Xs[-1]))
    totals=[list(map(sum,zip(*rows))) for rows in Xs]
    need(totals[:3]==[[Q(9,5),2],[Q(27,20),Q(71,50)],[Q(27,25),Q(142,125)]],
         "incorrect Figure 7.10 totals")
    need(Xs[2]==[[Q(27,50),0],[0,Q(71,125)]]*2,"step 2")
    need(Xs[4]==[[Q(16,25)*v for v in row] for row in Xs[2]],"two-step contraction")
    pairs={(0,1),(0,3),(1,2),(2,3)}
    for k,rows in enumerate(Xs):
        fixed=set()
        for j in (1,2,3):
            for group in combinations(range(4),j):
                result=region_range(rows,group)
                if result["unique"]:
                    need(result["share"]==[Q(1,2)]*2,"improper fixed share")
                    fixed.add(group)
        need(fixed==(set() if k<2 else pairs),"wrong subset classification")
        print("Figure 7.10 step",k,"fixed proper nonempty groups",sorted(fixed))
    need(region_range(Xs[0],(0,1))["share"]==[Q(1,2),Q(5,9)],"initial bounds")


def controls():
    figure()
    nref=ntrans=nregion=0
    for n in range(1,5):
        # Every ordered pair of nonempty coarse cells and each 0/1/2 inventory.
        for q in map(list,product(range(2),repeat=n)):
            if len(set(q))<2:
                continue
            for x in product(range(3),repeat=n):
                y=push(q,x)
                need(sum(y)==sum(x),"lost mass")
                for k in range(3):
                    for cells in combinations((0,1),k):
                        need(sum(y[j] for j in cells)==sum(t for t,p in zip(x,q) if p in cells),
                             "region mismatch")
                        nregion+=1
                need(push([0,0],y)==push([0]*n,x),"composition")
                nref+=1
            # Codomain has two fine cells with separate new parents.
            for destinations in product(range(2),repeat=n):
                K=[[int(i==destinations[j]) for j in range(n)] for i in range(2)]
                result=descent(q,[0,1],K)
                exists=any(tuple(g[p] for p in q)==destinations
                           for g in product(range(2),repeat=2))
                need(exists==result["descends"],"descent")
                ntrans+=1
    print("Pushforward checks",nref,"region sums",nregion,"transport checks",ntrans)
    bad=compare([0,0,1],[Q(1)]*3,[Q(1)]*2)
    need(not bad["amounts_agree"] and not bad["shares_agree"],"irregular cells")
    same=compare([0,0,1,1],[Q(1)]*4,[Q(1)]*2)
    need(not same["amounts_agree"] and same["shares_agree"],"unit change")
    need(compare([0],[Q(0)],[Q(0)])["shares_agree"] is None,"empty")
    report=analyze(EXAMPLE)
    need(report['amounts_agree'] and report['shares_agree'] and
         report['depth_test']['regional_persistence']==[Q(1,2),Q(3,4)] and
         report['channel_test']['share']==[Q(1,2)]*2 and
         report['transport']['descends'] is False and
         report['omitted_by_parent']==[Q(1,2),0],"example")
    good=descent([0,0,1],[0,0,1],[["1/2",0,0],[0,"1/2",0],["1/2","1/2",1]])
    need(good["coarse_transport"]==[[Q(1,2),0],[Q(1,2),1]],"fractional inheritance")
    for invalid in (dict(EXAMPLE,q=[0,0,2]),dict(EXAMPLE,depths=[[1,[]]]),
                    dict(EXAMPLE,K=[[0,0,0]]*3),dict(EXAMPLE,coarse=[1,-1])):
        try:
            analyze(invalid)
        except ValueError:
            continue
        raise AssertionError("invalid input accepted")
    # Independent extremum test over all placements on a three-cell domain.
    parts=[list(item) for j in range(1,4) for item in combinations(range(3),j)]
    tested=0
    for options in product(parts,repeat=3):
        for sub in parts+[[]]:
            bounds=depth_bounds(list(zip([1,2,3],options)),set(sub),3)
            vals=[sum(i for i,z in enumerate(places,1) if z in sub)
                  for places in product(*options)]
            need(bounds["regional_persistence"]==[min(vals),max(vals)],"depth endpoints")
            tested+=1
    print("Independent depth bound comparisons",tested)
    print("ER61 checks passed. Finite mathematics only.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description="ER61 finite Resolution tests")
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--case",metavar="FILE")
    mode.add_argument("--example",action="store_true")
    opt=p.parse_args()
    if opt.example:
        print(json.dumps(EXAMPLE,indent=2))
    elif opt.case:
        try:
            if opt.case=="-":
                data=json.load(sys.stdin)
            else:
                with open(opt.case,encoding="utf8") as f:
                    data=json.load(f)
            print(json.dumps(analyze(data),indent=2,default=str))
        except (KeyError,TypeError,ValueError,ZeroDivisionError,OSError) as exc:
            p.error(str(exc))
    else:
        controls()

