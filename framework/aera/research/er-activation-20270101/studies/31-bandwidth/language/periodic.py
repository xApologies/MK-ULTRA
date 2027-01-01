"""Conditional extension by the 18 recorded site-action lists repeated cyclically."""
from pathlib import Path
from collections import deque,defaultdict,Counter
import io,contextlib,runpy
if not __debug__:raise RuntimeError('Assertions required')
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(Path(__file__).with_name('check_language.py')))
edges,stock,teams,pos,sites,start,last,U=[g[k] for k in 'edges stock teams pos sites start last U'.split()]
assert pos[last]==pos[start]
states={start:pos[start]}
todo=deque([start])
T={}
def phase(u):return ''.join(str((j-k)%3) for j,k in enumerate(u))
while todo:
    u=todo.popleft()
    a=states[u]
    q=phase(u)
    assert tuple(a.count(i) for i in sites)==stock[q]
    T[u]={}
    for j,(d,z) in edges[q].items():
        m=frozenset(teams[j,u[j]])
        assert len(m)==d and all(a[t]==j for t in m)
        b=tuple((i-(t in m))%6 for t,i in enumerate(a))
        v=tuple((x+(k==j))%18 for k,x in enumerate(u))
        assert phase(v)==z
        if v not in states:
            states[v]=b
            todo.append(v)
        assert states[v]==b
        T[u][j]=(m,v)
print('PASS conditional cyclic lift, states',len(states),'arcs',sum(map(len,T.values())))
def visible(u,path=()):
    assert u not in path
    for j,(team,v) in T[u].items():
        if team:yield (j,team),v
        else:yield from visible(v,path+(u,))
V={u:set(visible(u)) for u in T}
def parts(tag):
    ans={u:0 for u in T}
    n=0
    while True:
        n+=1
        palette={};new={}
        for u in T:
            letters=defaultdict(set)
            for (j,team),v in V[u]:
                letters[(j,team) if tag else j].add(ans[v])
            assert all(len(group)==1 for group in letters.values())
            key=ans[u],frozenset((l,next(iter(group))) for l,group in letters.items())
            new[u]=palette.setdefault(key,len(palette))
        if len(set(ans.values()))==len(palette):return new,n
        ans=new
def paid(u):return tuple(sum(bool(teams[j,n]) for n in range(x))%12 for j,x in enumerate(u))
for j in sites:assert sum(bool(teams[j,n]) for n in range(18))==12
for tag in (False,True):
    C,n=parts(tag)
    print('tagged',tag,'classes',len(set(C.values())),'depth to stability',n,'paired classes',len({(C[u],paid(u)) for u in T}),'counter classes',len(set(map(paid,T))))
    assert len({C[u] for u in U})==1
print('PASS both silent branches and the rejoined state have identical paid continuations, with or without the supplied cyclic mover names.')

assert len(T)==378 and sum(map(len,T.values()))==648
assert len(set(C.values()))==len({(C[u],paid(u)) for u in T})==len(set(map(paid,T)))==180
assert len(set(parts(False)[0].values()))==15
# Whole-site count shifts of three are a single simultaneous renaming per shift.
from itertools import combinations
ref=g['ref']
def sig(i,t):
    r=ref[i,t%18]
    return (r['j'],r['arrival_j'],r['move_or_wait'],r['delta_angle_sixths'])
def perm(k):
    p={}
    for i in range(36):
        p[i],=[j for j in range(36) if all(sig(i,t)==sig(j,t+k) for t in range(18))]
        assert i//2%3==p[i]//2%3
    assert len(set(p.values()))==36
    return p
p=perm(3)
def shift(u,k):return tuple((x+k)%18 for x in u)
for u in T:
    v=shift(u,3)
    assert phase(u)==phase(v)
    assert tuple(states[v][p[i]] for i in range(36))==states[u]
    assert T[u].keys()==T[v].keys()
    for j,(S,w) in T[u].items():
        assert T[v][j]==(frozenset(p[x] for x in S),shift(w,3))
six=perm(6)
assert all(six[i]==p[p[i]] and six[i]!=i and six[six[six[i]]]==i for i in p)
signed=lambda u:tuple((-2*i-k)%6 for i,k in enumerate(u))
assert len(set(map(signed,T)))==126
assert all({u,shift(u,6),shift(u,12)}=={v for v in T if signed(v)==signed(u)} for u in T)
print('PASS three preimages per signed state, matched by 12 disjoint three-cycles on occurrence names.')
# How many of the SAME shares may pass the next adjacent link?
def relay(u):
    obs={}
    for (j,a),v in V[u]:
        assert {i//2%3 for i in a}=={0,1,2}
        for (k,b),w in V[v]:
            if k==(j-1)%6:
                z=len(a&b)
                assert obs.setdefault(j,z)==z
                assert z==int(phase(u)[k]=='2')
    return obs
obs={u:relay(u) for u in T}
even=odd=0
for u,v in combinations(T,2):
    if stock[phase(u)]!=stock[phase(v)]:continue
    k,={(x-y)%12 for x,y in zip(paid(v),paid(u))}
    if k%2:
        odd+=1
        assert obs[u]!=obs[v]
    else:
        even+=1
        assert C[shift(u,3*(k//2))]==C[v]
        assert obs[u]==obs[v]
assert odd==1944
assert len({(stock[phase(u)],tuple(sorted(obs[u].items()))) for u in T})==30
print('PASS fixed sites and one global renaming of mover IDs, 30 paid suffix classes, even pairs',even,'odd pairs',odd)
# One actual finite prefix inside the recorded horizon. No periodic extension required.
word='14055322104305'
u=start;examples=[];ph=[];before=[];ranks=[]
for digit in word:
    j=int(digit)
    ph.append(phase(u));before.append(u)
    field=signed(u)
    ranks.append((field[j-1]-field[j])%6)
    m,v=T[u][j]
    assert (j,m,v) in g['arcs'][u]
    examples.append(m);u=v
assert (ph[2],ph[12])==('002002','120120') and stock[ph[2]]==stock[ph[12]]
assert g['one'][ph[2]]==g['one'][ph[12]]=={(0,3),(3,3)}
assert not examples[3] and all(ranks[i]==2 for i in (2,4,12,13))
assert [examples[i] for i in (2,4,12,13)]==[{0,16,26},{0,5,9},{2,6,34},{13,23,33}]
for a,i,k in ((2,2,4),(12,12,13)):
    print('PASS',word,'cut',a,'initial phase',ph[a],'sites 0 and 5 send',sorted(examples[i]),sorted(examples[k]),'common',sorted(examples[i]&examples[k]))
