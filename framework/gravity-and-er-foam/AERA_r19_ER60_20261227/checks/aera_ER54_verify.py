#!/usr/bin/env python3
"""aera ER54. Exact conditional inverses and separation tests. Python 3.10+, stdlib.
Run without arguments for the finite checks. Or pass one of the three options below
and a JSON file (or - for stdin). Supply integers or rational strings, never floats.

--read
{"chi":[1,-1],"before":[4,0,"2/5"],"after":[4,0,0]}
The readings are [total, environmental signal, shared signal] at each time.
The adopted two-load map requires fixed scalar labels, resolved paired sites,
nonnegative loads and the source's unit environmental weight.

--step
{"levels":[3,1],"edges":[[0,1,1]],"readings":[[0,1,1,-1,0,"2/5",0,0]]}
Each edge is [first,second,absolute incoming affinity], listed once. Positive
edges form the simultaneous symmetric historical graph, with every incident
edge included. Each reading is [A,B,chiA,chiB,E_before,S_before,E_after,S_after].
S denotes the shared reading, not stress. The two fields are distinct.
A single common FluxPair is inferred only from informative observations.
Unknown additional sources, unmatched fields, other time conventions, and
merely relative weights need their own correspondence before applying.
A validated ratio describes this step and cannot prescribe a subsequent step.

--loop
{"q":1,"face_A":"7/5","face_B":1,"middle_A":"12/5","middle_B":"8/5"}
The middle pair is optional. Requires the independently checked ER53 closed
six-site pattern d=q(1,0,-1,-1,0,1) in order B0,B1,B2,A2,A1,A0, q nonzero.
The two face loads must be positive on one common linear scale. Same for the
two middle loads if given. The result is signed B2 toward A2 and B0 toward A0.
The script tests consistency only. It cannot validate the physical origin of data.
No archive, profile runner, network or third-party package is required.
Source baseline xApologies/MK-ULTRA fe0383ff510cec431532b091223c21377b0d6058.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,sys

def require(ok,reason):
    if not ok: raise ValueError(reason)

def number(x):
    require(type(x) in (str,int,F),"Use an integer or rational string")
    return F(x)

def vec(a,n):
    require(isinstance(a,(list,tuple)) and len(a)==n,"Wrong vector length")
    return tuple(map(number,a))

def share(a,b,u,v,e):
    return (e+u*a+v*b)/(1+a+b)

def split(z):
    require(set(z)=={"chi","before","after"},"Need chi, before, after")
    u,v=vec(z["chi"],2)
    def recover(vals):
        t,e,s=vec(vals,3)
        require(t>=0,"Negative total")
        p=(1+t)*s-e
        if u==v:
            require(p==u*t,"Inconsistent common label")
            return t,None if t else (F(0),F(0))
        a=(p-v*t)/(u-v)
        require(0<=a<=t,"No nonnegative split")
        return t,(a,t-a)
    t0,before=recover(z["before"])
    t1,after=recover(z["after"])
    out={"total_change":t1-t0,"before":before,"after":after}
    if before is None or after is None:
        out["status"]="split unresolved by these readings"
        out["A_change_bounds"]=[(after[0] if after else 0)-(before[0] if before else t0),
                               (after[0] if after else t1)-(before[0] if before else 0)]
    else:
        out.update(status="unique",changes=[a-b for a,b in zip(after,before)])
    return out

def graph(c,edges):
    g=[F(0)]*len(c)
    stress=g.copy()
    contrasts=[]
    seen=set()
    for row in edges:
        require(isinstance(row,(tuple,list)) and len(row)==3,"Bad edge")
        i,j,h=row
        w=number(h)
        require(all(type(k)==int and 0<=k<len(c) for k in (i,j)) and i!=j,"Bad endpoints")
        e=tuple(sorted((i,j)))
        require(e not in seen and 0<=w<=1,"Repeated edge or invalid affinity")
        seen.add(e)
        b=w*(c[i]-c[j])
        contrasts.append(b)
        g[j]+=b
        g[i]-=b
        stress[i]+=abs(b)
        stress[j]+=abs(b)
    return g,stress,contrasts

def step(z):
    require(set(z)=={"levels","edges","readings"},"Need levels, edges and readings")
    require(all(isinstance(z[key],list) for key in ("levels","readings","edges")),"Need three arrays")
    c=list(map(number,z["levels"]))
    require(c and min(c)>=0,"Nonnegative input levels required")
    g,stress,drop=graph(c,z["edges"])
    ratios=set()
    observed=[]
    fixed={}
    for row in z["readings"]:
        require(isinstance(row,(tuple,list)) and len(row)==8,"Bad reading")
        i,j,*data=row
        require(all(type(k)==int and 0<=k<len(c) for k in (i,j)) and i!=j,"Bad site labels")
        u,v,e0,s0,e1,s1=vec(data,6)
        for k,h in ((i,u),(j,v)):
            require(fixed.setdefault(k,h)==h,"Chirality label mismatch")
        require(share(c[i],c[j],u,v,e0)==s0,"Initial reading mismatch")
        r=(1+c[i]+c[j])*(s1-s0)-(e1-e0)
        b=(u-s1)*g[i]+(v-s1)*g[j]
        if b: ratios.add(r/b)
        else: require(r==0,"Inconsistent zero-response reading")
        observed.append((i,j,u,v,e1,s1))
    require(len(ratios)<=1,"No common coefficient satisfies all readings")
    out={"incoming_stress":stress,"unit_response":g}
    if not ratios and any(g):
        return dict(out,status="scale unresolved by the supplied equations")
    factor=next(iter(ratios),None)
    require(factor is not None or not any(drop),"Inconsistent balanced gradient")
    d=[factor*t if factor is not None else F(0) for t in g]
    f=[factor*t if factor is not None else F(0) for t in drop]
    after=[a+b for a,b in zip(c,d)]
    require(min(after)>=0,"Step leaves the nonnegative domain")
    for i,j,u,v,e1,s1 in observed:
        require(share(after[i],after[j],u,v,e1)==s1,"Final reading mismatch")
    return dict(out,status="unique changes",FluxPair=factor,changes=d,edge_currents=f)

def loop(z):
    keys={"q","face_A","face_B"}
    require(set(z) in (keys,keys|{"middle_A","middle_B"}),"Supply both face readings and optional paired middle readings")
    q,a,b=(number(z[k]) for k in ("q","face_A","face_B"))
    require(q and min(a,b)>0,"Nonzero q and positive face readings required")
    x=q*(a-b)/(2*min(a,b))
    require(abs(x)<abs(q),"Not the positive six-edge branch")
    if "middle_A" in z:
        u,v=number(z["middle_A"]),number(z["middle_B"])
        require(min(u,v)>0 and q*(u-v)==x*(u+v),"Inconsistent midpoint evidence")
    return {"B2_to_A2":x,"B0_to_A0":-x}

def reject(fn,z):
    try:fn(z)
    except ValueError:return
    raise ValueError("Expected a rejected reading")

def test():
    counts=dict(splits=0,common=0,identified=0,blind=0,zero=0,loop=0,direction=0,stress_separations=0)
    for a,b,c,d,u,v in product(range(3),range(3),range(3),range(3),(-1,0,1),(-1,0,1)):
        a,b,c,d=map(F,(a,b,c,d))
        r=split(dict(chi=[u,v],before=[a+b,-1,share(a,b,u,v,-1)],after=[c+d,1,share(c,d,u,v,1)]))
        require(r["total_change"]==c+d-a-b,"Total")
        if "changes" in r:
            require(r["changes"]==[c-a,d-b],"Split")
            counts["splits"]+=1
        else:
            l,h=r["A_change_bounds"]
            require(u==v and l<=c-a<=h,"Common label")
            counts["common"]+=1
    # Three levels at each of three sites, including constant and disconnected components.
    for levels,weights,labels,k in product(product(range(3),repeat=3),product([0,F(1,2),1],repeat=3),
                                            [(1,1),(1,-1)],(F(0),F(1,4),F(1,2))):
        c=list(map(F,levels))
        edges=[(0,1,weights[0]),(1,2,weights[1]),(2,0,weights[2])]
        u,v=labels
        f=[k*w*(c[i]-c[j]) for i,j,w in edges]
        d=[f[i-1]-f[i] for i in range(3)]
        after=[a+b for a,b in zip(c,d)]
        r=step(dict(levels=c,edges=edges,readings=[[0,1,u,v,0,share(c[0],c[1],u,v,0),1,share(after[0],after[1],u,v,1)]]))
        g=r["unit_response"]
        if "changes" in r:
            require(r["changes"]==d and r["edge_currents"]==f,"Recovered step")
            if any(g):require(r["FluxPair"]==k,"Inferred scale")
            counts["identified" if any(g) else "zero"]+=1
        else:counts["blind"]+=1
        if any(d):
            require(-sum(a*b for a,b in zip(c,d))==k*sum(w*(c[i]-c[j])**2 for i,j,w in edges),"Direction energy")
            counts["direction"]+=1
    # Equal shared signals and ledger totals can mask reversed local pair changes.
    def pair(sw):
        a,b=([3,1,1],[1,3,1]) if not sw else ([1,3,1],[3,1,1])
        z=[1,1,0]
        ab=[i*j for i,j in zip(a,z)]
        ba=[i*j for i,j in zip(b,z)]
        return [sum(ab),sum(ba),[x+y for x,y in zip(ab,ba)]],[y-x for x,y in zip(ab,ba)]
    obs,f=pair(False)
    obs2,h=pair(True)
    require(obs==obs2 and f==[-x for x in h] and any(f),"Gross collision")
    # Cover rational edge weights on the six-cycle, both signs of q. Use
    # independent potential integration and compare equation, stress and flux.
    order=[(i,(i+1)%6) for i in range(6)]
    for w in product([F(1,4),F(1,2),F(1)],repeat=6):
        rb,ra=1/w[0]+1/w[1],1/w[3]+1/w[4]
        for q in (F(-1),F(1)):
            x=q*(rb-ra)/sum(1/a for a in w)
            f=[x-q,x-q,x,x+q,x+q,x]
            c=[F(0)]
            for b,a in zip(f,w):c.append(c[-1]-b/a)
            require(c.pop()==0,"Loop closure")
            edges=[(*e,a) for e,a in zip(order,w)]
            g,s,flow=graph(c,edges)
            require(g==[q,0,-q,-q,0,q] and flow==f,"Signed loop")
            r=loop(dict(q=q,face_A=3*s[3],face_B=3*s[2],middle_A=7*s[4],middle_B=7*s[1]))
            require(r["B2_to_A2"]==x and r["B0_to_A0"]==-x,"Face inverse")
            require(((1 if q>0 else -1)*s[4]/2-q)==x,"Single middle throughput")
            counts["loop"]+=1
    c=list(map(F,(1,3,5,4,3,2)))
    for t in [F(i,16) for i in range(1,8)]:
        b,a=(F(1,2)-t)/2,F(1,2)+t
        g,s,f=graph(c,[(*e,h) for e,h in zip(order,(b,b,t,a,a,t))])
        require(g==[F(1,2),0,F(-1,2),F(-1,2),0,F(1,2)] and f[2]==t and s[4]==1+2*t and s[1]==1-2*t,"Stress separation")
        counts["stress_separations"]+=1
    reject(step,dict(levels=[3,1],edges=[[0,1,1]],readings=[[0,1,1,1,0,"4/5",0,0]]))
    reject(step,dict(levels=[3,1],edges=[[0,1,1]],readings=[[0,1,1,-1,0,"2/5",0,0],[0,1,1,-1,0,"2/5",0,"1/5"]]))
    reject(loop,dict(q=1,face_A=3,face_B=1))
    reject(loop,dict(q=1,face_A=1,face_B=1,middle_A=2,middle_B=1))
    reject(split,dict(chi=[1,1],before=[1,0,0],after=[1,0,0]))
    require(counts==dict(splits=489,common=240,identified=1647,blind=1881,zero=846,loop=1458,direction=2352,stress_separations=7),"Regression count")
    print("PASS. Exact algebra controls. Gross collision and five invalid record checks passed.")
    print(json.dumps(counts,sort_keys=True))
    print("No inference of physical parameters or witness retention.")

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    opts=p.add_mutually_exclusive_group()
    for k in ["read","step","loop"]:opts.add_argument("--"+k,metavar="JSON")
    a=vars(p.parse_args())
    for key,src in a.items():
        if src:
            obj=json.loads(sys.stdin.read() if src=="-" else Path(src).read_text(encoding="utf8"))
            require(isinstance(obj,dict),"Input must be a JSON object")
            print(json.dumps({"read":split,"step":step,"loop":loop}[key](obj),default=str))
            return
    test()
if __name__=="__main__":
    try:main()
    except (ValueError,ArithmeticError,TypeError,KeyError,OSError) as ex:sys.exit("Invalid input or failed verification. "+str(ex))
