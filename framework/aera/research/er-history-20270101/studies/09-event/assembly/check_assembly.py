"""Finite verification of the two-phase comparison. No E_B or ER activations are fabricated."""
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
import csv
import sympy as sy
src=Path(__file__).resolve().parents[1]/'source'
def read(path):
    with (src/path).open() as f:return list(csv.DictReader(f))
record=read('joint_history.csv')
strands=read('strand_history.csv')
assert len(record)==108 and len(strands)==648
sites=range(6)
# The temporal transition on the centered triple is minus the cyclic shift.
a,b=sy.symbols('a b', real=True)
X=lambda a,b:sy.Matrix([a,-b,b-a])
P=sy.Matrix([[0,0,1],[1,0,0],[0,1,0]])
R=2*sy.ones(3,3)/3-P
assert R*X(a,b)==X(a-b,a) and R**2*X(a,b)==X(-b,a-b)
assert R.T*R==sy.eye(3) and R.det()==1
assert R**6==sy.eye(3) and len({tuple(R**k) for k in sites})==6
rot=[R**k for k in sites]
assert [sy.trace(rot[2+d]) for d in [-1,0,1]]==[2,0,-1]
for t in record:
    j,n=int(t['j']),int(t['n'])
    assert (rot[(2*j+n)%6]*X(2,1))[0]==int(t['H_over_h'])
    assert (2*j+n+int(t['Z_angle_mod6']))%6==0
for k,l in product(sites,repeat=2):
    G=rot[l]*rot[k].T
    assert R*G==rot[(l+1)%6]*rot[k].T
    assert G*R.T==rot[l]*rot[(k+1)%6].T
print('PASS exact rational SO(3) update, incident edge conjugations and 108 synchronized field phases')
# In units 1/18, Re(Y),Re(xi Y),Re(xi^2 Y) with zero sum.
x,y=sy.symbols('x y',real=True)
w=(x,y,-x-y)
def c(k,d):
    return {-1:2-w[(k+1)%3],0:3+w[(k-1)%3],1:4}[d]
def s(k):return 1-w[(k+1)%3]
def wrap(i):return (i+1)%3-1
for k,d in product(range(3),range(-1,2)):
    outgoing_error=c(k-1,wrap(d-1))-c(k,d)+s(k)
    incoming_error=c(k,wrap(d+1))-c(k,d)-s(k+1-d)
    assert sy.expand(outgoing_error)==3*(d==-1)
    assert sy.expand(incoming_error)==-3*(d==1)
print('PASS arbitrary-phase local debit, credit and both exact 1/6 defects')
# Exact 1/36 units for the saved initial phase. z_j = j - m_j mod 3.
def lags(z):return tuple(wrap(1+z[j]-z[(j+1)%6]) for j in sites)
def stock(z):return tuple({-1:(5,5,2),0:(5,8,5),1:(8,8,8)}[d][k] for d,k in zip(lags(z),z))
def advance(z,j):
    return tuple((k-int(i==j))%3 for i,k in enumerate(z))
def fire(z,j):
    d=lags(z)
    return d[j-1]<=0<=d[j]
def sent(z,j):return (3,3,0)[z[j]]
def matches(z,j):
    h=list(stock(z))
    h[j]-=sent(z,j)
    h[j-1]+=sent(z,j)
    return tuple(h)==stock(advance(z,j))
states={z for z in product(range(3),repeat=6) if sum(lags(z))==0}
assert len(states)==423
edges=defaultdict(set)
back=defaultdict(set)
tally=Counter()
for z in states:
    assert min(stock(z))>0 and sum(stock(z))==36
    for j in sites:
        nxt=advance(z,j)
        assert matches(z,j)==fire(z,j)
        tally[fire(z,j),sum(stock(nxt))==36]+=1
        if fire(z,j):
            assert nxt in states
            edges[z].add(nxt)
            back[nxt].add(z)
    assert edges[z]
seed=(0,1,2)*2
for graph in [edges,back]:
    seen={seed}
    todo=[seed]
    while todo:
        y0=todo.pop()
        for z in graph[y0]-seen:
            seen.add(z)
            todo.append(z)
    assert seen==states
assert tally=={(True,True):1260,(False,True):342,(False,False):936}
print('PASS 423 reachable residue states, 1260 compatible advances. 342 false positives from total balance alone.')
# Labeled stage histories repeat after 18 steps. Each event uses only the cohort
# from the sender's own starting layer, including in partially overlapping rounds.
L=defaultdict(set)
M=defaultdict(set)
for row in strands:
    n,j,i=int(row['n']),int(row['j']),int(row['label'])
    L[n,j].add(i)
    go=row['move_or_wait']=='M'
    assert int(row['arrival_j'])==(j-go)%6
    assert int(row['delta_angle_sixths'])==2*go-1
    if go:M[n,j].add(i)
for row in record:
    n,j=int(row['n']),int(row['j'])
    assert len(L[n,j])==int(row['C_in_units36'])
    assert len(M[n,j])==int(row['sent_to_jminus1_units36'])
    assert L[(n+1)%18,j]==(L[n,j]-M[n,j])|M[n,(j+1)%6]
def contents(m):
    assert all(abs(m[j]-m[j-1])<=1 for j in sites)
    result=[]
    for j,n in enumerate(m):
        k=(j+1)%6
        q=L[n%18,j].copy()
        if m[k]>n:
            assert not q&M[n%18,k]
            q.update(M[n%18,k])
        elif m[k]<n:
            assert M[(n-1)%18,k]<=q
            q.difference_update(M[(n-1)%18,k])
        result.append(q)
    assert set.union(*result)==set(range(36))
    assert sum(map(len,result))==36
    return result
tested=0
for z in states:
    d=lags(z)
    for anchor in range(18,36):
        if (-anchor)%3!=z[0]:continue
        m=[anchor]
        for v in d[:-1]:m.append(m[-1]+v)
        assert tuple((j-m[j])%3 for j in sites)==z
        before=contents(m)
        assert tuple(map(len,before))==stock(z)
        for j in sites:
            if not fire(z,j):continue
            moving=M[m[j]%18,j]
            assert moving<=before[j]
            post=list(m)
            post[j]+=1
            expected=[s.copy() for s in before]
            expected[j].difference_update(moving)
            expected[j-1].update(moving)
            assert expected==contents(post)
            tested+=1
assert tested==1260*6
print('PASS',tested,'advances with the saved 36 labels at every possible layer modulo 18')
