"""ER78. Exact scalar graph and projection certificates, Python 3.10+.
No arguments runs the finite checks. Add --exhaustive for all eight-star sets.
--basis FILE checks the ER45 --basis topology, --demo emits input for --readings FILE.
--readings FILE expects {"waves": [A,B,C]} in contact order (12,0),(14,2),(16,4).
Each run has four rows of 24 values at times 0..3. Time -1 is zero. The starting
row is any nonzero multiple of the indicated contact difference. This option
checks the static symmetric scalar recurrence, all internal links positive.
--sector FILE takes {"projector":G, "changes":[...], "reference":[...]}.
--profiles FILE substitutes "profiles": [rows of length 24] for "projector".
This tests only their span. Optional reference and changes work as above.
G is a 24x24 rational orthogonal projector. Optional reference is a 34-vector
of nonnegative StepWeight entries. Optional changes are 34-vectors of signed
differences in ER45 order, not a statement of physical admission.
Use integers or rational strings for all data. No third-party imports or fit.
"""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from pathlib import Path
import argparse,json

def require(ok,msg):
    if not ok: raise ValueError(msg)

N=24
V=range(N)
rim=[(i,(i+1)%9) for i in range(9)]
base=rim+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
contacts=[(12,0),(14,2),(16,4),(15,1)]
edges=base+[(i+12,j+12) for i,j in base]+contacts
ids=range(len(edges))
adj=[{} for i in V]
for k,(i,j) in enumerate(edges):
    adj[i][j]=adj[j][i]=k
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
I=eye(N)
inc=[[int(i==u)-int(i==v) for i in V] for u,v in edges]
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def norm2(x):return dot(x,x)
def tr(M):return list(map(list,zip(*M,strict=True)))
def mul(M,R):
    r=tr(R)
    return [[dot(x,y) for y in r] for x in M]
def add(x,y,c=1):return [a+c*b for a,b in zip(x,y,strict=True)]
def shift(X,Y,c):return [add(x,y,c) for x,y in zip(X,Y,strict=True)]
def rank(rows):
    piv={}
    for row in rows:
        x=list(row)
        for i in range(len(x)):
            v=x[i]
            if v:
                if i in piv:x=add(x,piv[i],-v)
                else:
                    piv[i]=[Q(a,v) for a in x]
                    break
    return len(piv)
def apply(w,f):
    y=[0]*N
    for a,(i,j) in zip(w,edges,strict=True):
        u=a*(f[i]-f[j]);y[i]+=u;y[j]-=u
    return y
def matrix(w):return [apply(w,r) for r in I]
def traces(w,starts=(30,31,32)):
    rec=[]
    for k in starts:
        x=inc[k];p=[0]*N;rows=[x]
        for _ in range(3):
            p,x=x,add(add(add(x,x),p,-1),apply(w,x),-1)
            rows.append(x)
        rec.append(rows)
    return rec
def vec(x,n):
    require(type(x)==list and len(x)==n and all(type(a) in (int,str) for a in x),'invalid rational row')
    return [Q(a) for a in x]
def mat(x,n,m):
    require(type(x)==list and len(x)==n,'invalid matrix')
    return [vec(r,m) for r in x]
def coverage():
    # Count walks with stays from either endpoint. Exactly one excludes cancellation.
    got={}
    for t in range(3):
        for k in (30,31,32):
            counts=list(map(abs,inc[k]))
            for _ in range(t):
                counts=[counts[i]+sum(counts[j] for j in adj[i]) for i in V]
            for i in V:
                if not counts[i] and sum(counts[j] for j in adj[i])==1:
                    j=next(u for u in adj[i] if counts[u])
                    got.setdefault(adj[i][j],(t,k,j,i))
    require(set(got)==set(ids)-{30,31,32},'edge coverage')
    require(Counter(t for t,*_ in got.values())=={0:18,1:11,2:2},'round sizes')
    return got
def recover(runs):
    w=[None]*34
    for k,(t,c,j,i) in coverage().items():
        x=runs[c-30]
        require(x[t][i]==0 and x[t][j]!=0 and all(x[t][u]==0 for u in adj[i] if u!=j),'front condition')
        w[k]=Q(x[t+1][i]+(x[t-1][i] if t else 0),x[t][j])
    for k in (30,31,32):
        i,j=edges[k]
        x,y=runs[k-30][:2]
        require(x[i] and x==[x[i]*v for v in inc[k]],'mismatched initial wave')
        internal=sum(w[q] for u,q in adj[i].items() if u!=j)
        w[k]=Q(2*x[i]-y[i]-internal*x[i],2*x[i])
    require(min(w[:30])>0 and min(w[30:])>=0,'invalid support or signs')
    for run in runs:
        p=[0]*N
        for x,y in zip(run,run[1:]):
            require(add(add(add(x,x),p,-1),apply(w,x),-1)==y,'recurrence mismatch')
            p=x
    return w
