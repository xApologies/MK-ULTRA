#!/usr/bin/env python3
"""aera ER55 | forward conditional predictions. Python 3.10+, standard library.
Run with no arguments for exact checks. Use --network FILE or --network -
to supply a JSON object. Levels are incoming continuity in a common unit.
Each [tail,head,weight] sets the reporting direction of one undirected edge.
Use exact integers or rational strings. Use a common relative scale for weights.

Six-site example in order B0,B1,B2,A2,A1,A0. Edges follow the diagram on p. 6.
{"levels":[0,1,2,2,1,0],"edges":[[2,1,"1/2"],[1,0,"1/2"],[3,4,1],[4,5,"1/4"],[2,3,"3/4"],[5,0,"3/4"]]}

Assumptions: finite closed system, fixed relative symmetric weights, no source,
no clipping, synchronous incoming-state gradient step, one strictly positive
common multiplier per step. A zero multiplier is an idle step and is omitted.
The signed total applies ONLY if each positive component reaches its own
uniform equilibrium. The script does not assert convergence for any unknown
dynamics. The first nonzero step is one-based. null means identically zero.
The leading factor times the product of the first k multipliers gives the
signed amount at that first nonzero step k. It is not a fitted amplitude.
A true reversal flag means at least one later opposite flow is required under
the equilibrium hypothesis. A false flag does not rule out reversals.
Physical applicability, support, validity of inputs and the map to internal
Occupancy need independent evidence. No atomic profiles or manuscript edits.
Source baseline xApologies/MK-ULTRA fe0383ff510cec431532b091223c21377b0d6058.
"""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import sys,json,argparse

def need(t,reason):
    if not t:raise ValueError(reason)

def number(x):
    need(type(x) in (str,int,F),"Use exact integers or rational strings")
    return F(x)

def sign(x):return (x>0)-(x<0)

def components(n,edges):
    adj=[set() for _ in range(n)]
    for i,j,w in edges:
        if w:
            adj[i].add(j)
            adj[j].add(i)
    left=set(range(n))
    while left:
        block={min(left)}
        stack=list(block)
        while stack:
            more=adj[stack.pop()]-block
            stack.extend(more)
            block.update(more)
        left-=block
        yield sorted(block)

def currents(c,edges):
    return [w*(c[i]-c[j]) for i,j,w in edges]

def divergence(n,edges,f):
    y=[F(0)]*n
    for (i,j,w),v in zip(edges,f,strict=True):
        y[i]+=v
        y[j]-=v
    return y

def lap(n,edges):
    L=[[F(0)]*n for _ in range(n)]
    for i,j,w in edges:
        L[i][i]+=w
        L[j][j]+=w
        L[i][j]-=w
        L[j][i]-=w
    return L

def solve(A,b):
    h=[r[:]+[t] for r,t in zip(A,b,strict=True)]
    for i,r in enumerate(h):
        need(r[i]>0,"Grounded Laplacian must be positive definite")
        h[i]=[a/r[i] for a in r]
        for j,v in enumerate(h):
            if j!=i and v[i]:
                h[j]=[a-v[i]*b for a,b in zip(v,h[i])]
    return [r[-1] for r in h]

def from_divergence(n,edges,y):
    L=lap(n,edges)
    p=[F(0)]*n
    for ids in components(n,edges):
        need(sum(y[i] for i in ids)==0,"Unbalanced component")
        g=ids[1:]
        values=solve([[L[i][j] for j in g] for i in g],[y[i] for i in g])
        for i,v in zip(g,values):p[i]=v
    f=currents(p,edges)
    need(divergence(n,edges,f)==y,"Failed divergence check")
    return f

def onset(c,edges):
    n=len(c)
    rank=n-len(list(components(n,edges)))
    z=c[:]
    first=[None]*len(edges)
    lead=[F(0)]*len(edges)
    for k in range(1,rank+1):
        f=currents(z,edges)
        for i,v in enumerate(f):
            if v and first[i] is None:first[i],lead[i]=k,v
        z=[-v for v in divergence(n,edges,f)]
    return first,lead

def equilibrium(c,edges):
    n=len(c)
    end=c[:]
    for ids in components(n,edges):
        mean=sum(c[i] for i in ids)/len(ids)
        for i in ids:end[i]=mean
    return end,from_divergence(n,edges,[a-b for a,b in zip(c,end)])

def predict(z):
    need(type(z)==dict and set(z)=={"levels","edges"},"Supply levels and edges")
    need(type(z["levels"])==list and z["levels"] and type(z["edges"])==list,"Bad arrays")
    c=list(map(number,z["levels"]))
    edges=[]
    pairs=set()
    for row in z["edges"]:
        need(isinstance(row,list) and len(row)==3,"Use [tail,head,weight]")
        i,j,u=row
        need(type(i)==type(j)==int and i!=j and min(i,j)>=0 and max(i,j)<len(c),"Bad endpoint")
        key=tuple(sorted([i,j]))
        w=number(u)
        need(w>=0 and key not in pairs,"Negative or repeated edge")
        pairs.add(key)
        edges.append((i,j,w))
    start=currents(c,edges)
    first,lead=onset(c,edges)
    end,total=equilibrium(c,edges)
    out=[]
    for k,(i,j,_) in enumerate(edges):
        out.append(dict(tail=i,head=j,incoming_factor=start[k],first_step=first[k],
                        first_sign=sign(lead[k]),first_factor=lead[k],
                        net_if_equilibrated=total[k],
                        reversal_forced_if_equilibrated=bool(lead[k] and lead[k]*total[k]<=0)))
    return {"scope":"Closed synchronous gradient model only. Signed totals require convergence.",
            "component_equilibrium":end,"edges":out}

