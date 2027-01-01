from itertools import product,combinations
from fractions import Fraction as F
import sympy as s
def cut(E,S):return tuple(int((a in S)!=(b in S)) for a,b in E)
def assembly(V,E,r):
 N={i:[] for i in V}
 for i,j in E:N[i].append(j);N[j].append(i)
 nu={i:max(r[e] for e in E if i in e)/2 for i in V}
 y={(i,j):(nu[i]+nu[j]-r[i,j])/2 for i,j in E}
 x={i:nu[i]-sum(y[e] for e in E if i in e) for i in V}
 assert min(y.values())>=0 and min(x.values())>=0
 controls=[({i},v) for i,v in x.items()]+[(set(e),v) for e,v in y.items()]
 out=[F(0)]*len(E)
 for S,v in controls:
  for k,bit in enumerate(cut(E,S)):out[k]+=bit*v
 assert out==[r[e] for e in E]
 return controls
V=list(product(range(4),repeat=3))
E=[(a,tuple((b+int(i==j))%4 for j,b in enumerate(a))) for a in V for i in range(3)]
assert len(E)==192
M={e for e in E if e[0][0]%2==0 and e[1][0]==e[0][0]+1}
assert len(M)==32 and len({i for e in M for i in e})==64
for h in [F(1),F(6,5),F(5,4)]:
 for which in [M,set(E[::3]),set(E[::5]),set(E[::7])]:
  r={e:h if e in which else F(1) for e in E}
  ctr=assembly(V,E,r)
  if h<F(5,4):assert all(val>0 for S,val in ctr if len(S)==1)
  if h==F(5,4) and which==M:assert all(val==0 for S,val in ctr if len(S)==1)
d,h,l=s.symbols('d h l',positive=True)
assert s.expand((d-1)*h-(h+(d-1)*l)-((d-2)*h-(d-1)*l))==0
print('192 bonds, 256 local event labels, 12 exact rate arrays including tight perfect matching')
# All 16 configurations in one cut orbit of K5. Two different rates for each bond.
V=list(range(5));E=list(combinations(V,2))
states=[cut(E,{i for i in V[:-1] if mask>>i&1}) for mask in range(16)]
assert len(set(states))==16
generator=s.zeros(16)
for index,state in enumerate(states):
 rates={e:F(31+(j%3+1)*(2*state[j]-1),31) for j,e in enumerate(E)}
 for S,val in assembly(V,E,rates):
  other=tuple(a^b for a,b in zip(state,cut(E,S)))
  generator[index,states.index(other)]+=val
  generator[index,index]-=val
assert generator*s.ones(16,1)==s.zeros(16,1)
assert generator.rank()==15
for k in range(len(E)):
 project=s.Matrix([[1-b[k],b[k]] for b in states])
 a=1-s.Rational(k%3+1,31);b=2-a
 assert generator*project==project*s.Matrix([[-a,a],[b,-b]])
print('Full 16-state cut generator, rank 15, all 10 projected rate matrices verified')
