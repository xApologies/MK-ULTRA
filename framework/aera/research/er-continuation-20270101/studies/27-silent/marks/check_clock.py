"""All reachable ordered histories of the archived projection. No floating point."""
from collections import defaultdict, deque, Counter
from pathlib import Path
import csv, hashlib
from itertools import permutations
p=Path(__file__).resolve().parents[1]/'input'/'all_steps.csv'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd'
rows=list(csv.DictReader(p.open()))
M={}
for a in rows:
    z=tuple(map(int,a['phase_before']))
    i=int(a['mark']);d=int(a['debit'])
    assert (z,i) not in M and d in (0,3)
    assert (z[i]==2)==(d==0)
    M[z,i]=d
assert len(M)==108
base=(0,4,2,0,4,2)
def profile(q):return tuple(x%3 for x in q)
def shift(q,i):return tuple((v-(k==i))%6 for k,v in enumerate(q))
def arcs(q):
    for i in range(6):
        d=M.get((profile(q),i))
        if d is not None:yield i,d,shift(q,i)
def frame(q,j):return ''.join(str(q[(j+i)%6]%3) for i in range(6))
V={base};todo=deque(V)
while todo:
    q=todo.popleft()
    for i,d,w in arcs(q):
        if w not in V:V.add(w);todo.append(w)
T={q:tuple(arcs(q)) for q in V}
assert len(T)==126 and sum(map(len,T.values()))==216
def replay(q,word):
    states=[q];paid=[]
    for i in word:
        d=M[profile(q),i]
        if d:paid.append(i)
        q=shift(q,i);states.append(q)
    return states,tuple(paid)
def layers(q):
    def rec(q,l):
        if len(l)==6:yield l
        for i,d,w in T[q]:
            if i not in l:yield from rec(w,l+(i,))
    return sorted(rec(q,()))
lag={s:i+1 for i,s in enumerate(('120200','120220','120120','120020','122020','112020'))}
def test(j):
    k=(j-1)%6
    first=(base,None,None,())
    Q=deque([first]); track={first:()};memo=defaultdict(dict);outcomes=set()
    while Q:
        v=Q.popleft()
        q,sil,last,h=v
        for i,d,w in T[q]:
            if i==j and d:
                assert sil in (None,j)
                if q[j]%3==0:assert last in (None,k)
                if q[j]%3==1 and last is not None:
                    assert sil==j
                    z=frame(q,j)
                    outcomes.add((z,last==k))
                    r=lag[z]
                    assert (last==k)==(len(h)>=r and bool(h[-r]))
                    if len(h)==6:memo[q,h[-5:]][last]=track[v]
            e=i in (j,k)
            y=(w,i if e and d==0 else sil,i if e else last,(h+(int(i==k and d>0),))[-6:])
            if y not in track:
                track[y]=track[v]+(i,);Q.append(y)
    assert outcomes=={(z,z0) for z in lag for z0 in (True,False)}
    ambiguous=[(key,m) for key,m in memo.items() if len(m)==2]
    assert ambiguous
    return len(track),ambiguous
# The synchronized block requires a single lag-three read.
for n in range(6):
    q=tuple((x-n)%6 for x in base)
    LL=layers(q);assert len(LL)==20
    orders=Counter();coarse=defaultdict(set)
    for l in LL:
        states,paid=replay(q,l)
        E=states[-1]
        out=[]
        for j in ((n+2)%6,(n+5)%6):
            k=(j-1)%6
            assert frame(E,j)=='120120' and M[profile(E),j]==3
            assert M[profile(states[l.index(j)]),j]==0
            assert M[profile(states[l.index(k)]),k]==3
            flag=l.index(k)>l.index(j)
            assert flag==(l[3]==k)
            out.append(flag)
        coarse[paid].add(tuple(out));orders[tuple(out)]+=1
    assert orders=={(True,False):1,(False,True):1,(False,False):18}
    assert len(coarse)==6 and Counter(map(len,coarse.values()))=={1:4,2:2}
A=(2,1,0,5,4,3);B=(2,1,5,0,4,3);init=(4,3,2,1,0,5)
def check():
    print('PASS debit iff pre-phase is 0 or 1. 108 projected rows, 126 signed states, 216 transitions.')
    counts=[]
    for j in range(6):
        t,b=test(j);counts.append(t)
        if j==0:
            for (q,h),m in b[:1]:
                print('Five-lookback collision for donor 0',q,h,sorted(m.items()))
    print('PASS latest silence on either endpoint, if observed, belongs to the current donor. Exact finite memory states per donor:',counts)
    print('PASS receiver payment at the phase-selected lag resolves all primed phase-1 decisions. Five recent flags cannot always do so.')
    print('PASS all 120 synchronized orders. For each of the next two first donors the fourth mark identifies the ordering.')
if __name__=='__main__':check()
