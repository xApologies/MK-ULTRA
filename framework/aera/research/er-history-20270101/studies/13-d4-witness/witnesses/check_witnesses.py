"""Exact test of a restricted inherited signature on the 18-update comparison.
The later record is used to diagnose a possible signature, never as native prior data.
"""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations, permutations, product
import csv
if not __debug__:
    raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]/'source'
with (root/'strand_history.csv').open(newline='') as f:
    flat=list(csv.DictReader(f))
with (root/'joint_history.csv').open(newline='') as f:
    profiles={(int(r['n']),int(r['j'])):r for r in csv.DictReader(f)}
I=range(36)
D=range(3)
paths={(int(r['label']),int(r['n'])):r for r in flat}
assert len(profiles)==108 and len(paths)==len(flat)==648
def site(i,n):
    return int(paths[i,n]['j']) if n<18 else int(paths[i,17]['arrival_j'])
def motion(i,n):
    return paths[i,n]['move_or_wait']
def pair(i,n):
    assert 2<=n<=18
    return motion(i,n-2)+motion(i,n-1)
def residue(i,n):
    j=site(i,n)
    s=(j-n)%3
    if n<18:
        ref=profiles[n,j]
        assert int(ref['s'])==s and int(ref['Z_angle_mod6'])==(-2*j-n)%6
    return s
def conflicts(start):
    ed=defaultdict(list)
    for n in range(start,18):
        clusters=defaultdict(list)
        for i in I:clusters[site(i,n),pair(i,n)].append(i)
        for g in clusters.values():
            for i,j in combinations(g,2):
                if motion(i,n)!=motion(j,n):ed[i,j].append(n)
    return ed
def assignments(ed):
    """Exhaust all proper 3-colorings without labels as candidate colors."""
    neighbors={i:set() for i in I}
    for i,j in ed:
        neighbors[i].add(j)
        neighbors[j].add(i)
    out=set()
    def visit(state):
        if len(state)==36:
            out.add(tuple(state[i] for i in I))
            return
        def blocked(i):
            return {state[j] for j in neighbors[i] if j in state}
        v=max((i for i in I if i not in state),key=lambda i:(len(blocked(i)),len(neighbors[i])))
        for x in D:
            if x not in blocked(v):visit({**state,v:x})
    visit({})
    return out
# No cyclic starting indices used to generate or solve these constraints.
C=conflicts(7)
assert len(C)==88 and C[0,11]==[14] and C[0,21]==C[11,21]==[9]
solutions=assignments(C)
assert len(solutions)==6
assert all(Counter(c)=={0:12,1:12,2:12} for c in solutions)
allC=conflicts(2)
assert len(allC)==128 and assignments(allC)==solutions
# A second uniqueness proof by completing triangles on the full comparison.
triangles=[abc for abc in combinations(I,3) if all(e in allC for e in combinations(abc,2))]
assert len(triangles)==80
fixed=set(triangles[0])
while True:
    nxt=fixed.union(*(set(t) for t in triangles if len(fixed.intersection(t))>=2))
    if nxt==fixed:break
    fixed=nxt
assert len(fixed)==36
print("PASS three values necessary. Updates 7-17 give 88 conflicts and exactly six renamings. Updates 2-17 give 128 conflicts and 80 triangles, forcing all 36 colors.")
# Verify the older construction independently from the constraints.
w="MMWMWMWWMWWWWMWWWW"
for i in I:
    k,b=divmod(i,2)
    assert site(i,0)==(-w[:k].count('M')-k)%3+3*b
    assert ''.join(motion(i,n) for n in range(18))==w[k:]+w[:k]
    for n in range(18):
        assert site(i,n+1)==(site(i,n)-(motion(i,n)=='M'))%6
