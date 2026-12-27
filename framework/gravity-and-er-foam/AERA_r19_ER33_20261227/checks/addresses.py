from itertools import product,permutations
for col in [0,1]:
 cube=list(product(range(2),repeat=3))
 n={k:int(sum(k)%2==col) for k in cube}
 for x,y in product(range(2),repeat=2):
  assert n[x,y,0]+n[x,y,1]==1
  assert n[x,y,0]*n[x,y,1]==0
 b=[k for k in cube if n[k] and k[2]==0]
 t=[k for k in cube if n[k] and k[2]==1]
 dist=lambda x,y:sum(a!=b for a,b in zip(x,y))
 assert all(dist(x,y)==2 for x,y in product(b,t))
 matches=[tuple((1-x,y,1) for x,y,z in b),tuple((x,1-y,1) for x,y,z in b)]
 assert set(matches)==set(permutations(t))
 print('bottom',b,'top',t,'x and y matches',matches)
for a,b in product(list(product(range(3),repeat=4)),repeat=2):
 equal=all((a[x]==a[y])==(b[x]==b[y]) for x,y in product(range(4),repeat=2))
 pair=set(zip(a,b))
 assert equal==(len(set(a))==len(pair)==len(set(b)))
print("all 6561 four-record map pairs checked")
