"""Pre-firing controls on complete synchronized and interleaved projected paths."""
from collections import Counter
from contextlib import redirect_stdout
from itertools import combinations,product
from pathlib import Path
from runpy import run_path
from io import StringIO
import csv,sys

if not __debug__:raise RuntimeError("Assertions required")
root=Path(__file__).resolve().parents[1]
with redirect_stdout(StringIO()):
    g=run_path(str(root/'ancestry/readiness.py'))
    sel=run_path(str(root/'selection/check_selection.py'))
trace,check,initial,labels,arcs=[g[k] for k in ('trace','check','initial','labels','arcs')]
routes=sel['routes']
# Shared admissible schedule. One local mark at each site in every layer.
word='143205521043032154'*3+'413205521043032154'+'143205521043032154'*2
assert len(word)==108 and all(set(word[n:n+6])==set('012345') for n in range(0,108,6))
assert word[22:25]=='055' and word[52:55]=='544'
schedules={}
for z,(f,steps) in enumerate(routes,1):
    schedules['R'+str(z)]={i:tuple(f[steps[t][i][1]] for t in range(18)) for i in labels}
assert schedules['R5']==trace # R5 here is route five, never a resolution stage
# Relax the stationary key constraint alone with respect to the move assignments.
# At site 0 during layers 2 and 3 these six occurrences provide three disjoint
# pairs of paths MW and WM, one pair per inherited audit class.
pairs=[(30,6),(20,2),(10,34)]
for cls,(a,b) in enumerate(pairs):
    assert a//2%3==b//2%3==cls
    assert trace[a][2:4]==('W','M') and trace[b][2:4]==('M','W')
    assert all(g['ref'][i,2]['j']=='0' for i in (a,b))
for bits in product('01', repeat=3):
    alt=trace.copy()
    for bit,(a,b) in zip(bits,pairs):
        if bit=='1':
            for i,k in ((a,b),(b,a)):
                alt[i]=trace[i][:2]+trace[k][2:4]+trace[i][4:]
    schedules['X'+''.join(bits)]=alt
assert schedules['X000']==trace
assert len(set(tuple(w.values()) for w in schedules.values()))==14
immediate={};series={};record={};keys={};cuts={};rows=[]
for name,words in schedules.items():
    state,at,moves=check(words)
    assert all(words[i][:2]==trace[i][:2] for i in labels)
    assert all({i//2%3 for i in triple}=={0,1,2} for triple in moves.values() if triple)
    u=g['start'];stocks=[];paid=[];sitekeys={}
    for k,j in enumerate(map(int,word)):
        if k%6==0:
            n=k//6
            assert u==(n,)*6
            c=tuple(words[i][:n].count('M') for i in labels)
            assert tuple(((initial[i]-c[i])%6,n) for i in labels)==state[u]
            # positions and cumulative displacements, including unwrapped angles
            sitekeys[n]=(state[u],c,tuple(2*x-n for x in c))
        n=u[j];out=frozenset(moves[j,n])
        if k in [22,24,52,54]:assert len(out)==3
        if k in [23,53]:assert not out
        paid.append(out)
        u=next(v for h,_,v in arcs[u] if h==j)
        if k in (22,52):
            # Just after receipt and before the silent receiver mark.
            receiver=(j-1)%6
            ahead={i for i,(x,t) in enumerate(state[u]) if x==receiver and t==u[receiver]+1}
            assert ahead==out
            immediate[name,k+1]=state[u]
        sites=tuple(x for x,t in state[u])
        stocks.append(tuple(sites.count(i) for i in range(6)))
    assert u==g['last']
    series[name]=tuple(stocks)
    record[name]=(at,moves,paid)
    keys[name]=sitekeys
    for t,i in [(4,5),(9,4)]:
        P=at[i,t]
        A=paid[6*t-2];B=paid[6*t]
        assert A==moves[(i+1)%6,t-1] and B==moves[i,t] and len(P)==8
        assert A|B<=P and A=={x for x in P if words[x][t-1]=='M'}
        cuts[name,t]=(A,B)
        show=lambda vals:' '.join(map(str,sorted(vals)))
        rows.append([name,t,i,show(P),show(A),show(P-A),show(B),show(A&B),len(A&B)])
assert len(set(series.values()))==1
orig=schedules['R5']
assert all(w[i]==orig[i] for k,w in schedules.items() if k=='X000' for i in labels)
def team(name,t,i):
    at,moves,_=record[name]
    return at[i,t],moves[(i+1)%6,t-1],moves[i,t]

# All comparisons within the seven rules at next-layer payments.
local=[];whole=[]
for t in range(1,18):
    for i in range(6):
        if (i-t)%3!=1:continue
        for a,b in combinations(list(schedules)[:7],2):
            P,A,B=team(a,t,i)
            Q,C,D=team(b,t,i)
            if P==Q and A!=C:
                local.append((t,i,a,b,A&B!=C&D))
                if keys[a][t][0]==keys[b][t][0]:
                    assert keys[a][t]==keys[b][t] and B==D and A&B==C&D
                    whole.append((t,i,a,b))
assert len(local)==60 and sum(z[-1] for z in local)==40
assert sorted(whole)==[(9,i,a,b) for i in (1,4) for a,b in [('R3','R7'),('R4','R6')]]
assert cuts['R4',9]==({2,24,28},{2,6,10}) and cuts['R6',9]==({2,18,28},{2,6,10})
assert keys['R4'][9][1]==(3,)*36
assert keys['R4'][9][2]==(-3,)*36
print('PASS 7 rules. 60 local population matches with a different arrival set, 40 different relayed IDs.')
print('PASS all 4 full location matches with a changed arrival set agree on the departing triple and cumulative turns.')

# Relaxed histories. The entire subsequent named movement record is held fixed.
histories=[n for n in schedules if n.startswith('X')]
outcomes=Counter()
for a in histories:
    assert keys[a][4]==keys['R5'][4] and record[a][2][24:]==record['R5'][2][24:]
    A,B=cuts[a,4]
    assert B=={2,30,34}
    outcomes[len(A&B)]+=1
    assert A=={pair[int(bit)] for bit,pair in zip(a[1:],pairs)}
assert outcomes=={0:1,1:3,2:3,3:1}
assert {frozenset(cuts[x,4][0]&cuts[x,4][1]) for x in histories}=={
    frozenset(s) for k in range(4) for s in combinations([2,30,34],k)}
print('PASS all 8 incoming partitions, layers 2 and 3. Every subset of the same departing triple relays.')
print('PASS 14 distinct complete transports with identical site marks, stocks, field projections and class flows.')
dest=root/'observer'/'cuts.csv'
header=['case','layer','receiver','ready','arrived','resident','departing','relay','overlap']
if __name__=='__main__' and sys.argv[1:]==['--emit']:
    with dest.open('w',newline='',encoding='utf8') as out:
        wr=csv.writer(out);wr.writerow(header);wr.writerows(rows)
with dest.open(encoding='utf8') as inp:
    assert list(csv.reader(inp))==[header]+[list(map(str,r)) for r in rows]

for group,k in [(histories,23),(['R4','R6'],53)]:
    assert len({tuple(x for x,t in immediate[z,k]) for z in group})==1
    assert len({immediate[z,k] for z in group})==len(group)
    src=5 if k==23 else 4
    assert len({tuple(sorted((x,t) for x,t in immediate[z,k])) for z in group})==1
    assert len({keys[z][(k+1)//6] for z in group})==1
    assert all(word[k]==str(src) and not record[z][2][k] for z in group)
print('PASS immediate post-receipt named locations and counter histograms coincide. Individual counters separate the histories until the silent mark.')
