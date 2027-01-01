"""Exact observability on the saved projected graph. Physical timing is a separate requirement."""
from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction as F
import csv,hashlib,itertools

if not __debug__:raise SystemExit('Run with assertions')
path=Path(__file__).resolve().parents[1]/'input'/'all_steps.csv'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd'
T=defaultdict(dict)
stocks={}
with path.open(encoding='utf-8',newline='') as f:
    for row in csv.DictReader(f):
        q=row['phase_before']
        i=int(row['mark'])
        d=int(row['debit'])
        assert d in (0,3) and i not in T[q]
        c=tuple(map(int,row['stocks_before'].split()))
        assert stocks.setdefault(q,c)==c
        v=list(c)
        v[i]-=d
        v[i-1]+=d
        r=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
        assert stocks.setdefault(r,tuple(v))==tuple(v)
        # Index 0..5 = stock changes. Index 6..11 = marked-site flags.
        obs=tuple(z-y for z,y in zip(v,c))+tuple(int(i==k) for k in range(6))
        G=[v[k]+v[(k+1)%6] for k in range(6)]
        E=tuple(F(t,max(G)) for t in G)
        T[q][i]=(r,obs,E,d)
start='012012'
assert Counter(map(len,T.values()))=={1:18,2:45}
assert set(stocks)==set(T)
reachable={start}
for _ in T:
    reachable.update([r for q in tuple(reachable) for r,_,_,_ in T[q].values()])
assert reachable==set(T)
pool=(0,1,4,5,6,7,10,11)
needed=(1,6,7,10,11)
def read(obs,idx):return tuple(obs[k] for k in idx)
def decode(q,local):
    change,flag0,flag1,flag4,flag5=local
    for idx,flag in zip((0,1,4,5),(flag0,flag1,flag4,flag5)):
        if flag:return idx
    hidden=set(T[q])&{2,3}
    if len(hidden)==1:return next(iter(hidden))
    assert hidden=={2,3} and T[q][2][-1]==3
    return 2 if change>0 else 3
for q,choices in T.items():
    for i,(_,obs,_,_) in choices.items():assert decode(q,read(obs,needed))==i
print('PASS causal reconstruction on all 108 moves in 63 reachable phases, 45 branching and 18 forced.')

def history(word,q=start):
    data=[]
    for i in map(int,word):
        r,obs,E,d=T[q][i]
        data.append((obs,E,i,d))
        q=r
    return q,data

