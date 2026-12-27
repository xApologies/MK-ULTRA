from itertools import combinations,product
from fractions import Fraction
from collections import Counter
L='ABCDEF'
# Native lengths from Fig. 6.3 in exact quarters
raw='AB 1 BC 1.5 CD 1 DE .75 EF 1.25 FA 1.5 AD 2.5 BE 1.25'.split()
edges={tuple(s): int(4*Fraction(v)) for s,v in zip(raw[::2],raw[1::2])}
def distances(edges):
 m={(p,q):(0 if p==q else 9999) for p,q in product(L,repeat=2)}
 for (p,q),length in edges.items():m[p,q]=m[q,p]=length
 for r in L:
  for p,q in product(L,repeat=2):m[p,q]=min(m[p,q], m[p,r]+m[r,q])
 return m
d=distances(edges)
assert [[d[i,j] for j in L]for i in L]==[[0,4,10,10,9,6],[4,0,6,8,5,10],[10,6,0,4,7,12],[10,8,4,0,3,8],[9,5,7,3,0,5],[6,10,12,8,5,0]]
def via(m,p,q):return min(m[p,k]+m[k,q] for k in L if k not in [p,q])
assert {tuple(sorted(e)) for e in edges}=={(p,q) for p,q in combinations(L,2) if d[p,q]<via(d,p,q)}
total=0
for g in combinations(L[1:],2):
 x='A'+''.join(g);y=''.join(p for p in L if p not in x)
 star=d.copy();same={}
 for side,opposite in [(x,y),(y,x)]:
  for p,q in combinations(side,2):
   v=max(abs(d[p,t]-d[q,t]) for t in opposite)
   same[p,q]=star[p,q]=star[q,p]=v or 1
 assert all(star[p,q]<=star[p,r]+star[r,q] for p,q,r in product(L,repeat=3))
 mandatory={};optional={}
 for p,q in product(x,y):
  (mandatory if d[p,q]<via(star,p,q) else optional)[p,q]=d[p,q]
 assert all((p,q) in edges or (q,p) in edges for p,q in mandatory)
 if x=='ABF':
  print('D*',same,'Via',[[via(star,p,q)/4 for q in y] for p in x])
  print('forced',mandatory,'optional',optional)
  assert {''.join(t)for t in mandatory}=={'AD','BC','BE','FE'}
 for mask in product([False,True],repeat=len(optional)):
  law={k:v for (k,v),m in zip(optional.items(),mask) if m}
  assert distances(same|mandatory|law)==star
  total+=1
 print(x,y,2**len(optional))
print('all graph completions audited',total)
