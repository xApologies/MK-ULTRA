"""Exact phase-to-R16 intertwining, without claims about native permission."""
from itertools import product,combinations,permutations
from collections import defaultdict
from fractions import Fraction as F
import sympy as S
J=range(6)
b=((8,5,5),(5,8,8),(5,2,8))
def lags(z):return tuple((2+z[j]-z[(j+1)%6])%3-1 for j in J)
def stock(z):return tuple(b[z[j]][z[(j+1)%6]] for j in J)
def apply(z,i):return tuple((z[j]-int(i==j))%3 for j in J)
states={z for z in product(range(3),repeat=6) if sum(lags(z))==0}
assert len(states)==423
graph=defaultdict(set)
tests=positive=0
for z in states:
    c=stock(z);d=lags(z)
    assert sum(c)==36 and min(c)>0
    for i in J:
        if not d[i-1]<=0<=d[i]:continue
        t=apply(z,i)
        assert t in states
        for j in J:
            if j not in (i,(i-1)%6):
                graph[j,z].add(t);graph[j,t].add(z)
        a,y=F(c[i],36),F(c[i-1],36)
        amt=F((3,3,0)[z[i]],36)
        cap=min(a,1-y)
        if amt:
            assert amt==F(1,12) and 0<amt<cap and c[i]>=5 and c[i-1]<=5
            positive+=1
        aa,yy=a-amt,y+amt
        assert aa+yy==a+y and 0<aa<1 and 0<yy<1
        target=list(c)
        target[i],target[i-1]=aa*36,yy*36
        assert tuple(target)==stock(t)
        tests+=1
assert (tests,positive)==(1260,840)
for j,x,y in product(J,range(3),range(3)):
    block={z for z in states if (z[j],z[(j+1)%6])==(x,y)}
    todo=[min(block)]
    reached=set()
    while todo:
        z=todo.pop()
        if z in reached:continue
        reached.add(z)
        todo.extend(graph[j,z]-reached)
    assert reached==block and {stock(a)[j] for a in block}=={b[x][y]}
print('PASS 54 connected classes of fixed adjacent phases, 840 positive R16 transfers and 420 silent advances')
E=S.eye(6)
A=S.Matrix.hstack(*[E[:,(j-1)%6]-E[:,j] for j in J])
assert A.rank()==5 and A.nullspace()==[S.ones(6,1)]
for i,j in combinations(J,2):assert A[:,[i,j]].rank()==2
# Recover all nine entries directly from the directed turn, including intermediate prefixes.
observed=defaultdict(set)
for n in range(3):
    ini=[(5,8,5)[(j-n)%3] for j in J]
    end=[ini[(j-1)%6] for j in J]
    x=[0]
    for j in range(5):x.append(x[-1]+end[j]-ini[j])
    x=[v-min(x) for v in x]
    assert sum(x)==12 and A*S.Matrix(x)==S.Matrix(end)-S.Matrix(ini)
    for order in permutations(J):
        z=tuple((j-n)%3 for j in J)
        c=ini[:]
        for j in order:
            c[j]-=x[j];c[j-1]+=x[j];z=apply(z,j)
            for v in J:observed[z[v],z[(v+1)%6]].add(c[v])
        assert c==end
assert observed=={(x,y):{b[x][y]} for x,y in product(range(3),repeat=2)}
print('PASS all pairwise interchange ranks and unique conditional table recovered from opening stocks and one turn')
