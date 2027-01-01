"""Exact tests of two local histories. No imports from a source checkout."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product

if not __debug__:raise RuntimeError('Enable assertions')
A,B=(1,0,5),(4,3,2)
W=[w for w in permutations(range(6)) if tuple(i for i in w if i in A)==A and tuple(i for i in w if i in B)==B]
P=tuple(product(A,B))
def before(w,pair): return w.index(pair[0])<w.index(pair[1])
def corr(w,pairs): return tuple(before(w,pair) for pair in pairs)
def swap(w,i):return w[:i]+(w[i+1],w[i])+w[i+2:]
edges=[(w,swap(w,i),w[i:i+2]) for w in W for i in range(5) if w[i:i+2] in P]
assert len(W)==20 and len(edges)==30 and {e[2] for e in edges}==set(P)
assert all(v in W and [q for q in P if before(w,q)!=before(v,q)]==[p] for w,v,p in edges)
# For each possible observer check that every comparison class is connected
# by unobserved adjacent swaps. Works for arbitrary response alphabets.
for mask in range(1<<len(P)):
    J=[p for j,p in enumerate(P) if mask&(1<<j)]
    cls=defaultdict(set)
    adj=defaultdict(set)
    for w in W: cls[corr(w,J)].add(w)
    for w,v,p in edges:
        if p not in J:
            adj[w].add(v)
            adj[v].add(w)
    for group in cls.values():
        found={min(group)}
        while True:
            move=set().union(*(adj[w] for w in found))-found
            if not move:break
            found.update(move)
        assert found==group
print('PASS 20 orders, 30 adjacent swaps, nine cross comparisons and all 512 observation subsets.')
def touch(w,include_silent):
    def support(i):return {i,(i-1)%6} if i in [1,0,4,3] else ({i} if include_silent else set())
    return tuple(tuple(i for i in w if support(i)&{j,(j+1)%6}) for j in range(6))
def sensitive(f):return {p for w,v,p in edges if f(w)!=f(v)}
def partition(f):
    c=defaultdict(set)
    for w in W:c[f(w)].add(w)
    return set(map(frozenset,c.values()))
def ambiguous(f):
    return sum(len(group) for group in partition(f) if len({w[0] for w in group})>1)
assert sensitive(lambda w:w[0])=={(1,4)}
for flag,sizes in [(False,[4,4,12]),(True,[1,1,3,3,12])]:
    J={(1,3),(0,4)}
    if flag:J|={(5,4),(1,2)}
    f=lambda w:touch(w,flag)
    assert sensitive(f)==J
    assert partition(f)==partition(lambda w:corr(w,J))
    assert sorted(map(len,partition(f)))==sizes
    assert ambiguous(f)==12
    largest=max(partition(f),key=len)
    assert Counter(w[0] for w in largest)=={1:6,4:6}
assert [ambiguous(lambda w:w[-n:]) for n in range(1,7)]==[20,20,18,12,0,0]
U,V=(1,4,0,3,2,5),(4,1,0,3,2,5)
L,H=(4,1,3,0,2,5),(4,3,1,0,2,5)
assert all(w in W for w in (U,V,L,H))
assert touch(U,True)==touch(V,True) and touch(L,True)!=touch(H,True)
print('PASS three exposure classes, five including silent marks. Twelve remain split 6/6 on donor order. Five terminal site marks suffice and four fail.')
def loads(w):
    c=[5,8,5]*2
    for j in w:
        if j in (1,0,4,3):
            assert c[j]==8 and c[j-1]==5
            c[j],c[j-1]=5,8
    return tuple(c)
def pos(w):return tuple(j for j in w if j in (1,0,4,3))
def observed(w):
    pairs=[]
    for j in (1,4):
        pairs.append(tuple((loads(w[:k])[j],loads(w[:k])[j+1]) for k in range(1,7) if w[k-1] in {j,(j+2)%6}))
    return tuple(pairs)
assert partition(observed)==partition(lambda w:touch(w,False))
for w in W:
    assert loads(w)==(5,5,8)*2
    assert all(tuple(x-y for x,y in values)==(0,-3) for values in observed(w))
    assert all(tuple(sum(pair) for pair in values) in ((10,13),(16,13)) for values in observed(w))
for pair,k in [((U,V),1),((L,H),2)]:
    assert [i for i in range(7) if loads(pair[0][:i])!=loads(pair[1][:i])]==[k]
low,high=loads(L[:2]),loads(H[:2])
merged=loads(L[:3])
assert (low,high,merged)==((8,5,5,8,5,5),(5,8,8,5,5,5),(8,5,8,5,5,5))
assert [(c[1]-c[0],c[2]-c[3]) for c in (low,high)]==[(-3,-3),(3,3)]
def phase(w):return tuple((-2*j-w.count(j))%6 for j in (1,2))
assert [phase(w[:2]) for w in (L,H)]==[(3,2),(4,2)]
value=(2,1,-1,-2,-1,1)
assert [value[x]-value[y] for x,y in (phase(w[:2]) for w in (L,H))]==[-1,0]
for a,b,e in product((-1,1),repeat=3):
    signs1=(e*a,b)
    signs2=(a,e*b)
    assert signs1[0]*signs1[1]==signs2[0]*signs2[1]==e*a*b
    assert (signs1!=signs2)==(e==-1)
    assert (e*a)*(e*b)==a*b
print('PASS first and second prefix contrasts. Contact totals, continuity gaps, external gaps, sign products on both flip branches and projected phases.')
Z,O=F(0),F(1)
def normalize(x):
    return tuple((v-min(x))/(max(x)-min(x)) for v in x) if max(x)>min(x) else (Z,)*3
def gross(c):
    return tuple(F(3,25)*(c[j]+c[k])*s for (j,k),s in zip([(1,2),(4,5),(0,3)],(1,1,0)))
def run(c,mem=((Z,)*3,(Z,)*3)):
    oldM,oldL=mem
    surface=(O,O,Z)
    exchange=normalize(gross(c))
    M=tuple(F(9,10)*a+F(1,10)*b for a,b in zip(oldM,exchange))
    D=tuple(F(89,100)*a+F(11,100)*b for a,b in zip(oldL,surface))
    ctx=normalize([x+y for x,y in zip(M,D)])
    candidate=tuple((1+x)*m/2 for x,m in zip(ctx,surface))
    # The branch survives with the supplied algebraic controls.
    return candidate,(tuple(F(9,10)*x for x in M),
                      tuple(F(9,10)*(F(67,100)*y+F(33,100)*z) for y,z in zip(D,normalize(candidate))))
assert [sum(gross(c))/36 for c in (low,high)]==[F(1,15),F(13,150)]
assert [normalize(gross(c)) for c in (low,high,merged)]==[(O,O,Z),(O,F(5,8),Z),(O,F(10,13),Z)]
(c1,m1),(c2,m2)=map(run,(low,high))
assert c1==(1,1,0) and c2==(1,F(51,56),0)
assert m1[0][1]-m2[0][1]==F(27,800)
assert m1[1][1]-m2[1][1]==F(297,11200)
assert run(merged,m1)[0][1]-run(merged,m2)[0][1]==F(2518875,57340612)
print('PASS exact H2 control arithmetic. Candidate 1 vs 51/56, matched later candidate contrast 2518875/57340612. Replay separately for source code.')
# Exact matched-cycle persistence on the three-cell control.
# R2 conserves each pair sum, so the common normalized gross map stays fixed.
keep,fill=F(9,10),F(1,10)
retain,record=F(67,100),F(33,100)
hold,read=F(89,100),F(11,100)
r=keep**2
d0=m1[0][1]-m2[0][1]
l0=m1[1][1]-m2[1][1]
u0,v0=m1[0][0],m1[1][0]
assert u0==m2[0][0]==keep*fill and v0==m2[1][0]==keep*(retain*read+record)
assert 0<u0<r*u0+keep*fill<1
assert 0<v0<keep*(retain*(hold*v0+read)+record)<1
def scale(u,v):return keep*u+fill+hold*v+read
z0=scale(u0,v0)
def ab(z):return keep*(retain*hold+record*hold/(2*z)),keep*record*keep/(2*z)
a0,b0=ab(z0)
assert 0<a0<r<1 and 0<b0 and 0<z0<2
K=max(l0,b0*d0/(r-a0))
assert a0*K+b0*d0<=r*K
left,right=m1,m2
u,v,d,l=u0,v0,d0,l0
for k in range(48):
    z=scale(u,v)
    assert z0<=z<2
    ca,nextL=run(merged,left)
    cb,nextH=run(merged,right)
    gap=ca[1]-cb[1]
    assert all(t[0]>=t[1]>=t[2]==0 for t in (*left,*right))
    assert ca[0]==cb[0]==1 and ca[2]==cb[2]==0
    assert u==left[0][0]==right[0][0] and v==left[1][0]==right[1][0]
    assert d==left[0][1]-right[0][1]==d0*r**k and 0<l==left[1][1]-right[1][1]<=K*r**k
    assert gap==(keep*d+hold*l)/(2*z)
    assert 0<keep*d0*r**k/4<=gap<=(keep*d0+hold*K)*r**k/(2*z0)
    a,b=ab(z)
    assert 0<a<=a0 and 0<b<=b0
    u,v=r*u+keep*fill,keep*(retain*(hold*v+read)+record)
    d,l=r*d,a*l+b*d
    left,right=nextL,nextH
print('PASS exact matched tail. Invariant bounds, strict contraction after normalization, 48 rational cycles and both geometric bounds.')
