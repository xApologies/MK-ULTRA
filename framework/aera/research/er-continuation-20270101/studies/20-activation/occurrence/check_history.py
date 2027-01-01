"""Exact checks of the paired History, projected order and six-cut D2 necessary tests."""
from collections import Counter,deque
from csv import DictReader
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
from pathlib import Path
from fractions import Fraction

if not __debug__:raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parent
J=tuple(range(6))
start=(0,4,2,0,4,2)
def read(name,sha):
    p=root.parent/'input'/name
    assert sha256(p.read_bytes()).hexdigest()==sha
    with p.open(newline='') as f:return list(DictReader(f))
sites=read('joint_history.csv','34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0')
paths=read('strand_history.csv','8ab00acb4840cfe1aa6749eabb357e0e69f05e901abe99662042b191b558de04')
marks=read('all_steps.csv','1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd')
site={(int(r['j']),int(r['n'])):r for r in sites}
path={(int(r['label']),int(r['n'])):r for r in paths}
assert len(site)==len(sites)==108 and len(path)==len(paths)==648
def opposite(x):return (x+3)%6
def sym(x):return x[:3]==x[3:]
def field(q):return tuple((2,1,-1,-2,-1,1)[v] for v in q)
def gaps(f):return tuple(f[j]-f[(j+1)%6] for j in J)
def advance(q,j,p):return tuple((v-(i==j))%p for i,v in enumerate(q))
def rho(q):return tuple(v%3 for v in q)
def parse(w):return tuple(map(int,w.split()))
for n in range(18):
    for j in J:
        a,b=site[j,n],site[opposite(j),n]
        assert all(a[k]==b[k] for k in a if k!='j')
        q=(-2*j-n)%6
        assert int(a['Z_angle_mod6'])==q and int(a['H_over_h'])==field([q])[0]
        assert (a['bond_to_jplus1']=='low')==((j-n)%3==1)
    for i in range(36):
        a,b=path[i,n],path[i^1,n]
        assert all(opposite(int(a[k]))==int(b[k]) for k in ('j','arrival_j'))
        assert all(a[k]==b[k] for k in a if k not in ('j','arrival_j','label'))
        assert (i//2+n)%3==((i^1)//2+n)%3
        assert int(a['arrival_j'])==(int(a['j'])-(a['move_or_wait']=='M'))%6
        if n:assert a['j']==path[i,n-1]['arrival_j']
print('PASS paired site and strand records. All 18 paired paths agree in ordered motions, angles and three-way classes.')

# Reconstruct allowed marks on this particular comparison, including their silent advances.
moves={};stock={};pending={}
for r in marks:
    z=tuple(map(int,r['phase_before']))
    c=parse(r['stocks_before']);s=parse(r['pending_before'])
    assert stock.setdefault(z,c)==c and pending.setdefault(z,s)==s
    j=int(r['mark']);t=advance(z,j,3)
    assert j not in moves.setdefault(z,{})
    moves[z][j]=t
assert (len(moves),len(marks))==(63,108)
for r in marks:
    z=tuple(map(int,r['phase_before']))
    x=rho(start)
    for m in parse(r['input_word']):x=moves[x][m]
    assert x==z
    j,d=int(r['mark']),int(r['debit']);t=moves[z][j]
    c=list(stock[z]);c[j]-=d;c[j-1]+=d
    assert tuple(c)==stock[t] and parse(r['pending_after'])==pending[t]
    assert d in (0,3) and (d==0)==(j in pending[z])
    assert moves[z[3:]+z[:3]][opposite(j)]==t[3:]+t[:3]

# Number the endpoints of the weak link in the NEXT synchronized layer as a,a+1.
for n in range(18):
    q=tuple((v-n)%6 for v in start)
    a=(n+2)%6;b=opposite(a)
    def orders():
        for word in permutations(J):
            z=rho(q)
            for j in word:
                if j not in moves[z]:break
                z=moves[z][j]
            else:
                assert z==rho(tuple((v-1)%6 for v in q))
                yield word
    H=set(orders())
    def relative(w,k,offsets):return tuple((i-k)%6 for i in w if (i-k)%6 in offsets)
    def tag(w,k):return w.index((k-1)%6)<w.index((k+2)%6)
    ideal={w for w in permutations(J) if all(relative(w,k,(0,1,2))==(2,1,0) for k in (a,b))}
    assert H==ideal and len(H)==20
    assert sum(tag(w,a) for w in H)==10
    for w in H:
        assert tag(w,a)!=tag(w,b)
        assert relative(w,a,(0,1))==relative(w,b,(0,1))
        assert relative(w,a,(5,0,1,2))!=relative(w,b,(5,0,1,2))
        assert tuple(map(opposite,w)) in H
        # Preserve the archived holders and movers as GIVEN sets, with no readmission inferred.
        pos={i:int(path[i,n]['j']) for i in range(36)}
        z=rho(q)
        for j in w:
            team=[i for i in pos if int(path[i,n]['j'])==j and path[i,n]['move_or_wait']=='M']
            assert len(team)==(0 if j in pending[z] else 3)
            assert all(pos[i]==j for i in team)
            for i in team:pos[i]=(j-1)%6
            z=moves[z][j]
            assert tuple(Counter(pos.values())[j] for j in J)==stock[z]
        assert all(pos[i]==int(path[i,n]['arrival_j']) for i in pos)
print('PASS all synchronized layers. Twenty shuffles per phase, ten of either precedence. A four-site ordered reading separates the antipodes.')

# The live phase lift is conditional. Both sign sheets come from the signed initial phase.
G={};todo=deque([start])
while todo:
    q=todo.popleft()
    if q in G:continue
    G[q]={}
    for j,t in moves[rho(q)].items():
        r=advance(q,j,6)
        assert rho(r)==t
        G[q][j]=r
        todo.append(r)
F={q:field(q) for q in G}
assert (len(G),sum(map(len,G.values())),len(set(F.values())))==(126,216,126)
assert Counter(gaps(F[q]).count(0) for q in G)=={0:60,1:60,2:6}
orbit={tuple((v-n)%6 for v in start) for n in range(6)}
assert {q for q in G if gaps(F[q]).count(0)==2}==orbit
assert len({q for q in G if not sym(q)})==108
assert all(sym(q)==sym(F[q])==sym(tuple(d%6 for d in gaps(q))) for q in G)
assert sum(sym(stock[rho(q)]) and not sym(q) for q in G)==12
def go(w):
    q=start
    for j in w:q=G[q][j]
    return q
q,r=(go((1,4,0,3,j)) for j in (2,5))
assert F[q]==(1,-2,1,1,-2,-1) and F[r]==(1,-2,-1,1,-2,1)
assert stock[rho(q)]==stock[rho(r)]==(5,5,8,5,5,8)
assert gaps(F[q])[2]==gaps(F[r])[5]==0
assert 2 not in pending[rho(q)] and 2 in pending[rho(r)]
print('PASS 126 reachable signed phases. Six have two zero gaps. Twelve have symmetric stocks and asymmetric phases.')

# Return None if there is no nonnegative solution. Otherwise report every forced
# R_j^2, writing None in any coordinate left free by the individual field equation.
@lru_cache(None)
def weights(a,b,c):
    Z=[3*(2*y-x-z) for x,y,z in zip(F[a],F[b],F[c])]
    if sum(Z):return None
    g=gaps(F[b]);d=[sum(Z[:j+1]) for j in J]
    roots={-d[j] for j in J if g[j]==0}
    if len(roots)>1:return None
    assert min(g)<0<max(g)
    lo=max(-d[j] for j in J if g[j]>0)
    hi=min(-d[j] for j in J if g[j]<0)
    if lo>hi:return None
    if roots:
        t=next(iter(roots))
        if not lo<=t<=hi:return None
    elif lo==hi:t=lo
    else:return (None,)*6
    return tuple(Fraction(d[j]+t,g[j]) if g[j] else None for j in J)

def classify(w):
    W=[weights(*w[i:i+3]) for i in range(4)]
    for j in J:
        for i in (0,1):
            x,y,z=(v[j] for v in W[i:i+3])
            if y==0 and None not in (x,z) and x!=z:return 'zero'
    for j in J:
        if tuple(v[j] for v in W)==(0,3,3,0):
            p,q=(gaps(F[b])[j]**2 for b in w[2:4])
            if (p,q)==(9,4):return 'unequal'
    return 'kept'
def classify_windows(T):
    W=[(q,r) for q in G for r in T[q]]
    numbers=[]
    for depth in range(3,7):
        W=[w+(p,) for w in W for p in T[w[-1]] if weights(w[-2],w[-1],p) is not None]
        numbers.append(len(W))
    counts=Counter(classify(w) for w in W)
    return numbers,counts,{w for w in W if classify(w)=='kept'}
expected={tuple(tuple((v-n)%6 for v in q) for n in range(6)) for q in orbit}
T={q:{q} for q in G}
union={q:set() for q in G}
for k in range(1,7):
    T={q:{s for r in T[q] for s in G[r].values()} for q in G}
    for q in G:union[q].update(T[q])
    nums,counts,wins=classify_windows(T)
    if k<6:assert not wins and nums[2]==0
    else:assert wins==expected and counts=={'kept':6,'zero':36,'unequal':12}
    print('PASS fixed spacing',k,'force-compatible window counts for 3 through 6 fields',nums)
nums,counts,wins=classify_windows(union)
assert nums==[786,378,342,366] and counts=={'kept':6,'zero':348,'unequal':12} and wins==expected
print('PASS variable spacing 1 to 6. From 366 six-cut candidates, 348 fail zero return, 12 fail equal shared factor. Six reference phases remain.')
