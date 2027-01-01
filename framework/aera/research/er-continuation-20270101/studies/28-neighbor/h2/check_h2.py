"""Exact H2 comparison bounds and outward rational enclosures. Optional source replay."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import csv,sys,runpy
if not __debug__:raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parents[1]
with (root/'input/all_steps.csv').open() as f:
    rows={(r['phase_before'],r['mark']):r for r in csv.DictReader(f)}
assert len(rows)==108
def walk(q,w,seq=()):
    if len(w)==6:
        yield w,seq
        return
    for i in range(6):
        j=str(i)
        if j in w or (q,j) not in rows:continue
        r=rows[q,j]
        c=list(map(int,r['stocks_before'].split()))
        d=int(r['debit'])
        c[i]-=d
        c[i-1]+=d
        g=[c[k]+c[(k+1)%6] for k in range(6)]
        e=tuple(F(v,max(g)) for v in g)
        v=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
        assert all(list(map(int,r['stocks_before'].split()))==c for (a,_),r in rows.items() if a==v)
        yield from walk(v,w+j,seq+(e,))
D=[dict(walk(q,'')) for q in ('012012','201201','120120')]
assert [len(v) for v in D]==[20]*3
assert min(min(e) for v in D for s in v.values() for e in s)==F(5,8)
A,B='210543','215043'
X,Y='521043','521403'
for a,b,idx,changed in [(A,B,2,[0,1,2,3,4]),(X,Y,3,[2,4])]:
    s,t=D[1][a],D[1][b]
    assert [i for i in range(6) if s[i]!=t[i]]==[idx]
    assert [k for k in range(6) if s[idx][k]!=t[idx][k]]==changed
# Exact fractions from the archived runner only.
p=F(81,100)
u=F(1,10)
m=F(11,100)
v=1-m
l=F(9,10)*F(67,100)
b=F(9,10)*F(33,100)
def low(t):
    return u*F(5,8)*(1-p**t)/(1-p)+m+v*(l*m+b/2)*(1-(l*v)**(t-1))/(1-l*v)
assert low(7)>F(3,4)
def envelope(i,xy,series,start=7):
    x,y=xy
    S=[]
    for t,e in enumerate(series,start):
        x=p*x+u*(e[i]-e[5])
        s=x+v*y
        S.append(s)
        y=l*v*y+b*max(0,s)/(2*(low(t) if t<7 else F(3,4)))
    return (x,y),S
def step(i,xy,r,start=7):
    return tuple(map(max,zip(*(envelope(i,xy,d,start)[0] for d in D[r].values()))))
boxes=[(6,33),(66,57),(42,41),(0,31),(39,36)]
for i,pair in enumerate(boxes):
    box=tuple(F(z,1000) for z in pair)
    initial=step(i,(0,0),0,1)
    later=step(i,step(i,step(i,box,1),2),0)
    assert all(max(g,h)<=k for g,h,k in zip(initial,later,box)),(i,initial,later,box)
    for w in (A,B):
        _,S=envelope(i,box,D[1][w])
        assert max(S[4:])<0
        if i==2:assert max(S[2:])<0
print('PASS invariant bounds for every synchronized prefix from zero. Slot 2 cannot maximize from sample 3, slot 5 is the unique maximum on samples 5 and 6.')
# Outward rounding prevents exponential growth of rational denominators.
scale=2**80
def down(z):return F((z*scale)//1,scale)
def up(z):return -down(-z)
def exact(seq):
    J=L=H=[F(0)]*6
    for k,w in enumerate(seq):
        for e in D[k%3][w]:
            J=[p*j+u*q for j,q in zip(J,e)]
            R=[m+v*h for h in L]
            S=[m+v*h for h in H]
            z=[x+y for x,y in zip(J,R)]
            t=[x+y for x,y in zip(J,S)]
            a=[(1+x/max(t))/2 for x in z]
            c=[min(1,(1+x/max(z))/2) for x in t]
            L=[down(l*x+b*y) for x,y in zip(R,a)]
            H=[up(l*x+b*y) for x,y in zip(S,c)]
            assert all(0<x<=y<1 for x,y in zip(L,H))
            yield (z,t,a,c,L,H)
def leaders(d):
    z,t=d[:2]
    i=z.index(max(z))
    assert all(z[i]>t[j] for j in range(6) if j!=i)
    return i
def above(a,b,i,j):return a[i][j]>b[i+1][j]
delays=Counter()
for w in D[0]:
    a,d=[list(exact([w,s,'054321'])) for s in [A,B]]
    h=[leaders(x) for x in a[8:]]
    k=[leaders(x) for x in d[8:]]
    assert h==[5]*6+[3]*4
    assert k in ([5]*6+[3]*4,[5]*5+[3]*5)
    ix=k.index(3)+8
    assert above(a[ix],d[ix],2,5)
    delays[ix-11]+=1
assert delays=={2:7,3:13}
print('PASS all 20 short prefixes. The delayed denominator changes through contact 3 at additional mark 2 or 3.')
prefix=['104325','210543','032154','105432']
a,d=[list(exact(prefix+[s])) for s in [A,B]]
assert list(map(leaders,a[-4:]))==[5,5,5,5]
assert list(map(leaders,d[-4:]))==[4,4,5,5]
assert all(above(a[j],d[j],2,5) for j in [-4,-3]) and above(a[-1],d[-1],4,5)
print('PASS longer prefix. Slot 4 changes the earlier candidate and the final corridor memory at 5.')
a,d=[list(exact(['431025',s])) for s in [X,Y]]
assert list(map(leaders,a[-3:]))==[4,4,5]
assert list(map(leaders,d[-3:]))==[1,2,2]
assert all(d[-1][0][5]>d[-1][1][j] for j in (0,1,3,4))
assert a[-1][1][2]<d[-1][0][5] and d[-1][0][2]>a[-1][1][5]
assert above(a[-1],d[-1],2,5) and above(a[-1],d[-1],4,5)
print('PASS alternate silent swap. Slot 2 alone exceeds slot 5 on the second history at the boundary.')
if len(sys.argv)>1:
    g=runpy.run_path(str(root/'selection/check_selection.py'))
    for seq in [prefix+[w] for w in (A,B)]+[['431025',w] for w in (X,Y)]:
        out=g['control'](g['passage'](''.join(seq)))
        for ref,obs in zip(list(exact(seq))[-3:],out[-3:]):
            assert [j for j,x in enumerate(obs['candidate'][:6]) if x==1]==[leaders(ref)]
            for field,i in [('candidate',2),('corridor_memory',4)]:
                for x,lo,hi in zip(obs[field],ref[i],ref[i+1]):
                    assert abs(x-float(lo))<128*sys.float_info.epsilon and abs(x-float(hi))<128*sys.float_info.epsilon
    print('PASS both new pairs agree with the pinned H2 source functions.')
