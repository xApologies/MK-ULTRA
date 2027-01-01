"""Compare threshold and nonnegative pair-response tests on every recorded phase profile."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv

if not __debug__:raise RuntimeError('Enable assertions')
J=range(6)
X,S,W='transfer','phase','wait'
records=Path(__file__).resolve().parents[1]/'source'/'all_steps.csv'
stock={};actions=defaultdict(dict)
with records.open(newline='') as src:
 for r in csv.DictReader(src):
    z=tuple(map(int,r['phase_before']));j=int(r['mark'])
    word=list(map(int,r['input_word'].split()))
    assert z==tuple((k-word.count(k))%3 for k in J)
    assert stock.setdefault(z,tuple(map(int,r['stocks_before'].split())))==tuple(map(int,r['stocks_before'].split()))
    assert j not in actions[z] and int(r['debit']) in (0,3)
    actions[z][j]=X if int(r['debit']) else S
assert len(stock)==63 and sum(map(len,actions.values()))==108
def lag(z,j):return (2+z[j-1]-z[j])%3-1
def move(z,j):return tuple((u-(j==i))%3 for i,u in enumerate(z))
def affinity(d,p):
    cosine={-1:F(1,2),0:-F(1,2),1:-F(1)}[d]
    return (1+p*cosine)/2
def action(z,j):return actions[z].get(j,W)
facts=Counter()
backs=set();handoffs=set()
for z,x in stock.items():
 for j in J:
    y=x[j-1];d=lag(z,j);r=action(z,j)
    facts[x[j],y,d,r]+=1
    if r==W:continue
    zz=move(z,j);u=stock[zz]
    assert u[j-1]-y==x[j]-u[j]==(3 if r==X else 0)
    if r==X:
        # Source site rotates, the two sites of the next pair do not.
        assert (action(zz,j),u[j],u[j-1],lag(zz,j))==(W,5,8,1)
        backs.add((zz,j));i=(j-1)%6
        if action(zz,i)==X:
            assert (x[i],x[i-1],u[i],u[i-1])==(5,5,8,5)
            assert (z[i],z[i-1])==(zz[i],zz[i-1])
            assert lag(z,i)==lag(zz,i)==0
            handoffs.add((z,j))
assert facts=={(5,5,0,W):90,(5,5,-1,W):60,(5,8,1,W):72,(5,8,0,W):30,
               (8,5,0,X):72,(8,5,-1,S):30,(8,8,1,W):18,(8,8,0,S):6}
assert len(backs)==72 and len(handoffs)==30 and ((1,2,0,1,2,0),3) in handoffs
print('PASS 378 comparisons. 72 distinct reverse-gap waits after a transfer. 30 immediate relays with unchanged second pair frames.')

# Test every constant sign pattern. Boundaries obtained from the data, no threshold picked.
firing=set();threshold=set()
for signs in product((-1,1),repeat=6):
 def a(z,j):return affinity(lag(z,j),signs[j]*signs[j-1])
 positive={a(z,j) for z in stock for j in J if action(z,j)==X}
 if len(positive)!=1:continue
 firing.add(signs)
 on,=positive
 k=1/on
 suppress={a(z,j) for z,x in stock.items() for j in J if x[j]>x[j-1] and action(z,j)!=X}
 post={a(z,j) for z,j in backs}
 equal_wait={a(z,j) for z,x in stock.items() for j in J if lag(z,j)==0 and x[j]<x[j-1]}
 assert equal_wait==positive
 assert max(suppress|post)>=on
 if max(suppress)>=on:
    assert (k,on,suppress,post)==(4,F(1,4),{F(3,4)},{0})
    continue
 threshold.add(signs)
 assert (k,on,suppress,post)==(F(4,3),F(3,4),{F(1,4)},{1})
 for z,x in stock.items():
    # Membership is identical throughout the surviving interval.
    mask={j for j in J if x[j]>x[j-1] and a(z,j)>=on}
    assert mask=={j for j in J if action(z,j)==X}
    used=set()
    for j in mask:
        assert not used.intersection({j,(j-1)%6})
        used.update({j,(j-1)%6})
        assert k*a(z,j)*(x[j]-x[j-1])==3
        # Without downhill filtering every target donor has another active edge.
        assert a(z,(j+1)%6)>=on and 1-k*(a(z,j)+a(z,(j+1)%6))<=-1
    assert all(0<=1-k*sum(a(z,i) for i in mask if j in (i,(i-1)%6))<=1 for j in J)
assert len(firing)==4 and len(threshold)==2
print('PASS all 64 fixed sign patterns. 4 permit a common gain, only the two alternating patterns separate all downhill contacts by an increasing affinity threshold.')
print('PASS without the downhill mask every such transfer donor violates nonnegative historical rows. With it all target edges form a matching.')

# Even an arbitrary Boolean function of both endpoint residues can hide a zero-gap overload.
pair=lambda z,j:(z[j],z[j-1])
table=sorted({pair(z,j) for z in stock for j in J})
answers=[]
for flags in product((0,1),repeat=len(table)):
 allowed={p for p,b in zip(table,flags) if b}
 if all((x[j]-x[j-1] if pair(z,j) in allowed else 0)==(3 if action(z,j)==X else 0)
        for z,x in stock.items() for j in J):
    answers.append(allowed)
assert all({(0,2),(1,0)}<=s and (2,0) not in s for s in answers) and answers
assert all(all(pair(z,j) in s and pair(z,(j-1)%6) in s for z,j in handoffs) for s in answers)
print('PASS endpoint-residue filters can match signed debits, yet every matching filter double-books each of the 30 relay rows under simultaneous unit gains.')