def six(weights):
    return [(i,j,w) for (i,j),w in zip([(2,1),(1,0),(3,4),(4,5),(2,3),(5,0)],weights,strict=True)]

def run_checks():
    # First arrival, summed currents, and exact finite identities on four vertices.
    graphs=states=early=hidden=late=0
    for ws in product([F(0),F(1,2),F(1)],repeat=6):
        graphs+=1
        edges=[(i,j,w) for (i,j),w in zip(combinations(range(4),2),ws)]
        for base in ((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(0,1,2,3),(1,1,1,1)):
            states+=1
            c=list(map(F,base))
            first,leading=onset(c,edges)
            initial=c[:]
            prefix=[F(0)]*6
            measured=[None]*6
            factor=F(1)
            for k,rate in enumerate(map(F,("1/4","1/7","1/5","1/6","1/8")),1):
                factor*=rate
                nxt=c[:]
                for e,(i,j,w) in enumerate(edges):
                    value=rate*w*(c[i]-c[j])
                    nxt[i]-=value
                    nxt[j]+=value
                    prefix[e]+=value
                    if value and measured[e] is None:
                        measured[e]=k
                        need(value==leading[e]*factor,"First coefficient")
                c=nxt
            need(first==measured,"First nonzero step")
            need(prefix==from_divergence(4,edges,[a-b for a,b in zip(initial,c)]),"Finite sum")
            early+=sum(v==1 for v in measured)
            late+=sum(v is not None and v>1 for v in measured)
            hidden+=sum(v is None for v in measured)
    # Two-port dynamic correction on a path. x,y,z are terminal, interior, terminal.
    transient=0
    for u,v,x,y,z in product([F(1,4),F(1,2),F(1)],repeat=5):
        drop=u*(x-y)
        other=v*(z-y)
        gain=drop+other
        eff=u*v/(u+v)
        need(drop==eff*(x-z)+u*gain/(u+v) and other==eff*(z-x)+v*gain/(u+v),"Port correction")
        transient+=1
    cases=opposite=return_required=silent=0
    c=list(map(F,[0,1,2,2,1,0]))
    for w in product([F(1,4),F(1,2),F(3,4),F(1)],repeat=6):
        b2,b0,a2,a0,h2,h0=w
        edges=six(w)
        first,lead=onset(c,edges)
        end,f=equilibrium(c,edges)
        ra=1/a2+1/a0
        rb=1/b2+1/b0
        rx=1/h2+1/h0
        X=(rb-ra)/(ra+rb+rx)
        need(end==[F(1)]*6 and f==[1-X,1-X,1+X,1+X,X,X],"Two-bead integrated formula")
        if a2!=b2:
            need(first[4]==2 and lead[4]==h2*(a2-b2),"High crossing")
        if a0!=b0:
            need(first[5]==2 and lead[5]==h0*(a0-b0),"Low crossing")
        if a0==b0 and a2==b2:
            need(first[4] is None and first[5] is None,"Matched beads")
        if first[4] is None:
            silent+=1
            need(X==0,"Identically zero versus signed total")
        elif lead[4]*X<0:opposite+=1
        elif X==0:return_required+=1
        cases+=1
    w=list(map(F,["1/2","1/2",1,"1/4","3/4","3/4"]))
    edges=six(w)
    need(onset(c,edges)[1][4]==F(3,8),"Reversal onset")
    need(equilibrium(c,edges)[1]==[F(i,35) for i in (38,38,32,32,-3,-3)],"Reversal totals")
    # A nonzero crossing excludes a proportional next change under the fixed step.
    repeats=0
    for a,b,h in product([F(1,4),F(1,2),F(3,4),F(1)],repeat=3):
        if a==b:continue
        E=six([b,b,a,a,h,h])
        d=list(map(F,[1,0,-1,-1,0,1]))
        f=from_divergence(6,E,[-x for x in d])
        r=divergence(6,E,currents(d,E))
        need(f[4] and any(r[k]!=r[0]*d[k] for k in range(6)),"Changing direction")
        repeats+=1
    for bad in (dict(levels=[1],edges=[[0,0,1]]),dict(levels=[0,1],edges=[[0,1,-1]]),
                dict(levels=[0,1],edges=[[0,1,1],[1,0,1]]),dict(levels=[1.0],edges=[])):
        try:predict(bad)
        except ValueError:continue
        raise ValueError("Bad input accepted")
    need((graphs,states,early,late,hidden)==(729,4374,8748,4752,12744),"Network count")
    need((transient,cases,opposite,return_required,silent,repeats)==(243,4096,480,192,256,48),"Case count")
    print("PASS. Exact finite controls. Physical applicability requires independent evidence.")
    print("Graphs, initial states, immediate, delayed and silent listed edges:",graphs,states,early,late,hidden)
    print("Dynamic port tests:",transient,"Six-edge cases:",cases,"Nonrepeat tests:",repeats)
    print("B2 to A2: opposite final sign, exact return after activity, silent:",opposite,return_required,silent)
    print("Exact example. First factor +3/8. Integrated B, A, crossing: 38/35, 32/35, -3/35.")

def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--network",metavar="JSON")
    a=p.parse_args()
    if a.network is None:run_checks()
    else:
        z=json.loads(sys.stdin.read() if a.network=="-" else Path(a.network).read_text(encoding="utf8"))
        print(json.dumps(predict(z),default=str,indent=2))
if __name__=="__main__":
    try:main()
    except (ValueError,TypeError,ArithmeticError,KeyError,OSError) as e:
        sys.exit("Invalid input or failed verification. "+str(e))
