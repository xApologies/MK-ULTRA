from collections import Counter,defaultdict,deque
from pathlib import Path
import csv
raw=list(csv.DictReader((Path(__file__).resolve().parents[1]/'input'/'all_steps.csv').open()))
M={};P={}
for a in raw:
    z=tuple(int(i) for i in a['phase_before'])
    j=int(a['mark'])
    assert (z,j) not in M
    r=(a['stocks_before'],a['pending_before'])
    assert P.setdefault(z,r)==r
    M[z,j]=int(a['debit']),tuple(map(int,a['stocks_before'].split()))
def advance(z,j):
    return tuple((u-(i==j))%6 for i,u in enumerate(z))
def obs(q):return tuple((q[i]-q[(i+1)%6])%6 for i in range(6))
def moves(q):
    for j in range(6):
        if m:=M.get((tuple(v%3 for v in q),j)):yield j,m[0],m[1],advance(q,j)
base=(0,4,2,0,4,2)
V={base};todo=deque(V);A=[]
while todo:
    v=todo.popleft()
    for j,d,stock,w in moves(v):
        if w not in V:
            todo.append(w);V.add(w)
        A.append((v,j,d,stock,w))
assert len(M)==108 and len(P)==63
assert (len(V),len(A))==(126,216)
for v,j,d,st,w in A:
    z=tuple(vv%3 for vv in w)
    assert tuple(int(k) for k in P[z][0].split())==tuple(s+d*((i==(j-1)%6)-(i==j)) for i,s in enumerate(st))
    assert P[z][1]==next(a['pending_after'] for a in raw if a['phase_before']==''.join(str(s%3) for s in v) and int(a['mark'])==j)
assert Counter((d,st[j]-st[j-1],obs(v)[j-1],obs(w)[j-1])for v,j,d,st,w in A)=={(3,3,2,3):144,(0,3,1,2):60,(0,0,2,3):12}
assert Counter(obs(v)[(j+2)%6] for v,j,d,st,w in A if d)=={2:84,1:36,3:24}
print('PASS 126 signed states and 216 marks. All 144 positive transfers fire with cosine -1/2. Opposite cosines match on 84.')
def route(v,w):
    todo=deque([(v,())]); seen={v}
    while todo:
        q,l=todo.popleft()
        if q==w:return l
        for i,d,st,r in moves(q):
            if r not in seen:seen.add(r);todo.append((r,l+(i,)))
    raise ValueError
def replay(q,l):
    pos=[];seq=[q]
    for i in l:
        _,d,st,w=next(t for t in moves(q) if t[0]==i)
        if d:pos.append(i)
        q=w
        seq.append(q)
    for s,k in enumerate(reversed(l),1):
        q=tuple((v+(i==k))%6 for i,v in enumerate(q))
        assert q==seq[-s-1]
    return seq,tuple(pos)
for q in V:route(q,base)
def phase(q):return tuple(v%3 for v in q)
G=defaultdict(dict);chain=Counter();last={};positive=defaultdict(set)
def scan(q0,q,j,word,lbl,path,acts):
    assert q not in path
    for i,d,st,w in moves(q):
        if i==j and d:
            r=G[q0,q,j,len(word)]
            if lbl not in r:r[lbl]=word
            chain[lbl]+=1
            mark=next(i for i in word[::-1] if i in (j,(j-1)%6))
            key=(q0,q,j,len(word))
            sign=(mark==j)
            assert last.setdefault((key,sign),lbl)==lbl
            positive[(key,tuple(i for i in acts))].add(lbl)
        else:
            scan(q0,w,j,word+(i,),lbl+((obs(w)[j-1],) if i in (j,(j-1)%6) else ()),path|{q},acts+((i,) if d else ()))
for v,j,d,st,w in A:
    if d:scan(v,w,j,(j,),(obs(w)[j-1],),set(),(j,))
