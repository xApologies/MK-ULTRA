"""Compare every forward choice to the viable projection and every coarsening of silent addresses."""
from pathlib import Path
from collections import Counter,deque
from itertools import product
import runpy,csv,sys,io
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
globals().update({k:v for k,v in runpy.run_path(str(root/'observer.py')).items() if not k.startswith('_')})
B=((8,5,5),(5,8,8),(5,2,8))
def stock(z):return tuple(B[z[j]][z[(j+1)%6]] for j in sites)
def forecast(z,j):
    x,y=stock(z)[j],stock(z)[j-1]
    same=(z[j]-z[j-1])%3==1
    if x==5:return None
    if same:return x-y
    if y==5:return 0
def step(z,j):return tuple((v-(i==j))%3 for i,v in enumerate(z))
start=(0,1,2)*2
opening=initial(stock(start))
seen={}; G={}; todo=deque([(start,opening,())]); rows=[]
while todo:
 z,t,h=todo.popleft()
 if z in seen:
    assert seen[z]==t
    continue
 seen[z]=t
 x,s=t
 assert set(x)=={8,5} and x==stock(z)
 G[z]=[]
 for j in sites:
    d=classify(t,j)
    assert d==forecast(z,j)
    if d is None:continue
    u=step(z,j);v=advance(t,j)
    assert stock(u)==v[0] and set(v[0])=={8,5}
    assert d==x[j]-stock(u)[j]==stock(u)[j-1]-x[j-1]
    G[z].append((j,d,u))
    todo.append((u,v,h+(j,)))
    rows.append((' '.join(map(str,h)),''.join(map(str,z)),' '.join(map(str,x)),' '.join(map(str,s)),j,d,' '.join(map(str,v[1]))))
assert len(G)==len(set(seen.values()))==63 and len(rows)==108
assert Counter(len(s) for x,s in seen.values())=={2:27,1:36}
for r in range(6):
 z=start[-r:]+start[:-r]
 assert initial(stock(z))==seen[z]
for z,e in G.items():
 for j,d,u in e:
    if d==0:
        assert j in seen[z][1]
    else:
        assert seen[z][1]==seen[u][1]
f=io.StringIO(newline='');w=csv.writer(f,lineterminator='\n')
w.writerow('input_word phase_before stocks_before pending_before mark debit pending_after'.split());w.writerows(rows)
path=root/'all_steps.csv'
if sys.argv[1:]==['--write']:path.write_bytes(f.getvalue().encode())
else:assert path.read_bytes()==f.getvalue().encode()
print('PASS nine possible pending sets. Exact bijection of 63 profiles, 108 projected advances and all 378 addressed decisions.')
# Pairs attainable with the same retained sequence. A hidden action can be taken on either side independently.
def comparison(obs):
 seen2={(start,start)}; todo=list(seen2);bad=set()
 while todo:
    z,u=todo.pop()
    x,y=stock(z),stock(u)
    for j in sites:
        if (x[j],x[j-1])==(y[j],y[j-1]) and forecast(z,j)!=forecast(u,j):bad.add((z,u,j))
    for a,d,v in G[z]+[(None,None,z)]:
        for b,e,h in G[u]+[(None,None,u)]:
            if obs(a,d)!=obs(b,e):continue
            if (v,h) not in seen2:
                todo.append((v,h));seen2.add((v,h))
 return len(seen2),len(bad)
assert comparison(lambda j,d: (j,d) if d else d)==(69,12)
assert comparison(lambda j,d: (j,d) if d else None)==(159,120)
assert comparison(lambda j,d: (j,d) if d else (j%2,0) if d==0 else None)==(63,0)
assert comparison(lambda j,d: j%2 if d==0 else None)==(459,0)
print('PASS paired History test. Positive addresses plus anonymous silent marks leave 6 off-diagonal pairs. Silent parity alone suffices given the proposed address and local pair.')
def parts(w=(0,)):
 if len(w)==6:
    yield w;return
 for c in range(max(w)+2):yield from parts(w+(c,))
# The exact classification follows from three indistinguishable silent pairs and the update of the set.
partitions=list(parts())
assert len(partitions)==203
def run(word):
 t=opening
 for j in word:t=advance(t,j)
 return t
for base in ((),(1,4,0,3,2,5),(1,4,0,3,2,5,2,5,1,4,3,0)):
 t=run(base);i,j=t[1]
 assert i+3==j
 common=base+tuple((i+k)%6 for k in (5,2,4,1))
 a,b=run(common+(i,)),run(common+(j,))
 assert a[0]==b[0] and classify(a,i)==3 and classify(b,i)==0
assert run((1,4,0,3,2,2,5))==run((1,4,0,3,5,2,2))
n=Counter()
for w in partitions:
 valid=all(w[k]!=w[k+3] for k in range(3))
 # Every reachable set has at most two addresses. Is every possible next silent site unambiguous within it?
 assert valid==all(len(set(w[i] for i in s))==len(s) for x,s in seen.values())
 if valid:n[max(w)+1]+=1
assert n=={2:4,3:32,4:38,5:12,6:1}
for w in product(range(2),repeat=6):
 if w[0]:continue
 valid=all(w[k]!=w[k+3] for k in range(3))
 assert (comparison(lambda j,d:w[j] if d==0 else None)[1]==0)==valid
print('PASS all 203 address partitions and 32 binary maps up to complement. Four binary maps separate antipodes.')
