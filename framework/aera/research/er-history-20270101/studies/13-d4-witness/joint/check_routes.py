"""What is forced even if the inferred distinction at n=2 is granted as input?"""
from collections import Counter,defaultdict
from itertools import product,combinations
from pathlib import Path
import sys,csv,io
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
def read(name):
    with (here.parent/'source'/name).open(newline='') as f:return list(csv.DictReader(f))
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
def send(f,j):return tuple(i for i,(x,k) in state.items() if x==j and f[k]=='M')
def human(v):return ' '.join(map(str,v))
candidates=[];all_inverse=0
table=[['row','internal_cycles','send_at_site_3','send_at_site_2','positions_in_key_order','all_648_moves_equal','share_32_continues_alone_if_target_sent']]
actions=[['row','s','past','r','next','new_s','new_past','new_r']]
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
            stats[j,a]+=1;offset[i]-=m;angles[i]+=2*m-1
            assert (int(J[(t+1)%18,v[0]]['Z_angle_mod6'])-int(J[t,j]['Z_angle_mod6']))%6==(2*m-1)%6
        for j in range(6):
            assert stats[j,'M']==int(J[t,j]['sent_to_jminus1_units36'])
            assert stats[j,'W']==int(J[t,j]['held_units36'])
        entries={i:run(p)for i,p in entries.items()}
    if entries!=initial or any((offset[i],angles[i])!=(-6,-6)for i in L):continue
    # The unseen pre-seed memory was allowed to vary. The stored prefix, input states
    # at update 2, 18-layer return and individual winding have now all been checked.
    seen=set();lens=[]
    for p in keys:
        if p in seen:continue
        u=p;length=0
        while u not in seen:seen.add(u);length+=1;u=F[u]
        assert u==p
        lens.append(length)
    branch=len(candidates)+1
    b=send(f,3);a=send(f,2)
    next_subset=tuple(i for i in a if f[F[state[i][1]]]=='M')
    if a==(12,22,32):assert next_subset==(32,)
    candidates.append((b,a,agrees,tuple(sorted(lens))))
    table.append([branch,human(lens),human(b),human(a),''.join(letters),int(agrees),int(next_subset==(32,)) if a==(12,22,32) else ''])
    actions.extend([[branch,*k,f[k],*F[k]]for k in keys])
assert all_inverse==16 and len(candidates)==7
assert Counter(b[-1]for b in candidates)=={(18,):5,(9,9):2}
assert len([1 for b,a,g,l in candidates if a==(12,22,32)])==3
assert set.intersection(*(set(b)for b,a,g,l in candidates))=={35}
assert set.intersection(*(set(a)for b,a,g,l in candidates))=={12}
assert [i for i,(b,a,g,l) in enumerate(candidates,1) if g]==[5]
assert [i for i,(b,a,g,l) in enumerate(candidates,1) if {3,7}<=set(b)]==[5]
tests={i:{k for k,(b,a,g,l) in enumerate(candidates,1)if (i in b)==(i in (3,7,35))}for i,(j,p) in state.items() if j==3}
assert all(len(v)>1 for v in tests.values())
print('PASS 18 keys, 10 forced choices and four pairs. Of 256 functions, 16 permutations preserve the two-step prefix and the entire site flow. Seven also return with the required individual winding.')
print('PASS all seven send 35 and 12 at the respective sites. Three send exactly 12, 22 and 32. Only route 5 sends both 3 and 7. It reproduces every recorded move. No single Boolean motion at site 3 isolates it.')
# An independent cohort read would not need the audit labels.
cohorts=defaultdict(set)
for i,(j,(s,h,r)) in state.items():
    if j==3:cohorts[h].add(i)
assert cohorts=={'MW':{3,7,11},'WM':{15,25,35},'WW':{21,31}}
table[0]+=['MW_moving_from_3','WM_moving_from_3','WW_moving_from_3']
for row,(b,a,g,l) in zip(table[1:],candidates):
    counts=[len(cohorts[h].intersection(b)) for h in ('MW','WM','WW')]
    assert counts[1]==1 and sum(counts)==3
    assert (counts[0]==2)==g==(counts[2]==0)
    row.extend(counts)
print('PASS only case 5 leaves both twice-waiting residents of site 3 in place. One cohort test identifies the rule within the seven, without using individual names.')
for name,rows in [('routes.csv',table),('decisions.csv',actions)]:
    s=io.StringIO(newline='')
    csv.writer(s,lineterminator='\n').writerows(rows)
    p=here/name
    if sys.argv[1:]==['--write']:p.write_bytes(s.getvalue().encode())
    assert p.read_bytes()==s.getvalue().encode()
