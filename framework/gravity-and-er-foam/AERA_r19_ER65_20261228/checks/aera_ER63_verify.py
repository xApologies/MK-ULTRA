#!/usr/bin/env python3
"""aera ER63. Exact tests for recovery BEFORE R2. Python 3.9+ standard library.
Run without arguments for finite controls, --example to print synthetic JSON
or --case FILE to analyze two supplied pre-R2 histories. No network access.
Input uses signed integer or rational-string site changes, one row per step.
Order each bead's sites consistently. Steps are synchronous, consecutive,
and end at the snapshot to read. A reference is a sum over distinct named
sites at the specified snapshot, numbered 0 through the number of steps.
Signed difference i to j means C[j] - C[i]. No cross-bead transfer is used.

Conditional model per bead: C(t+1)-C(t)=-L C(t) with the SAME symmetric
positive-weight connected graph Laplacian on fixed sites at every step,
no other terms and compatible content units. The calculation never estimates
edge weights. Its consistency tests are necessary, not a certificate that
such a graph exists, or that the history or model is realized in aera.
If the responding support is disconnected, analyze components separately.
Synthetic values, nonnegativity bounds and references are diagnostic only.
Source snapshot xApologies/MK-ULTRA 155a31e5c530ae09ab2a6542ff984a9f42981370.
See framework/aera/r19/edition/chapters/{N-Nature,0004-DarkMatter,0032-C17}.md
and framework/gravity-and-er-foam/AERA_r19_ER52_20261227/checks/aera_ER43_verify.py.
"""
import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

def need(ok, msg):
    if not ok:
        raise ValueError(msg)

def exact(x):
    need(type(x) in (int,str,F), "use integers or exact fraction strings")
    return F(x)

def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def centered(x):
    mean = sum(x,F(0))/len(x)
    return [v-mean for v in x]

def affine_weights(d):
    """Solve sum(a_t*d_t)=0, sum(a_t)=1 by rational Gauss-Jordan.
    Set nonpivot entries to zero. This convention only chooses a certificate.
    All certificates give the same recovered profile under the hypotheses.
    """
    m = len(d)
    rows = [list(v)+[F(0)] for v in zip(*d)]+[[F(1)]*(m+1)]
    pivots = []
    for j in range(m):
        i = len(pivots)
        k = next((r for r in range(i,len(rows)) if rows[r][j]), None)
        if k is None:
            continue
        rows[k], rows[i] = rows[i], rows[k]
        rows[i] = [v/rows[i][j] for v in rows[i]]
        for r, row in enumerate(rows):
            if r!=i and row[j]:
                rows[r] = [x-row[j]*y for x,y in zip(row,rows[i])]
        pivots.append(j)
    if any(all(x==0 for x in r[:-1]) and r[-1]!=0 for r in rows):
        return None
    a = [F(0)]*m
    for i,j in enumerate(pivots):
        a[j]=rows[i][-1]
    need(sum(a)==1 and all(dot(a,v)==0 for v in zip(*d)), "certificate failed")
    return a

def recover(changes):
    need(isinstance(changes,list) and changes, "need signed pre-R2 changes")
    need(all(isinstance(row,list) and row for row in changes), "empty row")
    n=len(changes[0])
    d=[[exact(x) for x in row] for row in changes]
    need(all(len(row)==n and sum(row)==0 for row in d), "site count or closure failure")
    a=affine_weights(d)
    if a is None:
        need(len(d)<n,"no certificate by N steps: fixed connected model fails")
        raise ValueError("no certificate yet; window short or model incompatible")
    prefixes=[[F(0)]*n]
    for row in d:
        prefixes.append(add(prefixes[-1],row))
    shift=[dot(a,v) for v in zip(*prefixes[:-1])]
    z=[sub(row,shift) for row in prefixes]
    # Necessary symmetry and strictly positive quadratic form on every
    # nonzero zero-mean combination in the observed span. Also test whether
    # equal inputs have equal responses. No edge-specific inversion.
    basis=[]
    for x,row in zip(z,d):
        x=x[:]
        y=[-v for v in row]
        for u,v in basis:
            need(dot(x,v)==dot(y,u),"violates symmetric response")
            coeff=dot(x,v)/dot(u,v)
            x=sub(x,[coeff*w for w in u])
            y=sub(y,[coeff*w for w in v])
        if any(x):
            need(dot(x,y)>0,"violates positive response on centered span")
            basis.append((x,y))
        else:
            need(not any(y),"no single linear response maps these records")
    return a,z

