"""Test how much information the recorded motion prefixes carry before each choice."""
from collections import Counter,defaultdict
from pathlib import Path
from itertools import combinations
import sys,csv,io
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(__file__).resolve().parents[1]
rows=defaultdict(list)
for r in csv.DictReader((base/'source'/'strand_history.csv').open()):
    i=int(r['label'])
    assert len(rows[i])==int(r['n'])
    rows[i].append(r)
site={(int(r['n']),int(r['j'])):r for r in csv.DictReader((base/'source/joint_history.csv').open())}
assert len(rows)==36 and all(len(v)==18 for v in rows.values())
def place(i,n):return int(rows[i][n]['j'])
def moves(i,n):return rows[i][n]['move_or_wait']=='M'
def prior(i,n):
    # Stock and phase samples through the opening n, and every earlier motion field except label.
    return (place(i,0),tuple(tuple(v for k,v in r.items() if k!='label') for r in rows[i][:n]),
            tuple(tuple(site[t,place(i,t)].values()) for t in range(n+1)))
def groups(n,j):
    d=defaultdict(list)
    for i in rows:
        if place(i,n)==j:d[prior(i,n)].append(i)
    return tuple(sorted(tuple(sorted(v)) for v in d.values()))
def gather(n):return sum(len(groups(n,j)) for j in range(6))
def names(ids):return ' '.join(map(str,sorted(ids)))
f=io.StringIO(newline='');w=csv.writer(f,lineterminator='\n')
w.writerow(['update','sender','receiver','prefix groups separated by /','moved','split groups','cumulative distinct prefixes after layer'])
N=Counter();by_n=[];history=[gather(0)]
for n in range(18):
    ns=0;q=[]
    for j in range(6):
        g=groups(n,j)
        send={i for block in g for i in block if moves(i,n)}
        assert len(send)==int(site[n,j]['sent_to_jminus1_units36'])
        if not send:continue
        assert len(send)==3
        split=sum(bool(set(b)&send and set(b)-send) for b in g)
        N[split]+=1;ns+=split
        q.append([n,j,(j-1)%6,' / '.join(map(names,g)),names(send),split])
        if n==2 and j==3:
            assert g==((3,7,11),(15,25,35),(21,31)) and send=={3,7,35}
            assert [b for b in g if len(b)==3]==[(3,7,11),(15,25,35)]
        if n==2 and j==2:assert g==((12,22,32),(17,27)) and send=={12,22,32}
    by_n.append(ns)
    history.append(history[-1]+ns)
    if n<17:assert history[-1]==gather(n+1)
    for r in q:w.writerow(r+[history[-1]])
assert N=={0:50,1:14,2:8} and by_n==[4,6,4,4,4,2,2,2,2]+[0]*9
assert history[:10]==[6,10,16,20,24,28,30,32,34,36] and history[-1]==36
assert len({(place(i,0),tuple(moves(i,t) for t in range(18))) for i in rows})==36
print('PASS 72 recorded movements of groups. 22 split at least one identical prior class, 30 binary refinements in all. 6 initial site classes to 36 distinct prefixes by end of update 8.')
print('PASS 3-to-2 at update 2 splits two classes. 2-to-1 moves one entire class. At update 3 one of those three moves on.')
assert {i for i in (12,22,32) if moves(i,3)}=={32}
# Endpoint-to-endpoint material matrices. Strip off source labels, then test counterflow.
old={i for i in rows if place(i,2)==2}
first={i for i in rows if place(i,2)==3 and moves(i,2)}
A=old|first;B={i for i in rows if place(i,2)==1}
assert len(A)==8 and len(B)==5 and A.isdisjoint(B)
assert all(not moves(i,2) for i in B)
assert all(int(rows[i][2]['arrival_j'])==2 for i in first)
forward={i for i in old if moves(i,2)}
assert A-forward=={3,7,17,27,35}
options={(8-k,k,k-3,5-(k-3)) for k in range(3,9)}
assert options=={(a,b,c,d) for a in range(9) for b in range(9) for c in range(6) for d in range(6)
                if (a+b,c+d,a+c,b+d)==(8,5,5,8)}
assert [v for v in options if v[2]==0]==[(5,3,0,5)]
assert [v for v in options if v[0]==v[3]==0]==[(0,8,5,0)]
assert len(list(combinations(A,3)))==56 and len(list(combinations(old,3)))==10
print('PASS six nonnegative integer origin tables fit the same balances. Directed movements require (5,3,0,5). Applying the unit scalar swap to each share instead gives (0,8,5,0).')
out=base/'ancestry'/'splits.csv'
if sys.argv[1:]==['--write']:out.write_bytes(f.getvalue().encode())
else:assert out.read_bytes()==f.getvalue().encode()
