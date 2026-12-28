#!/usr/bin/env python3
"""aera ER58 | Exact reconstruction tests, Python 3.10+, standard library.

No arguments: independently build the ER43 graph, check integer/rational
identities and test counterscenarios. Neither a constitutive flow law nor
empirical data are assumed. The examples test information content only.

--ledger FILE (or - for stdin) checks a declared set of fixed edges and a
sequence of complete, simultaneous directed amount ledgers. An absent entry
means independently known zero, never unobserved. No unreported boundary gains.
Use exact integers or rational strings. Each entry is [edge,forward,reverse],
with zero-based edge index. Example with an ordered three-step return
{"sites":["A","B","C"],"edges":[["A","B"],["B","C"],["C","A"]],
 "steps":[[[0,1,0]],[[1,1,0]],[[2,1,0]]],"total":1,
 "classes":["start","one","two","start"]}
Optional keys: total, initial (one nonnegative stock per site), classes
(one record identity per boundary), prefund (true if same-step receipts
cannot cover departures). Nonnegative storage is a hypothesis of this test.
The output checks descriptor integrability only for the events supplied.
All steps are included, even when the terminal balance is zero.

--recover FILE uses the ER43 topology only. Input
{"balance":[...24 numbers...],"loop_scores":[...three numbers...]}
or use "periods" instead of "loop_scores" for all 11 signed fundamental
loop readings in the ER43 convention. A0..A11, B0..B11 is the row order.
The scores are defined in the accompanying note. Independent observations
are required. No assertion is made that the source descriptor supplies them.

Sources: xApologies/MK-ULTRA at 06d9e3d28fb5f0caba91710197cc192fdbf2b19f.
framework/aera/r19/edition/chapters/0032-C17.md (32.193, 32.408),
0034-C19.md (34.2461), framework/gravity-and-er-foam/
AERA_r19_ER52_20261227/checks/aera_ER43_verify.py (lines 68-70, 159-163).
"""
import argparse
import json
import sys
from fractions import Fraction as Q


def check(ok, label):
    if not ok:
        raise ValueError(label)


def exact(x):
    check(type(x) in (int,str,Q), "Use integers or rational strings")
    return Q(x)


def dot(a,b):
    check(len(a)==len(b),"Dot product dimensions")
    return sum((x*y for x,y in zip(a,b)),Q(0))


def trans(a):
    return list(map(list,zip(*a)))


def apply(a,x):
    return [dot(row,x) for row in a]


def mm(a,b):
    bt=trans(b)
    return [[dot(row,col) for col in bt] for row in a]


def sub(x,y):
    check(len(x)==len(y),"Vector dimensions")
    return [a-b for a,b in zip(x,y)]


def basis(n,i):
    return [Q(k==i) for k in range(n)]


def eliminate(a,limit=None):
    r=[list(map(Q,row)) for row in a]
    cols=len(r[0]) if limit is None else limit
    piv=[]
    for j in range(cols):
        p=len(piv)
        u=next((i for i in range(p,len(r)) if r[i][j]),None)
        if u is None:
            continue
        r[u],r[p]=r[p],r[u]
        scale=r[p][j]
        r[p]=[v/scale for v in r[p]]
        for i in range(len(r)):
            if i!=p and r[i][j]:
                c=r[i][j]
                r[i]=[x-c*y for x,y in zip(r[i],r[p])]
        piv.append(j)
    return r,piv


def rank(a):
    return len(eliminate(a)[1])


def inverse(a):
    n=len(a)
    check(all(len(row)==n for row in a),"Square matrix expected")
    r,p=eliminate([row+basis(n,i) for i,row in enumerate(a)],n)
    check(len(p)==n,"Singular matrix")
    return [row[n:] for row in r]


def er43():
    single=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    edges=single+[(i+12,j+12) for i,j in single]+[(12,0),(14,2),(16,4),(15,1)]
    B=trans([sub(basis(24,v),basis(24,u)) for u,v in edges])
    # Free columns define cycles. This is the same first-independent-column
    # order as the spanning tree in the ER43 comparison.
    r,piv=eliminate(B)
    cycles=[]
    for c in range(34):
        if c not in piv:
            z=basis(34,c)
            for i,j in enumerate(piv):
                z[j]=-r[i][c]
            check(not any(apply(B,z)),"Cycle must have zero boundary")
            cycles.append(z)
    P=[basis(34,c) for c in range(30,34)]
    # U has one column per non-reference contact, V is the potential
    # with the last vertex grounded. H = U - B^T V is a cycle matrix.
    U=trans(P[1:])
    D=B[:-1]
    V=mm(inverse(mm(D,trans(D))),mm(D,U))+[[Q(0)]*3]
    H=[sub(u,v) for u,v in zip(U,mm(trans(B),V))]
    check(all(not any(row) for row in mm(B,H)),"Cycle score conservation")
    weights=mm(trans(H),mm(trans(cycles),inverse(mm(cycles,trans(cycles)))))
    check(mm(weights,cycles)==trans(H),"Loop-only extraction")
    return edges,B,P,cycles,trans(V),trans(H),weights


