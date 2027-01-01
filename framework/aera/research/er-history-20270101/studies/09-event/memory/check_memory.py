"""Deterministic causal suffix tests. No probabilities and no parameter estimates."""
from collections import defaultdict,Counter
from itertools import combinations,product
from pathlib import Path
import csv,io
here=Path(__file__).resolve().parent
rows={(int(a['n']),int(a['label'])):a for a in csv.DictReader((here.parent/'source/strand_history.csv').open())}
def past(n,l,k):return ''.join(rows[t%18,l]['move_or_wait'] for t in range(n-k,n))
def groups(k,cyclic):
    g=defaultdict(set)
    for (n,l),a in rows.items():
        if not cyclic and n<k:continue
        g[(int(a['j'])-n)%3,past(n,l,k)].add(a['move_or_wait'])
    return g
for cyclic in [False,True]:
    for k in range(9):assert any(len(a)>1 for a in groups(k,cyclic).values())
    nine=groups(9,cyclic)
    assert all(len(a)==1 for a in nine.values()) and len(nine)==18
    assert all(a==b for a,b in [(nine,groups(9,True))])
    for s in range(3):
        for n in range(18):
            for j in range(6):
                if (j-n)%3!=s: continue
                ll=[l for l in range(36) if int(rows[n,l]['j'])==j]
                assert len(ll)==(5,8,5)[s] and len({past(n,l,9) for l in ll})==len(ll)
g=groups(2,False)
assert g[0,'WW']=={'M'} and g[0,'MW']=={'W'}
assert [l for l in range(36) if rows[2,l]['j']=='2' and past(2,l,2)=='WW']==[12,22,32]
# The longest still-ambiguous suffix can be observed without periodic wraparound.
for n in range(8,18):
    for j in range(6):
        if (j-n)%3!=1:continue
        ll=[l for l in range(36) if int(rows[n,l]['j'])==j and past(n,l,8)=='WWMWWWWM']
        assert len(ll)==2 and set(rows[n,l]['move_or_wait'] for l in ll)==set('MW')
print('PASS 2 prior actions separate site 2 departures, 9 needed for all saved actions in this suffix class')
o=io.StringIO(newline='')
w=csv.writer(o,lineterminator='\n')
w.writerow(['residue','past_9_oldest_first','next'])
for (s,p),actions in sorted(nine.items()):w.writerow([s,p,next(iter(actions))])
path=here/'saved_contexts.csv'
import sys
if sys.argv[1:]==['--write']:path.write_bytes(o.getvalue().encode())
else: assert path.read_bytes()==o.getvalue().encode()
# A cyclic six-move return consists of two C words and six A or B words.
parts={'A':'WM','B':'MW','C':'WWW'}
def rep(t):return min(t[i:]+t[:i] for i in range(len(t)))
def flip(t):return rep(t[::-1].translate(str.maketrans('AB','BA')))
def contexts(w,k):
    t=''.join(parts[z] for z in w)
    d={}
    s=1
    for i,c in enumerate(t):
        p=(t+t)[18+i-k:18+i]
        if (s,p) in d and d[s,p]!=c:return None
        d[s,p]=c
        s=(s+(1 if c=='M' else -1))%3
    assert s==1 and t.count('M')==6 and len(t)==18
    return d
all_words={rep(''.join(w)) for w in product('ABC',repeat=8) if w.count('C')==2}
assert len(all_words)==228
def test(k):
    possible=[(w,w.count('A'),contexts(w,k)) for w in sorted(all_words) if contexts(w,k)]
    direct=[w for w,a,h in possible if a==3]
    mixed=[(w,v) for w,a,h in possible for v,b,j in possible if a<3<b and all(h[m]==j[m] for m in h.keys()&j.keys())]
    return direct,mixed
for k in range(4):assert test(k)==([],[])
d,m=test(4)
assert d==['AACABCBB','AACBBABC','AACBBCAB'] and m==[]
assert [w for w in d if flip(w)==w]==['AACABCBB'] and flip(d[1])==d[2]
for w in d:
    g=contexts(w,4)
    assert len(g)==18
    counts=Counter((s,a) for (s,p),a in g.items())
    assert [counts[s,'M'] for s in range(3)]==[3,3,0]
    assert [counts[s,'W'] for s in range(3)]==[2,5,5]
    assert all(((s+(1 if c=='M' else -1))%3,p[1:]+c) in g for (s,p),c in g.items())
print('PASS 228 cyclic classes. Shortest suffix for any such return = 4. Three tours, one self-reflected.')
for w,v in combinations(d,2):
    x,y=contexts(w,4),contexts(v,4)
    assert sum(x[m]!=y[m] for m in x.keys()&y.keys())==4
print('PASS no pair of the three minimal tours shares a deterministic rule')
for n in range(18):
    for j in range(6):
        ll=[l for l in range(36) if int(rows[n,l]['j'])==j]
        assert len({past(n+18,l,18) for l in ll})==len(ll)
        if (j-n)%3==0:
            assert {past(n,l,2) for l in ll}=={'WW','MW'}
            assert all((past(n,l,2)=='WW')==(rows[n,l]['move_or_wait']=='M') for l in ll)
print('PASS 8 distinct periodic futures at each position-1 site. WW uniquely selects the position-0 group.')