def infer_reference(z,refs):
    """Use any compatible regional amount. Multiple readings must agree."""
    n=len(z[0])
    offsets=[]
    need(isinstance(refs,list),"references must be a list")
    for r in refs:
        need(isinstance(r,dict) and set(r)=={'time','sites','amount'}, "reference fields")
        t,sites=r['time'],r['sites']
        need(type(t) is int and 0<=t<len(z), "reference snapshot")
        need(isinstance(sites,list) and sites and all(type(i) is int and 0<=i<n for i in sites)
             and len(set(sites))==len(sites),"sites must be distinct and in range")
        offsets.append((exact(r['amount'])-sum(z[t][i] for i in sites))/len(sites))
    need(len(set(offsets))<=1, "absolute references disagree")
    return offsets[0] if offsets else None

def pair_bounds(zA,zB,T):
    """Nonnegative at ALL recorded snapshots. No capacities or other references."""
    n,m=len(zA[0]),len(zB[0])
    a,b=-min(map(min,zA)),-min(map(min,zB))
    R=exact(T)-n*a-m*b
    need(R>=0,"joint total below history minimum")
    return (n*a,m*b,R)

def contact_range(zA,zB,T,i,j):
    """C_Ai - C_Bj at entry. All contacts share ONE unknown split."""
    n,m=len(zA[0]),len(zB[0])
    need(type(i) is int and type(j) is int and 0<=i<n and 0<=j<m,"contact indices")
    a,b,R=pair_bounds(zA,zB,T)
    baseline=zA[-1][i]+a/n-zB[-1][j]-b/m
    return [baseline-R/m,baseline+R/n]

def analyze(data):
    need(isinstance(data,dict) and {'A','B','assume_fixed_response'}<=set(data)
         and not set(data)-{'A','B','assume_fixed_response','nonnegative','joint_total','contacts'},
         "specify A, B and assumptions as in --example")
    need(data['assume_fixed_response'] is True,"no fixed connected history assumed")
    nonneg=data.get('nonnegative',False)
    need(type(nonneg) is bool,"nonnegative must be true or false")
    Z,mu,N,out={},{},{},{}
    for k in ('A','B'):
        b=data[k]
        need(isinstance(b,dict) and 'changes' in b and set(b)<={'changes','references'},"bead keys")
        a,z=recover(b['changes'])
        Z[k]=z
        mu[k]=infer_reference(z,b.get('references',[]))
        N[k]=len(z[0])
        final=z[-1]
        out[k]=dict(certificate=a,centered_at_entry=final,
                    signed_differences_j_minus_i=[[v-u for v in final] for u in final])
    contacts=data.get("contacts",[])
    need(isinstance(contacts,list) and all(isinstance(x,list) and len(x)==2 and
         all(type(v) is int for v in x) and 0<=x[0]<N['A'] and 0<=x[1]<N['B']
         for x in contacts),"bad contact pairs")
    if 'joint_total' in data:
        T=exact(data['joint_total'])
        for a,b in (('A','B'),('B','A')):
            if mu[a] is not None:
                other=(T-N[a]*mu[a])/N[b]
                need(mu[b] is None or mu[b]==other,"joint total conflicts with references")
                mu[b]=other
        if nonneg and mu['A'] is None:
            loA,loB,R=pair_bounds(Z['A'],Z['B'],T)
            out['A']['total_range']=[loA,loA+R]
            out['B']['total_range']=[loB,loB+R]
            out['gap_ranges_A_minus_B']=[contact_range(Z['A'],Z['B'],T,i,j) for i,j in contacts]
            if not R:
                mu={'A':loA/N['A'],'B':loB/N['B']}
    for k in ('A','B'):
        minimum=-min(map(min,Z[k]))
        if nonneg:
            out[k]['minimum_total']=N[k]*minimum
        if mu[k] is not None:
            need(not nonneg or mu[k]>=minimum,"negative amount in referenced history")
            out[k]['total']=mu[k]*N[k]
            out[k]['entry']=[x+mu[k] for x in Z[k][-1]]
        else:
            out[k]['total']=None
    gaps=[Z['A'][-1][i]-Z['B'][-1][j] for i,j in contacts]
    out['contact_gap_contrasts_to_first']=[v-gaps[0] for v in gaps]
    if None not in mu.values():
        out['gaps_A_minus_B']=[v+mu['A']-mu['B'] for v in gaps]
    out['scope']="Conditional on the supplied site correspondence and fixed connected response."
    return out

