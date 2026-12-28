"""ER77. Exact finite tests of conditional gravitational readout.
Python 3.10+ standard library. No arguments runs all self-tests.
--basis reads ER45's --basis JSON. --example prints an exact observation.
--case FILE accepts a two-row real rational code on sites [0,2,16] and
optionally six response matrices U1,V1,...,U3,V3, each 2 x 24.
Entries must be integers or rational strings. A code-only case classifies
the pairwise-independent family. For a passing code, the data-only decoder
uses signed observations, never the original weights. Use --causal FILE for
an observations-only case with supported linear port memory.
--sector FILE takes a 24 x 24 rational orthogonal projector as projector.
--full FILE takes profiles and records as 2 x 24 rational matrices.
Use {"profiles":[f,g],"records":[rf,rg]}. Each corrected row is the
next wave minus twice its initial profile plus the previous wave. For
matched inputs the rows can instead be next-wave differences.
--causal uses {"observations":{...}} with the same six blocks as --case.
A successful partial inverse does not check existence of every hidden edge or physical admission.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse,json

def check(cond,msg):
    if not cond: raise ValueError(msg)

N=24
ports=(0,2,16)
base=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=base+[(u+12,v+12) for u,v in base]+[(12,0),(14,2),(16,4),(15,1)]
adj=[{} for i in range(N)]
for k,(u,v) in enumerate(edges):
    adj[u][v]=adj[v][u]=k
near=[1,3,4,8,9,10,12,14,15,17,23]
second=[5,7,13,18,20,21,22,1,3,15,9,10,4]
third=[5,7,18,20,21]
canonical=[[1,0,-1],[0,1,-1]]
def unit(i,n=N):return [Q(i==j) for j in range(n)]
def vecadd(x,y,f=1):return [a+f*b for a,b in zip(x,y,strict=True)]
def add(a,b,f=1):return [vecadd(x,y,f) for x,y in zip(a,b,strict=True)]
def times(a,f):return [[v*f for v in r] for r in a]
def col(M,v):return [r[v] for r in M]
def tr(M):return [list(r) for r in zip(*M)]
def mul(A,B):
    BT=tr(B)
    return [[sum((v*w for v,w in zip(r,c,strict=True) if v and w),Q(0)) for c in BT]for r in A]
def eye(n):return [unit(i,n) for i in range(n)]
P=[unit(i) for i in ports]
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def step(w):
    B=times(eye(N),2)
    for k,a in w.items():
        i,j=edges[k]
        B[i][i]-=a; B[j][j]-=a; B[i][j]+=a; B[j][i]+=a
    return B
def complete(rows):return [step(dict(enumerate(r))) for r in rows]
def responses(C,B):
    # Map arbitrary pairs of current and previous input vectors to coded outputs.
    b0,b1,b2=B
    u1=mul(C,b0); v1=times(C,-1)
    u2=add(mul(mul(C,b1),b0),C,-1);v2=times(mul(C,b1),-1)
    v3=add(C,mul(mul(C,b2),b1),-1)
    u3=add(times(mul(v3,b0),-1),mul(C,b2),-1)
    return dict(U1=u1,V1=v1,U2=u2,V2=v2,U3=u3,V3=v3)
def classify(code):
    a,b,c=tr(code)
    minors=[det(b,c),det(c,a),det(a,b)]
    if not all(minors):return 'outside pairwise-independent classification'
    if min(minors)>0 or max(minors)<0:return 'separates'
    return 'can hide a change'
def solve(Z,ZB,order,w):
    # Column v of Z(B-2I) sums weight times Z_u - Z_v.
    for v in order:
        rhs=vecadd(col(ZB,v),col(Z,v),-2)
        terms=[]
        for u,k in adj[v].items():
            d=vecadd(col(Z,u),col(Z,v),-1)
            if k in w:rhs=vecadd(rhs,d,-w[k])
            elif any(d):terms.append((k,d))
        if len(terms)==1:
            k,d=terms[0]; i=0 if d[0] else 1
            w[k]=Q(rhs[i],d[i])
            check([x*w[k] for x in d]==rhs,'inconsistent response column')
        elif len(terms)==2:
            (k,d),(l,e)=terms
            t=det(d,e)
            check(t,'singular column pair')
            w[k]=Q(det(rhs,e),t);w[l]=Q(det(d,rhs),t)
        else:
            check(not terms and not any(rhs),'unresolved column')
    return w
def first_two(C,CB,X=None,XB=None):
    w=solve(C,CB,near,{})
    check(len(w)==12 and mul(C,step(w))==CB,'incident reconstruction')
    if X is not None:
        solve(X,XB,second,w)
        check(len(w)==29 and mul(X,step(w))==XB,'middle reconstruction')
    return w
def decode(code,D):
    check(classify(code)=='separates','outside proved sufficient code family')
    C=mul(code,P)
    check(D['V1']==times(C,-1),'previous slice sign')
    X=times(D['V2'],-1);Y=add(C,D['V3'],-1)
    w0=first_two(C,D['U1'],X,add(D['U2'],C))
    # On the five chosen columns C B2 vanishes by distance.
    solve(Y,add(D['U3'],D['U1']),third,w0)
    check(len(w0)==34 and min(w0.values())>=0,'first coefficients')
    CB2=add(mul(Y,step(w0)),add(D['U3'],D['U1']),-1)
    w1=first_two(C,X,CB2,Y)
    w2=first_two(C,CB2)
    check(min(w1.values())>0 and min(w2.values())>0,'nonpositive later coefficient')
    # Unknown later coefficients cannot reach the observed ports in time.
    # Zeros here are bookkeeping for an evaluation, never proposed hidden data.
    short=[step(w) for w in [w0,w1,w2]]
    check(responses(C,short)==D,'inconsistent input record')
    return [w0[k] for k in range(34)],responses(P,short)
def rank(A):
    pivots={}
    for row in A:
        r=list(map(Q,row))
        for j in range(len(r)):
            if r[j]:
                if j not in pivots:
                    pivots[j]=[u/r[j] for u in r]
                    break
                r=vecadd(r,pivots[j],-r[j])
    return len(pivots)
def metric():
    # Source example (2.57).
    v=[[-1],[0],[0],[0],[1]]
    xi=[r+[r[0]] for r in eye(4)]
    change=times(mul(v,tr(v)),Q(1,2))
    W1=add(times(eye(5),2),[[1]*5 for _ in range(5)])
    check(min(min(r) for r in add(W1,change))>0,'positivity')
    check(not any(sum(mul(mul(xi,change),tr(xi)),[])),'metric collision')
    check(all(sum(r)==0 for r in change) and mul(change,v)==v,'wave difference')
    # Synthetic rank witness, no physical covectors inferred.
    rows=[];ranks=[]
    for a in range(4):
        T=[[(j+1)**(4*a+r) for j in range(N)]for r in range(4)]
        check(rank(T)==4,'setting rank')
        for r in range(4):
            for t in range(r,4):
                rows.append([T[r][i]*T[t][j]+T[r][j]*T[t][i] for i,j in edges])
        ranks.append(rank(rows))
    check(ranks==[10,20,30,34] and rank(rows[:34])==34,'joint rank')
    return ranks
def exampleweights(t):
    # Exact arithmetic controls. No measured amplitudes or speeds.
    return [[Q(0) if d==0 and (k+t)%7==0 else Q(1+((k+1)*(d+1)+t*(2*k+d+1))%31,207)
             for k in range(34)] for d in range(3)]
def low_rank_witness(b,c):
    # Code columns e1, e2 and b*e1+c*e2, b,c nonzero.
    code=[[1,0,b],[0,1,c]]
    check(classify(code)=='can hide a change','expected a nonseparating code')
    w=exampleweights(0)
    def ix(u,v):return adj[u][v]
    if b>0 and c>0:
        edge=ix(1,15)
        w[1]=[Q(1,10*(1+b+c))]*34
        w[1][ix(1,0)]*=b
        w[1][ix(1,2)]*=c
        h=mul(step(dict(enumerate(w[1]))),tr([vecadd(unit(1),unit(15),-1)]))
        C=mul(code,P)
        check(mul(C,h)==[[0],[0]],'second step')
        # Balance the two free coordinates against the third.
        vars=[ix(0,1),ix(2,1),ix(16,15)]
        w[2]=[Q(k not in vars)for k in range(34)]
        r,s=col(mul(C,mul(step(dict(enumerate(w[2]))),h)),0)
        v=h[16][0]-h[15][0]
        check(v>0,'opposite sign')
        z=1+abs(r)/b+abs(s)/c
        for k,q in zip(vars,[(b*z-r)/(h[1][0]-h[0][0]),(c*z-s)/(h[1][0]-h[2][0]),z/v]):
            w[2][k]=q
    else:
        edge=ix(21,22)
        w[1]=[Q(1)]*34;w[2]=[Q(1)]*34
        z=1 if b<0 else -1
        w[1][ix(12,21)]=-b*z;w[1][ix(14,22)]=c*z
        w[1][ix(23,21)]=2+z
        w[1][ix(23,22)]=2
    check(min(w[1]+w[2])>0,'positive tails')
    old=complete(w)
    w[0][edge]+=1
    new=complete(w)
    C=mul(code,P)
    check(responses(C,old)==responses(C,new) and responses(P,old)!=responses(P,new),'hidden change')
def centered():
    # A centred 24-site basis spans the 23-dimensional contrast subspace.
    basis=[vecadd(unit(i),unit(23),-1) for i in range(23)]
    check(rank(basis)==23,'contrast dimension')
    B=complete(exampleweights(5));T=responses(P,B)
    for code in [canonical,[[2,1,-7],[1,2,-5]]]:
        D=responses(mul(code,P),B)
        for key,Z in D.items():
            t=int(key[1])
            val=t+1 if key[0]=='U' else -t
            check([sum(r) for r in T[key]]==[val]*3,'constant response')
            for s,row in enumerate(Z):
                diffs=[row[i]-row[23] for i in range(23)]
                x=(val*sum(code[s])-sum(diffs))/24
                check([z+x for z in diffs]+[x]==row,'centred input extension')
def causal_first(D):
    # Only for the supported causal class in the note. No knowledge of the filters.
    w={}
    for j,order,n in [(1,near,12),(2,second,29),(3,third,34)]:
        solve(times(D['V'+str(j)],-1),D['U'+str(j)],order,w)
        check(len(w)==n,'causal recovery count')
    check(min(w.values())>=0,'negative recovery')
    return [w[k] for k in range(34)]
def memorytest():
    for n in range(12):
        w=exampleweights(n)
        T=responses(P,complete(w))
        D={}
        for t in (1,2,3):
            code=[[1,t,-1-t],[t+1,1,-2-t]]
            check(classify(code)=='separates','current code')
            for s in 'UV':
                q=mul(code,T[s+str(t)])
                for j in range(1,t):
                    memory=[[t,j,-n],[n-t,2*j,t+n]]
                    q=add(q,mul(memory,T[s+str(j)]))
                D[s+str(t)]=q
        check(causal_first(D)==w[0],'causal test')
    print('12 changing two-channel maps with causal memory. 408 initial coefficients recovered.')
def sectorcheck():
    # Centred projector is one explicit isometry on the contrast sector.
    H=add(eye(N),[[Q(1,N)]*N for _ in range(N)],-1)
    check(mul(H,H)==H and rank(H)==23,'contrast projector')
    J=H+[ [Q(0)]*N ]
    check(mul(tr(J),J)==H,'sector isometry')
    for B in complete(exampleweights(1)):
        A=add(times(eye(N),2),B,-1)
        Y=mul(mul(J,A),tr(J))
        check(mul(Y,J)==mul(J,A),'ReadAction')
        check(mul(mul(P,tr(J)),J)==mul(P,H),'port inverse')
    print('Centred sector rank, image inverse and three transport identities passed.')


def full_matrix(profiles):
    # Stacked response to the off-diagonal coefficients.
    return [[(int(v==i)-int(v==j))*(f[j]-f[i]) for i,j in edges]
            for f in profiles for v in range(N)]
def pairsolve(profiles,records):
    # records are 2 x 24 first-step differences or corrected responses.
    # No independence from the amplitudes assumed unless tests succeed.
    order=[3,5,6,7,8,4,11,9,10,0,1,2,13,12,20,19,18,17,14,15,16,21,22,23]
    live=set(range(N))
    for v in order:
        check(len(live.intersection(adj[v]))<=2,'graph peeling order')
        live.remove(v)
    known=solve(profiles,add(records,times(profiles,2)),order,{})
    check(len(known)==34,'pair is not separating by this order')
    check(mul(profiles,step(known))==add(records,times(profiles,2)),'responses do not agree')
    return [known[k] for k in range(34)]
def fullsolve(profiles,records):
    """Use exact elimination if a usable pair needs a different order."""
    system=full_matrix(profiles)
    r=rank(system)
    if r<34:
        check(rank([row+[v] for row,v in zip(system,sum(records,[]),strict=True)])==r,
              'inconsistent profile data')
        return dict(rank=r,nullity=34-r,scope='underdetermined on full coefficient space')
    try:
        w=pairsolve(profiles,records)
    except ValueError:
        aug=[row+[v] for row,v in zip(system,sum(records,[]),strict=True)]
        for j in range(34):
            k=next(k for k in range(j,len(aug)) if aug[k][j])
            aug[j],aug[k]=aug[k],aug[j]
            aug[j]=[Q(x,aug[j][j]) for x in aug[j]]
            for i in range(len(aug)):
                if i!=j and aug[i][j]:
                    aug[i]=vecadd(aug[i],aug[j],-aug[i][j])
        check(all(row[-1]==0 for row in aug[34:]),'inconsistent full-state data')
        w=[row[-1] for row in aug[:34]]
    check(mul(system,tr([w]))==tr([sum(records,[])]),'incorrect recovered response')
    return dict(rank=r,coefficients_or_differences=w)

def sectorrank(G):
    check(tr(G)==G and mul(G,G)==G,'expected an orthogonal projector')
    columns=full_matrix(G)
    # Each 24-row block gives full responses to one projected site input.
    compressed=[]
    for i in range(N):compressed.extend(mul(G,columns[N*i:N*(i+1)]))
    return dict(dimension=rank(G),full_action=rank(columns),compressed_action=rank(compressed))
def fulltest():
    profiles=[[Q(j**a)-Q(sum(i**a for i in range(N)),N) for j in range(N)]for a in [1,2]]
    r=[rank(full_matrix(profiles[:j])) for j in [1,2]]
    check(r==[23,34],'full-state response ranks')
    check(rank(full_matrix([profiles[0],vecadd(profiles[0],unit(23))]))<34,'independence alone')
    for n in range(12):
        w=vecadd(exampleweights(n)[0],exampleweights(n+1)[0],-1)
        obs=[[sum(w[k]*(f[u]-f[v]) for u,k in adj[v].items())for v in range(N)] for f in profiles]
        check(pairsolve(profiles,obs)==w,'two-probe result')
    G=add(eye(N),[[Q(1,N)]*N for _ in range(N)],-1)
    for H,d in [(G,(23,34,34)),(add(eye(N),G,-1),(1,0,0))]:
        check(tuple(sectorrank(H).values())==d,'sector ranks')
    print('Full signed observation. One and two real probe ranks:',r,'12 signed differences recovered.')

def run():
    fulltest()
    memorytest()
    sectorcheck()
    print('r19 (2.57) exact collision. Joint ER45 metric ranks:',metric())
    centered()
    codes=[canonical,[[2,1,-7],[1,2,-5]],[[1,3,-5],[4,1,-9]],[[0,1,-3],[1,0,-5]]]
    for code in codes:
        for n in range(12):
            w=exampleweights(n);B=complete(w)
            obs=responses(mul(code,P),B)
            w0,T=decode(code,obs)
            check(w0==w[0] and T==responses(P,B),'decoder comparison')
    print('48 exact schedule/code tests, 1,632 initial coefficients and 20,736 raw port entries recovered.')
    for b,c in product([Q(-3),Q(-1),Q(1),Q(2)],repeat=2):
        if b>0 or c>0:low_rank_witness(b,c)
    print('12 rank-two counterexamples. Input contrast reconstruction passed.')
    print('PASS. ER77 algebra only. Physical channel and native sector admission remain separate.')
def parse_matrix(A,n,m):
    check(type(A)==list and len(A)==n,'bad row count')
    check(all(type(r)==list and len(r)==m for r in A),'bad column count')
    check(all(type(v) in (str,int) for r in A for v in r),'use integers or rational strings')
    return [[Q(v) for v in r] for r in A]
def test(data):
    check(type(data)==dict and set(data) in ({'code'},{'code','observations'}),'code and optional observations')
    c=parse_matrix(data['code'],2,3)
    result={'classification':classify(c),'scope':'three specified ports, arbitrary ER76 control schedules'}
    if 'observations' in data:
        D=data['observations']
        check(type(D)==dict and set(D)==set('U1 V1 U2 V2 U3 V3'.split()),'six response matrices')
        w,T=decode(c,{k:parse_matrix(M,2,N) for k,M in D.items()})
        result.update(first_coefficients=w,raw_responses=T)
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--case',type=Path)
    g.add_argument('--example',action='store_true')
    g.add_argument('--basis',type=Path)
    g.add_argument('--causal',type=Path)
    g.add_argument('--full',type=Path)
    g.add_argument('--sector',type=Path)
    a=p.parse_args()
    if a.example:print(json.dumps(dict(code=canonical,observations=responses(mul(canonical,P),complete(exampleweights(0)))),default=str,indent=2))
    elif a.case:print(json.dumps(test(json.loads(a.case.read_bytes())),default=str,indent=2))
    elif a.sector:
        d=json.loads(a.sector.read_bytes())
        print(json.dumps(sectorrank(parse_matrix(d['projector'],N,N)),indent=2))
    elif a.full:
        d=json.loads(a.full.read_bytes())
        f=parse_matrix(d['profiles'],2,N)
        z=parse_matrix(d['records'],2,N)
        print(json.dumps(fullsolve(f,z),default=str,indent=2))
    elif a.causal:
        D=json.loads(a.causal.read_bytes())['observations']
        require_keys=set('U1 V1 U2 V2 U3 V3'.split())
        check(set(D)==require_keys,'expected six matrices')
        w=causal_first({k:parse_matrix(M,2,N) for k,M in D.items()})
        print(json.dumps(dict(first_coefficients=w,scope='conditional on current codes and causal port memory'),default=str,indent=2))
    elif a.basis:
        check(json.loads(a.basis.read_bytes())['edges']==list(map(list,edges)),'ER45 order')
        print('ER45 topology and order matched.')
    else:run()
