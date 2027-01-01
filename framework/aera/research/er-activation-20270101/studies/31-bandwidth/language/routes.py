"""What is forced even if the inferred distinction at n=2 is granted as input?"""
from collections import Counter,defaultdict
from itertools import product,combinations
from pathlib import Path
import sys,csv,io
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
def read(name):
    with (here.parent/'input'/name).open(newline='') as f:return list(csv.DictReader(f))
R={(int(r['label']),int(r['n'])):r for r in read('strand_history.csv')}
J={(int(r['n']),int(r['j'])):r for r in read('joint_history.csv')}
L=range(36)
def start(i):
    j=int(R[i,1]['arrival_j'])
    h=R[i,0]['move_or_wait']+R[i,1]['move_or_wait']
    # The class is granted from the previous construction, not inferred from the two letters.
    return (j,((j-2)%3,h,(i//2+2)%3))
state={i:start(i) for i in L}
keys=sorted({p for j,p in state.values()})
assert len(keys)==18 and len(set(state.values()))==36
assert all({j for j,q in state.values() if p==q}=={(p[0]+2)%3,(p[0]+2)%3+3} for p in keys)
def nextkey(p,a):
    s,h,r=p
    return ((s-1-int(a=='M'))%3,h[-1]+a,(r+1)%3)
options=[[a for a in 'MW' if (a=='W' or k[0]!=2) and nextkey(k,a) in keys]for k in keys]
assert Counter(map(len,options))=={1:10,2:8}
groups=defaultdict(list)
for p,op in zip(keys,options):
    if len(op)==2:groups[p[0],p[1][1],p[2]].append(p)
assert len(groups)==4 and all(len(ps)==2 for ps in groups.values())
import contextlib,runpy
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(here/'periodic.py'))
candidates=[]
all_inverse=0
for letters in product(*options):
    f=dict(zip(keys,letters))
    F={k:nextkey(k,f[k]) for k in keys}
    if len(set(F.values()))!=len(keys):continue
    all_inverse+=1
    def run(p):
        j,k=p
        return ((j-int(f[k]=='M'))%6,F[k])
    inv={run((j,k)):(j,k) for k in keys for j in range(6)}
    assert len(inv)==108
    initial={i:inv[inv[p]] for i,p in state.items()}
    teams=defaultdict(set)
    entries=initial;offset=Counter();angles=Counter();agrees=True
    for t in range(18):
        assert len(set(entries.values()))==36
        if t==2:assert state==entries
        stats=Counter()
        for i,(j,k) in entries.items():
            a=f[k];m=int(a=='M')
            assert k[0]==(j-t)%3 and k[2]==(i//2+t)%3
            v=run((j,k));row=R[i,t]
            equal=(j,a,v[0])==(int(row['j']),row['move_or_wait'],int(row['arrival_j']))
            if t<2:assert equal
            agrees &= equal
            if m:teams[j,t].add(i)
            stats[j,a]+=1;offset[i]-=m;angles[i]+=2*m-1
            assert (int(J[(t+1)%18,v[0]]['Z_angle_mod6'])-int(J[t,j]['Z_angle_mod6']))%6==(2*m-1)%6
        for j in range(6):
            assert stats[j,'M']==int(J[t,j]['sent_to_jminus1_units36'])
            assert stats[j,'W']==int(J[t,j]['held_units36'])
        entries={i:run(p)for i,p in entries.items()}
    # Exactly one double move at each s=0 departure, zero at s=1.
    assert {k for k in keys if k[1]=='MM'}=={(2,'MM',2)}
    assert {k for k in keys if f[k]=='M' and f[F[k]]=='M'}=={k for k in keys if k[0]==0 and f[k]=='M' and k[2]==0}
    assert sum(f[k]=='M' and f[F[k]]=='M' for k in keys)==1
    if entries!=initial or any((offset[i],angles[i])!=(-6,-6)for i in L):continue
    # All reachable interleavings for this route under the repeated 18-layer hypothesis.
    location={g['start']:tuple(initial[i][0] for i in L)}
    q=[g['start']]
    while q:
        u=q.pop()
        for j,(old,v) in g['T'][u].items():
            out=teams[j,u[j]]
            assert len(out)==len(old) and all(location[u][tag]==j for tag in out)
            loc=tuple((x-(i in out))%6 for i,x in enumerate(location[u]))
            if v not in location:q.append(v)
            assert location.setdefault(v,loc)==loc
    assert len(location)==378
    for u in location:
        for j,expected in g['obs'][u].items():
            i=(j-1)%6
            a=next(teams[j,(u[j]+k)%18] for k in (0,1) if teams[j,(u[j]+k)%18])
            b=next(teams[i,(u[i]+k)%18] for k in (0,1) if teams[i,(u[i]+k)%18])
            assert len(a&b)==expected
    assert teams[0,0]&teams[5,1]=={0} and not teams[0,2]&teams[5,2]
    candidates.append(agrees)
assert all_inverse==16 and len(candidates)==7 and sum(candidates)==1
print('PASS 16 reversible key rules have exactly one double-move key each.')
print('PASS 7 rules satisfy return and winding. All seven admit every projected step and agree on every adjacent overlap count.')