def pair_counterexamples():
    # Equal coefficients are a symbolic common factor. Every zero moment
    # is preserved on multiplying the entire reference by any positive scalar.
    pairs=list(combinations(range(4),2))
    missed=[(5,6),(2,10),(5,6),(7,8),(5,6),(9,10)]
    for (i,j),(a,b) in zip(pairs,missed,strict=True):
        e=adj[a][b]
        w=[1]*34
        for k in (30+i,30+j):
            f=inc[k]
            for _ in range(3):
                require(f[a]==f[b],'nonzero moment')
                f=apply(w,f)
        t=w.copy();t[e]+=1
        require(traces(w,[30+i,30+j])==traces(t,[30+i,30+j]),'counterexample failed')
        require(traces(w)!=traces(t),'three-input distinction')
    w=[1]*34;t=w.copy();t[adj[6][7]]+=1
    require([x[:3] for x in traces(w,range(30,34))]==[x[:3] for x in traces(t,range(30,34))],'two-step limit')

def gram(G):
    M=mul(inc,tr(inc));K=mul(mul(inc,G),tr(inc))
    F=[[a*b for a,b in zip(x,y)] for x,y in zip(M,K)]
    C=[[b*b for b in row] for row in K]
    return F,C,shift(F,C,-1)
def quadratic(M,x):return dot(x,[dot(row,x) for row in M])
def span_projector(profiles):
    """Exact projector without square roots or assumptions about independence."""
    B=[]
    for row in profiles:
        x=list(row)
        for y in B:
            x=add(x,y,-Q(dot(y,x),norm2(y)))
        if any(x):B.append(x)
    P=[[sum(Q(y[i]*y[j],norm2(y)) for y in B) for j in V] for i in V]
    require(rank(P)==len(B) and all([dot(r,x) for r in P]==x for x in profiles),'span projection')
    return P

def sector(G,changes=(),reference=None):
    require(tr(G)==G and mul(G,G)==G,'not a real orthogonal projector')
    F,C,L=gram(G)
    loss=[norm2(add(inc[k],[dot(r,inc[k]) for r in G],-1)) for k in range(30,34)]
    out=dict(dimension=rank(G),full_action=rank(F),compressed_action=rank(C),
             leakage_rank=rank(L),contact_residual_squared=loss)
    out['three_projected_squared_sum']=6-sum(loss[:3])
    out['three_profiles_in_span']=not any(loss[:3])
    if reference is not None:
        require(min(reference)>=0,'negative reference')
        out.update(internal_positive=min(reference[:30])>0,
                   reference_preserves_sector=quadratic(L,reference)==0)
        out['three_contact_certificate']=out['internal_positive'] and out['reference_preserves_sector'] and not any(loss[:3])
    if changes:
        out['changes']=[dict(full_squared=quadratic(F,z),compressed_squared=quadratic(C,z),
                  leakage_squared=quadratic(L,z)) for z in changes]
        out['change_span']=rank(changes)
        out['full_on_span']=rank(mul(mul(changes,F),tr(changes)))
        out['compressed_on_span']=rank(mul(mul(changes,C),tr(changes)))
    return out
def parity():
    # Color refinement bounds all permutations. Connected internal edges couple the flips.
    cols=[0]*24
    for n in (3,7,10,12):
        labels=[(cols[i],tuple(sorted(cols[j] for j in adj[i]))) for i in V]
        keys=sorted(set(labels));require(len(keys)==n,'pair refinement')
        cols=[keys.index(x) for x in labels]
    require(all(cols.count(c)==2 for c in cols),'pair size')
    s=[next(j for j in V if j!=i and cols[j]==cols[i]) for i in V]
    require(s[:12]==[16,15,14,13,12,20,19,18,17,23,22,21],'exchange')
    for i,j in base:
        require(j in adj[i] and s[j] in adj[s[i]] and s[j] not in adj[i] and j not in adj[s[i]],'orientation locking')
    o=[adj[s[i]][s[j]] for i,j in edges]
    groups=sorted({tuple(sorted({k,l})) for k,l in enumerate(o)})
    require(len(groups)==18 and [g for g in groups if len(g)==1]==[(31,),(33,)],'orbit structure')
    T=[[int(i in g) for i in ids] for g in groups]
    for sign,want in [(1,(32,16,16)),(-1,(34,18,18))]:
        G=[[Q(int(i==j)+sign*int(s[i]==j),2) for j in V] for i in V]
        ans=sector(G,T)
        require(ans['dimension']==12 and ans['change_span']==18,'sector size')
        require((ans['full_action'],ans['compressed_action'],ans['full_on_span'])==want,'parity ranks')
        require(ans['compressed_on_span']==want[-1] and all(v['leakage_squared']==0 for v in ans['changes']),'invariance')
        yield G,T,ans

