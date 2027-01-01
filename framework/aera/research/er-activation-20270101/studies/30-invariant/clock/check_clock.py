"""Exact clock and spatial-support tests. Uses only the Python standard library."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import combinations, product
from pathlib import Path
import csv, hashlib

if not __debug__:
    raise RuntimeError('Run with assertions enabled')
graph=Path(__file__).resolve().parents[1]/'input'/'all_steps.csv'
assert hashlib.sha256(graph.read_bytes()).hexdigest()=='1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd'
with graph.open(encoding='utf8',newline='') as f:
    rows={(row['phase_before'],row['mark']):row for row in csv.DictReader(f)}
assert len(rows)==108

def advance(q,idx):
    return q[:idx]+str((int(q[idx])-1)%3)+q[idx+1:]

def words(q,tail=''):
    if len(tail)==6:
        yield tail
    else:
        for state,mark in rows:
            if state==q and mark not in tail:
                yield from words(advance(q,int(mark)),tail+mark)

# Entries 0-4 of a sample are J (before R7), K, H, P, Z respectively.
# All fractions transcribe the original observer. No fitting or rounding.
def trace(word):
    q='012012'
    c=[5,8,5,5,8,5]
    J=H=P=[F(0)]*6
    obs=[]; paid=[]; samples=[]
    for t,mark in enumerate(word,1):
        row=rows[q,mark]
        idx=int(mark); debit=int(row['debit'])
        assert list(map(int,row['stocks_before'].split()))==c
        c[idx]-=debit; c[idx-1]+=debit
        q=advance(q,idx)
        if t==6: assert q=='201201'
        sums=[c[k]+c[(k+1)%6] for k in range(6)]
        E=[F(x,max(sums)) for x in sums]
        if debit: paid.append((tuple(c),mark,debit))
        obs.append((c[5],c[0],E[5]))
        J=[F(81,100)*j+e/10 for j,e in zip(J,E)]
        V=[(11+89*h)/100 for h in H]
        Z=[j+v for j,v in zip(J,V)]
        K=[(1+z/max(Z))/2 for z in Z]
        H=[(603*v+297*k)/1000 for v,k in zip(V,K)]
        P=[(603*p+297*k)/1000 for p,k in zip(P,K)]
        samples.append((J,K,H,P,Z))
    assert q=='120120' and c==[8,5,5,8,5,5] and int(rows[q,'0']['debit'])==3
    return (tuple(paid),tuple(obs)),samples

def signs(s,t):
    return tuple((x[5]>y[5])-(x[5]<y[5]) for x,y in zip(s[1:4],t[1:4]))

def support(s,t):
    return tuple(i for i in range(6) if any(x[i]!=y[i] for x,y in zip(s,t)))

first,second=[list(words(q)) for q in ('012012','201201')]
assert len(first)==len(second)==20
groups=defaultdict(list)
all_words={}
for a,b in product(first,second):
    w=a+b
    key,entries=trace(w)
    groups[key].append(w)
    all_words[w]=entries
pairs=[(x,y) for group in groups.values() for x,y in combinations(group,2)]
assert (len(all_words),len(groups),len(pairs))==(400,121,768)
print('PASS 400 orders, 121 matched groups, 768 within-group unordered pairs')
expected={9:(40,40,40,0),10:(228,236,236,0),11:(152,248,248,0),12:(158,258,258,8)}
for sample in range(1,13):
    changes=[(all_words[x][sample-1],all_words[y][sample-1]) for x,y in pairs]
    values=[signs(s,t) for s,t in changes]
    counts=tuple(sum(v[k]!=0 for v in values) for k in range(3))
    opposite=sum(v[1]*v[2]<0 for v in values)
    assert all((v[1]==0)==(v[2]==0) for v in values)
    assert (*counts,opposite)==expected.get(sample,(0,0,0,0))
    if sample<=8:
        assert all(set(support(s,t))<={1,3} and max(s[4])==max(t[4]) for s,t in changes)
    if sample==6:
        tally=Counter(support(s,t) for s,t in changes)
        assert tally=={():504,(1,3):264}
        print('PASS round one complete, 504 all equal, 264 differ only at slots 1 and 3')
    if sample>=9:print('PASS sample',sample,'K,H,P unequal',counts,'opposite H/P signs',opposite)
print('PASS through sample 8, differences confined to {1,3} and equal max Z in every matched pair')

controls=[
    ('P/Q','410352254103','410532254103',9,(1,-1,-1),(1,-1,-1)),
    ('X/Y','431025521043','431025521403',10,(1,-1,-1),(1,1,-1)),
    ('U/V','140352254103','140532254103',9,(0,-1,-1),(-1,-1,-1)),
    ('equal K','105432251403','105432251043',10,(1,1,1),(0,1,1))]
for name,x,y,first_diff,before,after in controls:
    assert (x,y) in pairs or (y,x) in pairs
    v=[signs(s,t) for s,t in zip(all_words[x],all_words[y])]
    assert next(i for i,row in enumerate(v,1) if row[1]!=0)==first_diff
    assert (v[10],v[11])==(before,after)
    print('PASS',name,'first H contrast',first_diff,'(K,H,P) at samples 11 and 12',before,after)