actual=tuple((i//2)%3 for i in I)
assert solutions=={tuple(p[c] for c in actual) for p in permutations(D)}
def advance(F,x,n):
    for _ in range(n):x=F[x]
    return x
def learn(F,c):
    lookup={}
    for n in range(7,18):
        for i in I:
            key=(residue(i,n),pair(i,n),advance(F,c[i],n))
            if lookup.setdefault(key,motion(i,n))!=motion(i,n):return None
    return lookup
pool={}
for c in solutions:
    good=[]
    for F in product(D,repeat=3):
        lookup=learn(F,c)
        if lookup is None:continue
        assert len(lookup)==18 and {advance(F,0,n) for n in D}==set(D)
        assert advance(F,0,3)==0
        for n in range(2,7):
            for i in I:assert lookup[residue(i,n),pair(i,n),advance(F,c[i],n)]==motion(i,n)
        good.append((F,lookup))
    assert len(good)==1
    pool[c]=good[0]
F,lookup=pool[actual]
assert F==(1,2,0)
print("PASS one of all 27 common unary updates for each of six namings. In the original cyclic indexing it adds one modulo three. All 180 earlier actions agree.")
def key(i,n):
    return (residue(i,n),pair(i,n),advance(F,actual[i],n))
def act(k):
    s,h,r=k
    return 'M' if (s==0 and h=='WW') or (s==1 and ((h=='MW' and r!=1) or (h=='WM' and r==1))) else 'W'
def refresh(k):
    s,h,r=k
    m=act(k)
    return (s-1-int(m=='M'))%3,h[1]+m,F[r]
def T(u):
    j,k=u
    return ((j-int(act(k)=='M'))%6,k)
def reread(t):return t[0],refresh(t[1])
def snap(i,n):return site(i,n),key(i,n)
def compose(u):return reread(T(u))
def cycle(start,step):
    v=start;seq=[]
    while v not in seq:
        seq.append(v);v=step(v)
    assert v==start
    return seq
assert all(lookup[k]==act(k) for k in lookup)
assert len(cycle(key(0,2),refresh))==18
U=set(product(range(6),lookup))
assert len(U)==108 and set(map(T,U))==U and set(map(reread,U))==U
assert all(len(cycle(u,compose))==18 for u in U)
inverse={compose(u):u for u in U}
assert len(inverse)==108
assert U=={snap(i,n) for i in I for n in range(2,18)}
for n in range(2,18):
    # At one boundary the three tracked states are old, transported, reread.
    # The 36 sets are disjoint, including across arbitrary mixtures of these stages.
    by={}
    for i in I:
        x=snap(i,n);t=T(x);v=reread(t)
        assert v==snap(i,n+1) and inverse[v]==x
        assert act(x[1])==motion(i,n)
        for q in (x,t,v):
            assert by.setdefault(q,i)==i
    for j in range(6):
        assert sum(act(key(i,n))=='M' for i in I if site(i,n)==j)==int(profiles[n,j]['sent_to_jminus1_units36'])
print('PASS 18 reachable internal keys form one cycle. All 108 addressed keys have unique inverses. All 576 recorded steps after the initial two updates match. No mixed-stage collision at any cut within a layer.')
def moving(j,n):
    return tuple(i for i in I if site(i,n)==j and act(key(i,n))=='M')
assert moving(3,2)==(3,7,35)
assert moving(2,2)==(12,22,32)
assert {i for i in moving(1,3) if i in moving(2,2)}=={32}
target=moving(2,2)
assert tuple(key(i,2) for i in target)==((0,'WW',2),(0,'WW',1),(0,'WW',0))
assert tuple(key(i,3) for i in target)==((1,'WM',0),(1,'WM',2),(1,'WM',1))
residents=tuple(i for i in I if site(i,2)==1)
assert len(residents)==5
# Intermediate cut, only the arrivals are transported. Keep the five residents stationary here.
cut={i:T(snap(i,2)) if i in target else snap(i,2) for i in target+residents}
assert len(set(cut.values()))==8
def reduced(u):return (u[0],u[1][1],u[1][2])
ambiguous=[tuple(sorted([i,j])) for i,j in combinations(cut,2) if reduced(cut[i])==reduced(cut[j])]
assert ambiguous==[(12,18),(22,28)]
def count(proj):
    return sum(all(proj(cut[i])==proj(cut[j]) for i,j in zip(cut,p)) for p in permutations(cut))
assert count(lambda q:q)==1 and count(reduced)==4
print('PASS both update-2 triples and next separation. Erasing incoming residue before rereading and omitting movement provenance confuses 12 with 18 and 22 with 28. Four compatible joins remain, one with the full key.')
