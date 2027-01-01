"""Exact stock, incidence and phase-prefix tests. Requires Python, no fit or external module."""
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as F

J=range(6)
B=((8,5,5),(5,8,8),(5,2,8))
def stock(z):return tuple(B[z[j]][z[(j+1)%6]] for j in J)
def div(f):return tuple(f[j-1]-f[j] for j in J) # signed current j -> j+1
def advance(z,i):return tuple((k-(j==i))%3 for j,k in enumerate(z))
def add(a,b):return tuple(i+j for i,j in zip(a,b))
def lags(z):return tuple((2+z[j]-z[(j+1)%6])%3-1 for j in J)
for n in range(18):
 z=tuple((j-n)%3 for j in J)
 x=stock(z)
 y=stock(tuple((k-1)%3 for k in z))
 f=tuple((-3,0,-3)[k] for k in z)
 fp=tuple((0,3,0)[k] for k in z)
 assert add(x,div(f))==add(x,div(fp))==y
 assert all(b-a==3 for a,b in zip(f,fp))
 for j,k in enumerate(z):
  diff=x[j]-x[(j+1)%6]
  if not diff:assert fp[j]==0 and f[j]==-3
  else:assert F(fp[j],diff)==int(k==1)
 assert sum(fp)==6 and sum(f)==-12
print('PASS 18 endpoint matches, difference a uniform cycle of 3. Opposite displacement +6 versus -12 per round.')
states={z for z in product(range(3),repeat=6) if sum(lags(z))==0}
graph=defaultdict(set)
back=defaultdict(set)
count=Counter()
choice={}
for z in states:
 d=lags(z)
 x=stock(z)
 for j,k in enumerate(z):
  if not d[j-1]<=0<=d[j]:continue
  u=advance(z,j)
  y=stock(u)
  demand=(3,3,0)[k]
  assert y[j-1]-x[j-1]==x[j]-y[j]==demand
  gap=x[j]-x[j-1]
  count[demand,gap]+=1
  if demand and not gap:continue
  if demand:assert gap in (3,6)
  graph[z].add(u)
  back[u].add(z)
  choice[z,u]=(demand,gap)
seed=(0,1,2)*2
def reach(g):
 seen={seed}
 todo=[seed]
 while todo:
  for u in g[todo.pop()]-seen:seen.add(u);todo.append(u)
 return seen
seen=reach(graph)
assert len(states)==423 and sum(count.values())==1260
assert {g:count[3,g] for g in [0,3,6]}=={0:210,3:420,6:210}
assert len(seen)==183 and seen=={z for z in states if 2 not in stock(z)}
assert seen.issubset(reach(back))
rows=Counter(choice[z,u] for z in seen for u in graph[z])
assert rows=={(3,3):240,(0,0):108,(0,-3):54,(0,3):54}
print('PASS 183 profiles without a 2, all mutually accessible. 240 positive moves at gap 3 and 216 silent.')
# A stricter comparison uses a nonzero historical pair response on every mark.
from itertools import permutations
picks=Counter()
for p in permutations(J):
 z=seed
 strict=True
 for j in p:
  u=advance(z,j)
  if (z,u) not in choice:break
  a,h=choice[z,u]
  strict &= a==h
  z=u
 else:
  live=all(p.index(j)<p.index(j-1)<p.index((j-2)%6) for j in (1,4))
  picks[strict,live]+=1
assert picks=={(True,False):26,(False,True):20,(False,False):134}
print('PASS 180 scalar orders, 26 requiring a nonzero response on silent marks and 20 with the earlier live-angle timing. No overlap.')
from itertools import combinations
# All nonempty old-cohort subsets at the intermediate 8,5 comparison fit capacity.
opening=(12,17,22,27,32)
subs=[s for a in range(1,6) for s in combinations(opening,a)]
assert len(subs)==31 and Counter(map(len,subs))=={1:5,2:10,3:10,4:5,5:1}
assert all(F(len(s),36)<=min(F(8,36),1-F(5,36)) for s in subs)
assert len(list(combinations(opening+(3,7,35),3)))==56
print('PASS 31 capacity examples, 10 old-cohort triples, 56 unrestricted triples after receipt. No admission inferred.')