print(Counter(len(u) for u in G.values()),chain,Counter(len(v) for v in positive.values()),len({k for (k,_),z in positive.items() if len(z)>1}))
assert chain=={(3,2):16992,(3,2,1,2):55056,(3,2,3,2):1872}
assert sum(chain.values())==73920 and Counter(map(len,G.values()))=={1:432,2:432}
assert Counter(map(len,positive.values()))=={1:6168,2:432}
assert {k for (k,_),z in positive.items() if len(z)>1}=={k for k,z in G.items() if len(z)>1}
assert all(set(z)=={(3,2,1,2),(3,2,3,2)} for z in G.values() if len(z)>1)
print('PASS endpoints plus the identity of the last marked endpoint resolve all compressed words in these classes.')
s=(0,3,0,5,3,2); e=(4,2,0,5,3,0)
start=route(base,s)
u=(0,1,5,0,5);v=(0,1,5,5,0)
for l,exp in [(u,(2,3,3,2,3,2)),(v,(2,3,3,2,1,2))]:
    seq,pos=replay(s,l+(0,))
    assert pos==(0,1,5,0) and seq[-2]==e
    assert tuple(obs(q)[5] for q in seq[:-1])==exp
    assert P[phase(e)]==('8 5 5 5 8 5','3')
back=(0,)+route(advance(e,0),s)
cycle=u+back+v+back
for i in range(2):
    assert replay(base,start+cycle*i)[0][-1]==s
assert replay(s,cycle)[0][-1]==s
print('PASS single projected walk, prefix',start,'and repeatable cycle',cycle)
# A stricter control, returning to the synchronized wave every six marks.
def rounds(q):
    def gen(r,word):
        if len(word)==6:
            yield word
        for i,_,_,w in moves(r):
            if i not in word: yield from gen(w,word+(i,))
    return list(gen(q,()))
layers=[]
for n in range(12):
    q=tuple((u-n)%6 for u in base)
    options=rounds(q)
    assert len(options)==20
    l=tuple((i+n)%6 for i in (4,3,2,1,0,5))
    if n==1:l=(2,1,0,5,4,3)
    if n==7:l=(2,1,5,0,4,3)
    assert l in options
    layers.append(l)
sync=sum(layers,())
loaded,paid=replay(base,sync)
assert loaded[0]==loaded[36]==loaded[72]==base
assert paid[:24]==paid[24:] and len(paid)==48
assert [k for k in range(37) if loaded[k]!=loaded[k+36]]==[9]
assert [obs(loaded[k])[5] for k in (9,45,12,48)]==[3,1,2,2]
assert all(loaded[k]==tuple((u-k//6)%6 for u in base) for k in range(0,73,6))
assert sync[12]==sync[48]==0
assert all(M[phase(loaded[k]),0][0]==3 for k in (4,12,40,48))
assert all(M[phase(loaded[k]),0][0]==0 for k in range(72) if k%36 in range(5,12) and sync[k]==0)
assert tuple(i for i in sync[:12] if i in (5,0))[-1]==5 and tuple(i for i in sync[36:48] if i in (5,0))[-1]==0
print('PASS 12 synchronized rounds. Two identical six-round records of positive donors, one differing intermediate state.',layers)
saved=list(csv.DictReader((Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open()))
for n in range(12):
    refs=sorted((s for s in saved if int(s['n'])==n),key=lambda s:int(s['j']))
    q=loaded[n*6]
    assert tuple(int(s['Z_angle_mod6']) for s in refs)==q
    assert tuple(int(s['C_in_units36']) for s in refs)==tuple(map(int,P[phase(q)][0].split()))
    assert tuple(int(s['C_out_units36']) for s in refs)==tuple(map(int,P[phase(loaded[(n+1)*6])][0].split()))
    for i,j in enumerate(layers[n]):
        assert int(refs[j]['sent_to_jminus1_units36'])==M[phase(loaded[6*n+i]),j][0]
print('PASS exact synchronized phase, stocks in/out, and donor amounts against all 72 archived site rows for rounds 0 through 11.')