def row_rank(profiles):
    return rank([[s*(f[u]-f[v]) for d,(u,v) in zip(inc,edges) for s in (d[i],)]
                 for f in profiles for i in V])
def label_tests():
    A=[0,1,0,1,2,0,1,0,1,1,2,0]
    C=A+[(i+1)%3 for i in A]
    require(row_rank([[int(i==j) for i in C] for j in (1,2)])==34,'three rows')
    A=[3,2,0,2,1,2,0,1,0,2,1,0]
    bits=A+[3-i for i in A]
    rows=[[1-2*((i>>j)&1) for i in bits] for j in (0,1)]
    require(row_rank(rows)==34 and row_rank([rows[0],rows[0]])<=23,'four response rows')
    # The obstruction on three labels with a transposition is already local.
    from itertools import product
    for c in product(range(3),repeat=5):
        x=list(c)+[0]*7+[2-i for i in c]+[0]*7
        if any(x[i]==x[j] for i,j in contacts+rim[:4]):continue
        require(any(len({x[i] for i in loop})==2 for loop in
                    [(0,1,2,14,13,12),(2,3,4,16,15,14)]),'involution test')

centers=(4,6,8,10,14,15,18,20,21)
def connected(S):
    chosen=set(S);seen={0}
    for _ in V:
        grow=seen.union(*(set(adj[i]) if i in chosen else chosen.intersection(adj[i]) for i in seen))
        if grow==seen:break
        seen=grow
    return len(seen)==24
def starproof():
    require(connected(centers),'disconnected nine stars')
    parent={p:p for p in combinations(V,2)}
    def leader(i,j):
        x=tuple(sorted((i,j)))
        while x!=parent[x]:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    for i in centers:
        for j in adj[i]:
            for u in V:
                if u!=i and u not in adj[i]:
                    parent[leader(u,i)]=leader(u,j)
    hist=Counter(leader(*p) for p in parent)
    main,number=hist.most_common(1)[0]
    require(number==270 and len(hist)==7,'star exterior equalities')
    for i,j,k in [(8,0,7),(4,3,5),(10,9,2),(14,15,13),(18,17,19),(21,23,12)]:
        require(i in centers and j in adj[i] and k in adj[i] and
                leader(i,k)==leader(j,k)==main and leader(i,j)!=main,'leaf equation')
        parent[leader(i,j)]=main
    require(len({leader(*p) for p in parent})==1,'star commutant')
def eight():
    count=0;linked=0
    closed=[(1<<i)+sum(1<<j for j in adj[i]) for i in V]
    allsites=(1<<N)-1
    for c in combinations(V,8):
        count+=1
        a,b,d,e,f,g,h,j=c
        if closed[a]|closed[b]|closed[d]|closed[e]|closed[f]|closed[g]|closed[h]|closed[j]!=allsites:continue
        if not connected(c):continue
        linked+=1
        require(any(sum(j not in c and sum(k in c for k in adj[j])==1 for j in adj[i])>=2 for i in c),'no shared leaves')
    require((count,linked)==(735471,152),'eight centers')
    print('Eight-star subsets:',count,'connected:',linked,'all connected cases have sibling leaves.')
def seed_check():
    w=[1]*34
    seeds=inc[30:33];profiles=[]
    for r,n in enumerate((21,32,34)):
        profiles.extend(seeds)
        require(rank(profiles)==3*(r+1) and row_rank(profiles)==n,'depth certificate')
        seeds=[apply(w,x) for x in seeds]
    for x in [inc[i] for i in (30,32)]:
        require(dot(x,apply(w,apply(w,inc[31])))==2,'two-step contact overlap')
    for t in range(12):
        w=[Q(1+(j*(t+1)+t*t+3*j*j)%41,317) if j<30 or (t+j)%3 else Q(0) for j in ids]
        rec=traces(w)
        rec=[[[v*(i+2) for v in x] for x in r] for i,r in enumerate(rec)]
        require(recover(rec)==w,'recovery')
    return w