# Real-arithmetic archive settings, enclosed by outward rational rounding.
scale=2**128
def down(x):return F((x*scale)//1,scale)
def up(x):return -down(-x)
def corridor(data):
    J=L=U=(F(0),)*6
    for _,E,_,_ in data:
        J=[F(81,100)*j+e/10 for j,e in zip(J,E)]
        V=[F(11,100)+F(89,100)*h for h in L]
        W=[F(11,100)+F(89,100)*h for h in U]
        Z=[j+v for j,v in zip(J,V)]
        Y=[j+w for j,w in zip(J,W)]
        A=[(1+z/max(Y))/2 for z in Z]
        B=[min(1,(1+y/max(Z))/2) for y in Y]
        L=[down(F(603,1000)*v+F(297,1000)*a) for v,a in zip(V,A)]
        U=[up(F(603,1000)*w+F(297,1000)*b) for w,b in zip(W,B)]
    return L[5],U[5]

witnesses={
    1: ('104325542310','104325543210'),
    6: ('104322155403305211','104322155433005211'),
    7: ('104322150504332544131','104322150504332544311'),
    10:('1043221505043534211','1043221505043543211'),
    11:('10435542233102','10453542233102')}
def check_pair(x,y):
    q,A=history(x)
    r,B=history(y)
    assert len(A)==len(B) and q==r and T[q][0][-1]==3
    a,b=corridor(A)
    c,d=corridor(B)
    assert a>d or b<c
    return q,A,B,'+' if a>d else '-'
for k,(x,y) in witnesses.items():
    q,A,B,sign=check_pair(x,y)
    changed={i for i in pool if any(a[0][i]!=b[0][i] for a,b in zip(A,B))}
    assert changed=={k}
    assert sorted(x)==sorted(y)
    def paid(data):
        c=stocks[start]
        answer=[]
        for obs,E,i,d in data:
            c=tuple(w+z for w,z in zip(c,obs[:6]))
            if d:answer.append((i,d,c,E))
        return answer
    assert paid(A)==paid(B)
    print('PASS only',('C'+str(k) if k<6 else 'M'+str(k-6)),'differs. H5 sign',sign,'end',q,'paid-only same',paid(A)==paid(B))
assert set(witnesses)==set(needed)
print('PASS 5 necessary and sufficient raw channels among the 8 radius-one channels for unrestricted projected prefixes with next donor 0.')

# All suffixes in the unrestricted projected table, tested without imposing
# that the next mark is 0. Flags and signed changes refer to donor 0 only.
def suffix(q,n):
    if n==0:
        yield '',(),0 in T[q] and T[q][0][-1]==3
        return
    for i,(r,obs,_,_) in T[q].items():
        for word,key,flag in suffix(r,n-1):
            yield str(i)+word,(read(obs,(0,6)),)+key,flag
for n,total in ((1,108),(2,198)):
    count=0
    for q in T:
        alternatives=list(suffix(q,n))
        count+=len(alternatives)
        for (w,x,f),(z,y,g) in itertools.combinations(alternatives,2):
            if x==y:assert not f and not g
    assert count==total
    print('PASS',count,'path suffixes of length',n,': donor-only tail resolves next-0 availability and all tails that permit the next-0 payment.')
x,y=witnesses[7]
assert x[:-3]==y[:-3] and history(x[:-3])[0]=='022002'
assert x[-3:]=='131' and y[-3:]=='311'
# All eight channels except the site-1 flag matched above, so the donor
# cannot distinguish these last three marks with its own observations.
print('PASS sharp two-mark limit for reconstructing H5 from a donor-only tail.')

# Once-per-site subfamily. The first two chains enumerate both initial rounds.
phase=['012012','201201','120120']
chains=[('105','432'),('210','543'),('054','321')]
def orders(q,w=''):
    if len(w)==6:yield w
    else:
        for i,(r,_,_,_) in T[q].items():
            if str(i) not in w:yield from orders(r,w+str(i))
def letter(obs,k):
    if k==0:return int(obs[6] or obs[11] or obs[1]<0)
    if k==1:return int(obs[6] or obs[1]!=0)
    return int(obs[6] or obs[11] or obs[10])
rounds=[]
for k,(q,(left,right)) in enumerate(zip(phase,chains)):
    words=list(orders(q))
    assert len(words)==len(set(words))==20
    table=defaultdict(set)
    for w in words:
        r,data=history(w,q)
        assert r==phase[(k+1)%3]
        bits=[letter(obs,k) for obs,*_ in data]
        assert [b for b in bits if b]==[1]*3
        a,b=iter(left),iter(right)
        assert ''.join(next(a) if bit else next(b) for bit in bits)==w
        table[tuple(bits[:4])].add(tuple(z[1] for z in data))
    assert len(table)==14 and all(len(seq)==1 for seq in table.values())
    rounds.append(words)
print('PASS binary prefix decoder on all three synchronized phase families. Four letters determine six exposure samples.')
classes=defaultdict(set)
classes11=set()
for x,y in itertools.product(*rounds[:2]):
    q,A=history(x+y)
    assert q==phase[2] and T[q][0][-1]==3
    loc=tuple(read(obs,(1,6,11))for obs,*_ in A)
    classes[loc[:10]].add(tuple(z[1] for z in A))
    classes11.add(loc[:11])
assert len(classes)==280 and all(len(seq)==1 for seq in classes.values()) and len(classes11)==400
x,y='431052254130','431052254310'
assert x[:9]==y[:9] and x[9]!=y[9]
assert check_pair(x,y)[-1]=='+'
print('PASS 400 two-round words. Three raw channels through mark 10 determine H5(12), through mark 11 the entire word. Nine global marks cannot predict H5(12).')