def example():
    return dict(assume_fixed_response=True,nonnegative=True,
        A={'changes':[[2,-2],[1,-1]],'references':[{'time':0,'sites':[0],'amount':1}]},
        B={'changes':[[-2,2],[-1,1]]},joint_total=24,contacts=[[0,0],[1,1]])

def forward(x,edges,m):
    """Synthetic check generator. The recovery routine never receives edges."""
    x=list(map(F,x))
    steps=[]
    states=[x]
    for _ in range(m):
        d=[F(0)]*len(x)
        for i,j,w in edges:
            f=F(w)*(x[j]-x[i])
            d[i]+=f
            d[j]-=f
        steps.append(d)
        x=add(x,d)
        states.append(x)
    return steps,states

def selfcheck():
    count=0
    for n in range(2,6):
        for w in (F(1,8),F(1,3),F(1,2)):
            edges=[(i,i+1,w) for i in range(n-1)]
            for x in product(range(3),repeat=n):
                d,states=forward(x,edges,n)
                a,z=recover(d)
                assert z==[centered(t) for t in states]
                assert infer_reference(z,[dict(time=0,sites=[0],amount=x[0])])==F(sum(x),n)
                count+=1
    assert count==1080
    print("Connected path controls:",count,"histories; every centered snapshot and reference passed.")
    graph=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    ports=((0,2,4,1),(0,2,4,3))
    for label,pp in zip(('A','B'),ports):
        x=[F(4)]*12
        x[5],x[6]=F(5),F(3)
        y=[8-v for v in x]
        assert sum(x)==sum(y) and all(x[i]==y[i] for i in pp)
        assert x[6]-x[5]==-2 and y[6]-y[5]==2
        assert all(abs(x[i]-x[j])==abs(y[i]-y[j]) for i,j in graph)
        d,states=forward(x,[(i,j,F(1,8)) for i,j in graph],12)
        a,z=recover(d)
        assert z==[centered(t) for t in states]
        ids=[9,10,11]
        ref=dict(time=12,sites=ids,amount=sum(states[-1][i] for i in ids))
        assert infer_reference(z,[ref])==4
        print("ER43 bead",label,"sign ambiguity, history recovery and regional reference passed.")
    demo=example()
    steady,states=forward([1,9],[(0,1,F(1,4))],2)
    first,st=forward([0,10],[(0,1,F(1,5))],1)
    second,en=forward(st[-1],[(0,1,F(1,6))],1)
    assert steady==first+second==demo["A"]["changes"]
    assert states[-1]==[4,6] and en[-1]==[3,7]
    assert sum(states[-1])==sum(en[-1])==10
    print("Changing-response counterexample passed.")
    ans=analyze(demo)
    assert ans['A']['entry']==[4,6] and ans['B']['entry']==[8,6]
    assert ans['A']['total']==10 and ans['B']['total']==14
    del demo['A']['references']
    ans=analyze(demo)
    assert ans['A']['total_range']==[8,16] and ans['B']['total_range']==[8,16]
    assert ans['gap_ranges_A_minus_B']==[[-6,2],[-2,6]]
    assert ans['contact_gap_contrasts_to_first']==[0,4]
    for u in range(9):
        demo['A']['references']=[dict(time=0,sites=[0],amount=F(u,2))]
        s=analyze(demo)
        assert s['gaps_A_minus_B']==[u-6,u-2]
    del demo['A']['references']
    demo['joint_total']=16
    assert analyze(demo)['A']['total']==8
    for d in ([[1,0]], [[1,-1],[1,-1]], [[1,-1],[2,-2]], [[1,-1]]):
        try: recover(d)
        except ValueError: continue
        raise AssertionError("invalid or insufficient record was accepted")
    print("Two-bead recovery, nonnegative bounds, common shift and rejection checks passed.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    p=parser.add_mutually_exclusive_group()
    p.add_argument('--example',action='store_true')
    p.add_argument('--case',type=Path,metavar='FILE')
    args=parser.parse_args()
    if args.example:
        print(json.dumps(example(),indent=2))
    elif args.case:
        try:
            result=analyze(json.loads(args.case.read_text(encoding='utf-8')))
            print(json.dumps(result,default=str,indent=2))
        except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError) as e:
            parser.error(str(e))
    else:
        if not __debug__:
            parser.error("self-tests require Python without -O")
        selfcheck()

if __name__=='__main__':
    main()