def contact_vector(d,scores,Vt):
    check(len(d)==24 and sum(d)==0,"Need all 24 corrected site balances summing to zero")
    check(len(scores)==3,"Need exactly three loop scores")
    other=[u+v for u,v in zip(apply(Vt,d),scores)]
    return [sum(d[:12])-sum(other)]+other


def recover(data):
    check(isinstance(data,dict) and set(data) in ({"balance","periods"},
          {"balance","loop_scores"}),"Expected balance and periods or loop_scores")
    _,_,_,_,Vt,_,weights=er43()
    d=list(map(exact,data["balance"]))
    s=apply(weights,list(map(exact,data["periods"]))) if "periods" in data else list(map(exact,data["loop_scores"]))
    return {"loop_scores":s,"crossings_B_to_A":contact_vector(d,s,Vt),
            "scope":"Algebraic reconstruction. Admissibility must be checked separately."}


def potential(events):
    # Edges have form (source class, target class, vector of changes).
    # Negative edges are algebraic constraints only. No reversibility assumed.
    adj={}
    for a,b,d in events:
        adj.setdefault(a,[]).append((b,d))
        adj.setdefault(b,[]).append((a,[-x for x in d]))
    h={}
    for root in adj:
        if root in h:
            continue
        h[root]=[Q(0)]*len(adj[root][0][1])
        todo=[root]
        while todo:
            u=todo.pop()
            for v,d in adj[u]:
                y=[x+t for x,t in zip(h[u],d)]
                if v not in h:
                    h[v]=y
                    todo.append(v)
    residual=[sub(d,sub(h[b],h[a])) for a,b,d in events]
    return {"consistent":not any(map(any,residual)),"relative_values":h,
            "event_residuals":residual}


def ledger(data):
    check(isinstance(data,dict) and {"sites","edges","steps"}<=set(data)
          and set(data)<={"sites","edges","steps","initial","total","classes","prefund"},
          "Expected sites, edges, steps and optional total, initial, classes, prefund")
    sites,edges,steps=(data[k] for k in ("sites","edges","steps"))
    n=len(sites)
    check(isinstance(sites,list) and n>0 and all(isinstance(x,str) and x for x in sites)
          and len(set(sites))==n,"Unique site names required")
    check(isinstance(edges,list) and isinstance(steps,list) and steps,"Expected edges and positive number of steps")
    prefund=data.get("prefund",False)
    check(type(prefund) is bool,"prefund must be boolean")
    ev=[]
    for pair in edges:
        check(isinstance(pair,list) and len(pair)==2 and pair[0]!=pair[1] and
              all(x in sites for x in pair),"Invalid site pair")
        ev.append(tuple(sites.index(x) for x in pair))
    p=[[Q(0)]*n]
    low=[Q(0)]*n
    jrows=[]
    changes=[]
    for step in steps:
        check(isinstance(step,list),"Each step is a list")
        seen=set()
        j=[Q(0)]*len(ev)
        outgoing=[Q(0)]*n
        d=[Q(0)]*n
        for entry in step:
            check(isinstance(entry,list) and len(entry)==3,"Use [edge,forward,reverse]")
            k,a,b=entry
            check(type(k) is int and 0<=k<len(ev) and k not in seen,"Invalid or repeated edge")
            seen.add(k)
            a,b=exact(a),exact(b)
            check(min(a,b)>=0,"Directed amounts must be nonnegative")
            u,v=ev[k]
            outgoing[u]+=a
            outgoing[v]+=b
            j[k]=a-b
            d[u]-=j[k]
            d[v]+=j[k]
        check(sum(d)==0,"Unbalanced step")
        next_p=[x+y for x,y in zip(p[-1],d)]
        low=[max(low[i],-next_p[i],outgoing[i]-p[-1][i] if prefund else 0) for i in range(n)]
        p.append(next_p)
        jrows.append(j)
        changes.append(d)
    result={"sites":sites,"signed_by_edge":jrows,"step_gains":changes,"prefix_gains":p,
            "least_initial":low,"minimum_total":sum(low)}
    if "classes" in data:
        a=data["classes"]
        check(isinstance(a,list) and len(a)==len(p) and all(type(t) is str and t for t in a),
              "One record label per step boundary required")
        result["class_test"]=potential(list(zip(a,a[1:],changes)))
    initial=None
    if "total" in data:
        total=exact(data["total"])
        slack=total-sum(low)
        result["slack"]=slack
        if slack<0:
            result["status"]="infeasible total"
            return result
        result["initial_ranges"]=[(a if n>1 else total,a+slack) for a in low]
        if n==1 or not slack:
            initial=[total] if n==1 else low
    if "initial" in data:
        initial=list(map(exact,data["initial"]))
        check(len(initial)==n and all(x>=a for x,a in zip(initial,low)),
              "Initial content incompatible with the ledger")
        check("total" not in data or sum(initial)==total,"Initial total mismatch")
    if initial is None:
        result["status"]="multiple initial allocations"
    else:
        result["status"]="initial supplied" if "initial" in data else "initial forced by total"
        result["stocks"]=[[x+y for x,y in zip(initial,row)] for row in p]
    return result