def transport_check():
    # Optional equal-dimensional isometric extension using exact signed rotations.
    # No identification with the native tensor generator is made.
    def rot(x,q):
        a,b=x
        return ((a,b),(-b,a),(-a,-b),(b,-a))[q%4]
    def plus(x,y,c=1):return tuple(add(x,y,c))
    zero=(0,0)
    for trial in range(4):
        w=[Q(1+(k+trial)%31,197) for k in ids]
        T=[(j+trial)%4 for j in ids]
        runs=[]
        for k in (30,31,32):
            i,j=edges[k]
            x=[zero]*N;p=x.copy()
            x[j]=(1,2)
            x[i]=rot(x[j],T[k]+1)
            z=[x]
            for t in range(3):
                y=[plus(plus(u,u),v,-1) for u,v in zip(x,p)]
                for e,(a,b) in enumerate(edges):
                    y[a]=plus(y[a],plus(rot(x[b],T[e]),x[a],-1),w[e])
                    y[b]=plus(y[b],plus(rot(x[a],-T[e]),x[b],-1),w[e])
                z.append(y);p,x=x,y
            runs.append(z)
        for k,(t,h,j,i) in coverage().items():
            x=runs[h-30]
            require(x[t][i]==zero and norm2(x[t][j])>0 and
                    norm2(x[t+1][i])==w[k]**2*norm2(x[t][j]),'transported front')
        for k in (30,31,32):
            i,j=edges[k];x,y=runs[k-30][:2]
            z=plus(plus(x[i],x[i]),y[i],-1)
            z=plus(z,x[i],-sum(w[l] for u,l in adj[i].items() if u!=j))
            require(Q(norm2(z),2*dot(z,x[i]))==w[k],'contact residual')
def run(exhaustive):
    seed_check();pair_counterexamples();transport_check()
    print('Three contacts: cumulative ranks 21, 32, 34. Recovered 408 scalar coefficients.')
    print('Six two-contact collisions and the two-step obstruction passed. Four transported checks passed.')
    for name,(_,_,q) in zip(('even','odd'),parity()):
        print('Exchange',name,'sector dimension',q['dimension'],'invariant change rank',q['full_on_span'],'of 18.')
    H=[[Q(1,N) for k in V] for j in V]
    for G,n in [(H,0),(shift(I,H,-1),34)]:
        ans=sector(G,reference=[1]*34)
        require(ans['full_action']==ans['compressed_action']==n and ans['three_contact_certificate']==bool(n),'reference rank')
    p=span_projector(inc[30:33]+[inc[31]])
    ans=sector(p,reference=[1]*34)
    require(ans['three_profiles_in_span'] and not ans['reference_preserves_sector'],'membership is not invariance')
    require(sector(span_projector(inc))['three_projected_squared_sum']==6,'full contrast membership')
    starproof();label_tests()
    print('Nine-star certificate and response-label tests passed.')
    if exhaustive:eight()
    print('PASS. Finite conditional mathematics only. Physical admission remains separate.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    opts=ap.add_mutually_exclusive_group()
    for k in ('readings','sector','basis','profiles'):opts.add_argument('--'+k,type=Path)
    opts.add_argument('--demo',action='store_true')
    opts.add_argument('--exhaustive',action='store_true')
    args=ap.parse_args()
    if args.demo:print(json.dumps({'waves':traces([Q(j+1,200) for j in ids])},default=str,indent=2))
    elif args.basis:
        require(json.loads(args.basis.read_bytes())['edges']==[list(e) for e in edges],'edge order')
        print('Exact ER45 edge order matched.')
    elif args.readings:
        data=json.loads(args.readings.read_bytes())['waves']
        require(len(data)==3,'need three contact runs')
        print(json.dumps({'StepWeight':recover([mat(z,4,N) for z in data]),'edges':edges},default=str,indent=2))
    elif args.sector or args.profiles:
        data=json.loads((args.sector or args.profiles).read_bytes())
        if args.profiles:
            require(type(data['profiles'])==list and data['profiles'],'expected at least one profile')
            G=span_projector([vec(row,N) for row in data['profiles']])
        else:G=mat(data['projector'],N,N)
        print(json.dumps(sector(G,[vec(x,34) for x in data.get('changes',[])],
                 vec(data['reference'],34) if 'reference' in data else None),default=str,indent=2))
    else:run(args.exhaustive)
