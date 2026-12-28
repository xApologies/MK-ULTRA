"""ER76. Three-update coefficient recovery on the ER45 diagnostic graph.
Python 3.10+ standard library. All tests are exact. No physical data inferred.
Run with no arguments for finite proofs and controls. --basis accepts the
ER45 --basis JSON. --certificate exports the finite proof. --example NAME
emits a test case. --case PATH compares two declared three-update schedules.
Use 34 nonnegative, speed-scaled edge coefficients per step in ER45 order,
as integers or rational strings. The two wave input slices vary independently.
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import json

def require(ok,msg):
    if not ok: raise ValueError(msg)

N=24
base=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=base+[(a+12,b+12) for a,b in base]+[(12,0),(14,2),(16,4),(15,1)]
ports=tuple(sorted({v for e in edges[-4:] for v in e}))
adj=[{} for _ in range(N)]
for k,(u,v) in enumerate(edges): adj[u][v]=adj[v][u]=k

def distances(p):
    d={p:0}
    q=deque([p])
    while q:
        v=q.popleft()
        for u in adj[v]:
            if u not in d:
                d[u]=d[v]+1
                q.append(u)
    require(len(d)==N,'disconnected control')
    return d
dist={p:distances(p) for p in ports}
def equations(S,depth=3):
    for p in S:
        for v in range(N):
            t=dist[p][v]
            if 1<=t<=depth:
                yield (t,p,v,tuple((u,k) for u,k in adj[v].items() if dist[p][u]==t-1))

def solve(S,data=None,depth=3):
    # Formal rounds need positive tails. Actual schedules use observed nonzero denominators.
    remaining=set(range(34))
    known={}
    proof=[]
    while remaining:
        batch={}
        for t,p,v,terms in equations(S,depth):
            coeff={k:(-data[t,p,u+N] if data is not None else 1) for u,k in terms}
            unknown={k for k,a in coeff.items() if k in remaining and a}
            if len(unknown)!=1: continue
            k,=unknown
            value=None
            if data is not None:
                rhs=data[t,p,v]-sum(a*known[j] for j,a in coeff.items() if j in known)
                value=Q(rhs,coeff[k])
                if k in batch: require(batch[k][0]==value,'inconsistent rows')
            if k not in batch:
                batch[k]=(value,dict(edge=k+1,step=t,port=p,source=v,
                                    row=[[u,j+1] for u,j in terms]))
        if not batch: break
        for k,(a,_) in batch.items(): known[k]=a
        proof.append([batch[k][1] for k in sorted(batch)])
        remaining-=set(batch)
    return known,proof

def criterion(S):
    S=set(S)
    return bool(({0,16}<=S or {4,12}<=S) and S & {1,2,14,15})

def lap(v):
    out=[0]*N
    for i,j in edges:
        out[i]+=v[i]-v[j]
        out[j]+=v[j]-v[i]
    return out
def signature(p):
    z=[int(i==p) for i in range(N)]
    return list(zip(z,lap(z),lap(lap(z))))
sig={p:signature(p) for p in ports}
def blind(S):
    return [k for k,(u,v) in enumerate(edges) if all(sig[p][u]==sig[p][v] for p in S)]
def certify():
    passed=Counter()
    failed=Counter()
    triples=[]
    for n in range(9):
        for S in combinations(ports,n):
            known,proof=solve(S)
            good=len(known)==34
            require(good==criterion(S)==(not blind(S)),'classification '+str(S))
            if good and n==3: triples.append(dict(ports=S,rounds=proof))
            (passed if good else failed)[n]+=1
    require([passed[i] for i in range(9)]==[0,0,0,8,28,36,24,8,1],'subset counts')
    require(len(solve(ports,depth=2)[0])<34,'two updates')
    rows=[]
    for uv in [(6,7),(19,20),(5,6),(18,19),(2,10)]:
        u,v=uv
        seen=[p for p in ports if sig[p][u]!=sig[p][v]]
        rows.append(dict(edge=uv,detecting_ports=seen))
    for n in range(9):
        for S in combinations(ports,n):
            require(criterion(S)==all(set(S)&set(row['detecting_ports']) for row in rows),'five witnesses')
    return dict(edge_order=edges,ports=ports,upper=triples,lower=rows,
                pass_by_size=[passed[i] for i in range(9)],fail_by_size=[failed[i] for i in range(9)])

def formal():
    # Expand the recurrence independently with one formal variable per edge per step.
    # A polynomial is a dict from sorted tuples of variable numbers to integer coefficients.
    def add(dest,src,scale=1,var=None):
        for m,a in src.items():
            j=m if var is None else tuple(sorted(m+(var,)))
            dest[j]+=scale*a
            if not dest[j]: del dest[j]
    def unit(i,j):
        return defaultdict(int,{():1} if i==j else {})
    rows={}
    for j in range(2*N):
        x=[unit(i,j) for i in range(N)]
        y=[unit(i+N,j) for i in range(N)]
        for t in range(3):
            z=[defaultdict(int) for _ in range(N)]
            for i in range(N):
                add(z[i],x[i],2)
                add(z[i],y[i],-1)
            for k,(a,b) in enumerate(edges):
                for u,v in [(a,b),(b,a)]:
                    add(z[u],x[v],1,34*t+k)
                    add(z[u],x[u],-1,34*t+k)
            y,x=x,z
            for p in ports:
                if dist[p][j%N]<=t+1: rows[t+1,p,j]=x[p]
                else: require(not x[p],'finite support')
    count=0
    for t,p,v,terms in equations(ports):
        check=defaultdict(int)
        add(check,rows[t,p,v])
        for u,k in terms:
            tail=rows[t,p,u+N]
            require(tail and all(a<0 and len(m)==t-1 and all(i>=34 for i in m) for m,a in tail.items()),'tail sign')
            add(check,tail,1,k)
        require(not check,'first arrival polynomial')
        count+=1
    return count

def trace(schedule):
    d={}
    for j in range(2*N):
        x=[int(i==j) for i in range(N)]
        y=[int(i+N==j) for i in range(N)]
        for t,row in enumerate(schedule,1):
            z=[2*a-b for a,b in zip(x,y)]
            for (a,b),w in zip(edges,row,strict=True):
                f=w*(x[a]-x[b])
                z[a]-=f
                z[b]+=f
            y,x=x,z
            for p in ports: d[t,p,j]=x[p]
    return d

def read(data):
    require(type(data)==dict and set(data)=={'ports','first','second'},'expected ports, first, second')
    S=data['ports']
    require(type(S)==list and S and all(type(p)==int and p in ports for p in S)
            and len(S)==len(set(S)),'use distinct ER45 ports')
    out=[]
    for name in ('first','second'):
        r=data[name]
        require(type(r)==list and len(r)==3,'three updates required')
        require(all(type(x)==list and len(x)==34 for x in r),'34 values per row')
        require(all(type(v) in (int,str) for x in r for v in x),'use exact quantities')
        m=[[Q(v) for v in x] for x in r]
        require(min(map(min,m))>=0,'negative strength')
        out.append(m)
    return S,*out
def compare(data):
    S,a,b=read(data)
    A,B=trace(a),trace(b)
    rec=[]
    for table,seq in [(A,a),(B,b)]:
        known,_=solve(S,table)
        require(all(seq[0][k]==v for k,v in known.items()),'recovery')
        rec.append({str(k+1):str(known[k]) for k in sorted(known)})
    witness=None
    for t,p,j in product(range(1,4),S,range(2*N)):
        z=A[t,p,j]-B[t,p,j]
        if z:
            witness=dict(update=t,port=p,input_site=j%N,input_slice='current' if j<N else 'previous',
                         first_minus_second=str(z))
            break
    return dict(scope='three updates on two supplied wave-independent graph schedules only',
                equal_port_response=witness is None,first_difference=witness,
                first_coefficients_equal=a[0]==b[0],
                positive_later_rows=all(x>0 for s in (a,b) for r in s[1:] for x in r),
                recovered_first_by_edge=rec)

names=['delayed','hidden','moving','unchanged','blocked']
def example(name):
    # Dimensionless algebraic controls only. Exact tests above are uniform in all coefficients.
    a=[['1/9']*34 for _ in range(3)]
    b=[r.copy() for r in a]
    S=[0,2,16]
    if name=='delayed': b[0][6]='2/9'
    if name=='hidden': S=[0,16]; b[0][10]='2/9'
    if name=='moving':
        for k in range(34):
            for t in range(3):
                a[t][k]=str(Q(k+1+t,400))
                b[t][k]=str(Q(35-k+t,400))
    if name=='blocked':
        b[0][6]='2/9'
        S=list(ports)
        for m in (a,b):
            # Break paths to the two nearest ports at different updates.
            m[1][5]='0'
            m[2][8]='0'
    return dict(ports=S,first=a,second=b)
def test():
    proof=certify()
    print('256 port subsets. Successful by size:',proof['pass_by_size'])
    print('Eight minimal triples. Five hidden-edge witnesses cover every failure.')
    print(formal(),'first-arrival identities checked by formal expansion with 102 variables.')
    example_data=example('moving')
    for scenario in read(example_data)[1:]:
        observed=trace(scenario)
        for tr in proof['upper']:
            rec,_=solve(tr['ports'],observed)
            require(len(rec)==34 and all(v==scenario[0][k] for k,v in rec.items()),'schedule')
    print('544 scalar recoveries on two changing schedules with all eight triples.')
    for name,want in zip(names,[3,0,1,0,0]):
        result=compare(example(name))
        w=result['first_difference']
        require((w['update'] if w else 0)==want,name)
    for raw in read(example('blocked'))[1:]:
        for r in raw:
            seen={0}
            for _ in range(N):
                for w,(a,b) in zip(r,edges):
                    if w and (a in seen or b in seen): seen.update((a,b))
            require(len(seen)==N,'disconnected blocked example')
    case=example('delayed')
    case['ports']=list(ports)
    require(compare(case)['first_difference']['update']==3,'all-port delay')
    for k,bad in [('ports',[0,0]),('ports',[9]),('ports',[]),('first',[]),
                  ('second',[[1]*33]*3),('second',[[-1]*34]*3),('second',[[0.2]*34]*3)]:
        data=example('delayed')
        data[k]=bad
        try:read(data)
        except ValueError:continue
        raise ValueError('invalid case accepted')
    print('PASS. ER76 five cases and seven input rejections. No native admission or readout inferred.')

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--basis',type=Path)
    g.add_argument('--certificate',action='store_true')
    g.add_argument('--example',choices=names)
    g.add_argument('--case',type=Path)
    a=p.parse_args()
    if a.basis:
        b=json.loads(a.basis.read_bytes())
        require(b['edges']==list(map(list,edges)),'ER45 graph differs')
        print('Matched ER45, all 34 edges and their order.')
    elif a.certificate: print(json.dumps(certify(),indent=2))
    elif a.example: print(json.dumps(example(a.example),indent=2))
    elif a.case: print(json.dumps(compare(json.loads(a.case.read_bytes())),indent=2))
    else: test()