def verify():
    edges,B,P,Z,Vt,Ht,W=er43()
    endpoints=[0,2,4,1,12,14,16,15]
    R=[B[i] for i in endpoints]
    cases=[(B,23),(Z,11),(B+Z,34),(B+P,26),(B+Ht,26),(B+P+Ht,26),
           (R,8),(R+Z,19),(R+Z+P,23),(R+P,12),(Z+P,15)]
    for a,target in cases:
        check(rank(a)==target,"Rank mismatch "+str(target))
    print("Exact ranks passed. B=23, cycles=11, [B;contacts]=26, combined=34.")
    print("Endpoint balances and all loop periods have rank 19. Adding contacts gives 23.")
    # Equality on a basis proves equality of the linear maps for all edge inputs.
    for i in range(34):
        j=basis(34,i)
        y=apply(Z,j)
        t=apply(W,y)
        check(t==apply(Ht,j),"Scores from loop periods")
        check(contact_vector(apply(B,j),t,Vt)==apply(P,j),"Contact identity")
    check([[x*102565 for x in row] for row in trans(Ht)[-4:]]==
          [[-13140,-10590,-12045],[43143,-13140,-16863],[-13140,35775,-12045],
           [-16863,-12045,40953]],"ER43 cross-check")
    print("All 34 edge inputs passed. ER43 contact entries reproduced exactly.")
    p=[Q(0)]*24
    p[12],p[8],p[20]=Q(-1),Q(1),Q(-4)
    j=apply(trans(B),p)
    check(not any(apply(Z+R,j)) and apply(P,j)==[1,0,0,0],"Hidden crossing")
    check(sum(apply(B,j)[:12])==1,"Bead balance")
    for r in range(1,4):
        check(apply(P,Z[-4+r])==sub(basis(4,r),basis(4,0)),"Independent return")
    # The explicit six-site example follows B0,A0,A1,A2,B2,B1,B0.
    vertices=[12,0,1,2,14,13]
    walk=[(vertices[i],vertices[(i+1)%6]) for i in range(6)]
    require_edges=set(tuple(sorted(e)) for e in edges)
    check(all(tuple(sorted(e)) in require_edges for e in walk),"Invalid comparison walk")
    names=["B0","A0","A1","A2","B2","B1"]
    record={"sites":names,"edges":[[names[i],names[(i+1)%6]] for i in range(6)],
            "steps":[[[i,1,0]] for i in range(6)],"total":1,
            "classes":["a","b","c","d","e","f","a"]}
    out=ledger(record)
    check(out["stocks"]==[basis(6,i%6) for i in range(7)],"Ordered return")
    check(out["class_test"]["consistent"],"Exact quotient potential")
    for shift in range(6):
        w=record["steps"]
        result=ledger(dict(record,steps=w[shift:]+w[:shift]))
        check(result["least_initial"]==basis(6,shift),"Shifted time origin")
    check(ledger(dict(record,total=2))["slack"]==1,"Slack test")
    check(ledger(dict(record,total="1/2"))["status"]=="infeasible total","Low total")
    all_at_once=[[[i,1,0] for i in range(6)]]
    check(ledger(dict(record,steps=all_at_once,classes=["a","a"]))["minimum_total"]==0,
          "Boundary-only simultaneous steps")
    check(ledger(dict(record,steps=all_at_once,classes=["a","a"],prefund=True))
          ["minimum_total"]==6,"Prefunding")
    check(not ledger(dict(record,classes=["a"]*7))["class_test"]["consistent"],
          "Invisible class change")
    check(not potential([("a","b",[1]),("a","b",[2])])["consistent"],"Parallel events")
    check(not potential([("a","b",[1]),("b","d",[1]),("a","c",[1]),("c","d",[2])])
          ["consistent"],"Directed diamond with no directed cycle")
    check(potential([("a","b",[1]),("b","d",[1]),("a","c",[1]),("c","d",[1])])
          ["consistent"],"Matching diamond")
    print("Hidden crossing, six rotations, initial bounds, timing and class tests passed.")
    print("Exact algebra only. No native transfer magnitude or storage scale selected.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description="ER58 exact balance and storage checks")
    group=parser.add_mutually_exclusive_group()
    group.add_argument("--ledger",help="directed ledger JSON file or - for stdin")
    group.add_argument("--recover",help="ER43 balance and loop observations, JSON file or -")
    args=parser.parse_args()
    try:
        name=args.ledger or args.recover
        if not name:
            verify()
        else:
            if name=="-":
                data=json.load(sys.stdin)
            else:
                with open(name,encoding="utf-8") as f:
                    data=json.load(f)
            answer=ledger(data) if args.ledger else recover(data)
            print(json.dumps(answer,default=str,indent=2))
    except (TypeError,KeyError,ValueError,ZeroDivisionError,OSError) as exc:
        parser.error(str(exc))
