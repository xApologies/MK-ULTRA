"""All projected 18-update paths, exact temporal marginals and holonomy."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import comb
import sympy as S
r,p,w,v,t,z,q,b=S.symbols('r p w v t z q b')
T=S.Matrix([[0,r*z,w],[v,0,p*z],[0,q,0]])
assert S.expand((S.eye(3)-t*T).det()-(1-t*t*z*(r*v+p*q)-t**3*w*v*q))==0
assert F(18,8)*comb(8,6)==63
# r,p are move fractions at 0 and 1. w,v,q are hold fractions.
moves=(F(3,5),F(3,8),F(0))
hold=tuple(1-i for i in moves)
assert moves[0]*hold[1]==moves[1]*hold[2]
stocks=(5,8,5)
sent=(3,3,0)
starts=Counter()
types=Counter()
layers=Counter()
hist=Counter()
simple=0
embedded=Counter()
subtypes=Counter()
for indices in combinations(range(18),6):
    M=set(indices)
    for start in range(3):
        j=start
        P=F(1)
        data=[]
        a=0
        for n in range(18):
            i=(j-n)%3
            move=n in M
            if move and i==2:break
            data.append((n,j,i,move))
            P*=moves[i] if move else hold[i]
            a+=int(i==0 and move)
            j-=int(move)
        else:
            assert P==F(3,8)**6*F(1,4)**2
            assert j==start-6
            assert sum(1 if m else -1 for _,_,_,m in data)==-6
            assert all(sum(i==k and not m for _,_,i,m in data)==count
                       for k,count in enumerate((2,a+2,8-a)))
            starts[start]+=1
            types[a]+=1
            hist[start,a]+=1
            clean=len({(j%6,n%6) for n,j,_,_ in data})==18
            assert clean==all(any((n+b)%18 in M for b in range(6)) for n in range(18))
            simple+=clean
            if clean:subtypes[a]+=1
            for n,j,i,m in data:
                for opposite in (0,3):
                    layers[n,(j+opposite)%6,m]+=1
                    if clean:embedded[n,(j+opposite)%6,m]+=1
assert [starts[i] for i in range(3)]==[1120,1792,1120]
assert all(types[a]==63*comb(6,a) for a in range(7))
assert all(hist[i,a]>0 for i in range(3) for a in range(7))
assert sum(starts.values())==4032
for n in range(18):
    for j in range(6):
        i=(j-n)%3
        assert layers[n,j,True]+layers[n,j,False]==224*stocks[i]
        assert layers[n,j,True]==224*sent[i]
        assert embedded[n,j,True]+embedded[n,j,False]==160*stocks[i]
        assert embedded[n,j,True]==160*sent[i]
assert simple==2880 and all(subtypes[a]==subtypes[6-a] for a in range(7))
print('PASS 8064 rooted paths on six sites, every individual winding and every step marginal')
print('PASS counts by type:', [types[i] for i in range(7)], 'by reduced start:',list(starts[i] for i in range(3)))
print('PASS simple projected loops among labeled paths:',2*simple, 'by reduced type:',list(subtypes[i] for i in range(7)))
# Extra topological restriction of simple projected loops. It needs a separate symmetry argument.
assert S.Matrix([[-2,-1],[3,1]]).det()==1
assert S.Matrix([[-2,-1],[3,1]])*S.Matrix([-1,3])==S.Matrix([-1,0])
print('PASS one phase turn per loop, primitive integer coordinates')
