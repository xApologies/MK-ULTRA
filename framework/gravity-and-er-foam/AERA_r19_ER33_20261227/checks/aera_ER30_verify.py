"""ER30: exact arithmetic for the private aera r20 research note.
Python 3.9+, standard library only. Run with python aera_ER30_verify.py.

Rebuild the historical R16/R17 four-address model without assigning a rate.
The R27-style diagnostic is reported separately from the bare admissible family.
All counts pertain to normalized coordinates, never physical continuity units.
Repository xApologies/MK-ULTRA d2f69832aaedb3de1d3698ae38165db8dc19af83.
"""
from collections import Counter
from itertools import product
from fractions import Fraction as Q

def check(ok, name):
    if not ok:
        raise AssertionError(name)

# Address order 00,01,10,11. One-coordinate adjacency, counted both ways.
ARCS = tuple((i,j) for i in range(4) for j in range(4) if (i^j) in (1,2))
EDGES = tuple((i,j) for i,j in ARCS if i<j)

def act(x,i,j,m):
    y=list(x)
    y[i]-=m
    y[j]+=m
    return tuple(y)

def diag(x):
    return x[0]==x[3] and x[1]==x[2]

def defect(x):
    return abs(x[0]-x[3])+abs(x[1]-x[2])

def orient(x):
    z=x[0]+x[3]-x[1]-x[2]
    return (z>0)-(z<0)

def doubled_midpoints(x):
    return tuple(x[i]+x[j] for i,j in EDGES)

def all_steps(x,n):
    for i,j in ARCS:
        for m in range(1,min(x[i],n-x[j])+1):
            yield (i,j,m,act(x,i,j,m))

def full_grid(n=7):
    hist=Counter()
    ties=Counter()
    moves=seed_moves=active=0
    for x in product(range(n+1),repeat=4):
        outcomes=list(all_steps(x,n))
        amounts={m for _,_,m,_ in outcomes}
        hist[len(amounts)]+=1
        if not outcomes:
            check(x in [(0,)*4,(n,)*4],"Unexpected sink")
            continue
        active+=1
        check(len(outcomes)>1,"Unique directed move in the full family")
        check(amounts==set(range(1,max(amounts)+1)),"Amount interval")
        check((len(amounts)==1)==(max(x)<=1 or min(x)>=n-1),"Two boundary bands")
        scores=[]
        for i,j,m,y in outcomes:
            moves+=1
            check(0<=min(y)<=max(y)<=n and sum(y)==sum(x),"Conservative bounds")
            check(y[i]+y[j]==x[i]+x[j],"Acted midpoint")
            check(m<=min(y[j],n-y[i]) and act(y,j,i,m)==x,"Reverse")
            w=next(k for b,k in ARCS if b==j and k!=i)
            check((y[j]+y[w])-(x[j]+x[w])==m,"Unchanged neighbor")
            if diag(x) and orient(x):
                seed_moves+=1
                check(defect(y)==2*m and not diag(y),"Diagonal defect")
                scores.append((defect(y),int(orient(x)!=orient(y)),m))
        if scores:
            # Diagnostic only. The sign here uses the two diagonal sums.
            best=min(scores)
            check(best[2]==1,"Grid diagnostic magnitude")
            ties[scores.count(best)]+=1
    if n==7:
        check(moves==71680 and active==4094,"R17 counts")
        check(seed_moves==1024 and ties=={4:36,8:20},"R17 and R27 diagnostics")
        check([hist[k] for k in range(8)]==[2,30,130,350,866,1214,1058,446],"ER30 histogram")
        print("G7 states, moves, active states:",sum(hist.values()),moves,active)
        print("States by number of positive amounts:",sorted(hist.items()))
        print("Single-edge seed moves, diagnostic ties:",seed_moves,sorted(ties.items()))
    return hist

def joint_updates():
    counts=Counter()
    n=7
    for a in range(1,n+1):
        for b in range(a):
            x=(a,b,b,a)
            valid=[]
            for p in range(1,min(a,n-b)+1):
                for q in range(1,min(a,n-b)+1):
                    y=act(act(x,0,1,p),3,2,q)
                    keep=diag(y) and orient(y)>0 and doubled_midpoints(y)==doubled_midpoints(x)
                    check(keep==(p==q and 2*p<a-b),"Strict simultaneous family")
                    if keep:
                        valid.append(p)
            check(len(valid)==(a-b-1)//2,"Count formula")
            counts[len(valid)]+=1
    check(counts=={0:13,1:9,2:5,3:1},"Positive seed histogram")
    x=(6,1,1,6)
    y,z=(act(act(x,0,1,m),3,2,m) for m in (1,2))
    check(y==(5,2,2,5) and z==(4,3,3,4),"Square witness")
    check(doubled_midpoints(x)==doubled_midpoints(y)==doubled_midpoints(z)==(7,7,7,7),
          "All four midpoint readings")
    check(tuple(b-a for a,b in zip(y,z))==(-1,1,1,-1),"Different node changes")
    print("Strict joint histogram on 28 positive seeds:",sorted(counts.items()))

def exact_rank(rows):
    basis={}
    for row in rows:
        v=list(map(Q,row))
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                a=v[i]
                basis[i]=[z/a for z in v]
                break
            v=[u-v[i]*z for u,z in zip(v,basis[i])]
    return len(basis)

def readout_and_flow():
    # Independent readout values at all four sites. For a unit-grid transfer,
    # loss of the source must equal gain at the destination for every start.
    # The solution has four offsets plus one shared slope.
    n=7
    cols=4*(n+1)
    rows=[]
    for i,j in ARCS:
        for a,b in product(range(n),repeat=2):
            row=[0]*cols
            s,t=i*(n+1)+a,j*(n+1)+b
            row[s+1],row[s],row[t+1],row[t]=1,-1,-1,1
            rows.append(row)
    rank=exact_rank(rows)
    check(rank==cols-5,"Conservation forces common slope and four offsets")
    print("Readout constraint rank and dimension:",rank,cols-rank)
    # Same divergence, different gross. Fractions here are examples only.
    for d in [Q(0),Q(1,3),Q(-1,3)]:
        for u in [Q(0),Q(1,7),Q(2,7)]:
            f=max(d,0)+u
            r=max(-d,0)+u
            check(f-r==d and f+r==abs(d)+2*u,"Two-direction ambiguity")
    print("PASS  All exact finite checks. No physical continuity unit is inferred.")

if __name__=="__main__":
    full_grid()
    joint_updates()
    readout_and_flow()
