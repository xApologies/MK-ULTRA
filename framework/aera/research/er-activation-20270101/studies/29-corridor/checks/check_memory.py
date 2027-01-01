"""Exact bounds and lossless recovery on the archived unit-support probe."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter,defaultdict
import io, contextlib, runpy, sys
import sympy as sy
assert __debug__
base=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(base/'signature/check_signatures.py'))
trace,rows,calc,paid,expose=[g[k] for k in ('trace','rows','intervals','payments','expose')]
p,u,m,v,l,b=[g[k] for k in ('p','u','m','v','l','b')]
d=l+b
assert d==F(9,10) and p==d*d
# General inverse. At a maximizing slot D_max = l M + b.
L,B,J,Z,M,H,m0,d0=sy.symbols('L B J Z M H m d', positive=True)
K=(1+Z/M)/2
Hnew=L*(Z-J)+B*K
D=Hnew+L*J
top=sy.simplify(D.subs(Z,M))
assert sy.simplify(top-L*M-B)==0
Minv=(top-B)/L
Zinv=Minv*(D-B/2)/(top-B/2)
assert sy.simplify(Zinv-Z)==0
assert sy.simplify(((Zinv-J-m0)/(1-m0)).subs(Z,J+m0+(1-m0)*H)-H)==0
# Comparison between two arms of the same program, not a choice of gate.
assert l-p==-F(9,1000)*23 and b==F(9,1000)*33
assert u/(1-p)==F(10,19)
assert (l-p)+b*(1+F(19,29))/2==F(9,232)
assert l-p+b*F(19,29)/2<0
# Tighten the uniform comparison using the smallest stock ratio.
assert b*F(13,16)+(l-p)*(m+v*d)>F(9,232)
print('PASS algebraic inverse and positive comparison with the rejection formula.')

def words(q, tail=''):
    if len(tail)==6:
        yield tail
    else:
        for key,mark in rows:
            if key!=q or mark in tail:continue
            i=int(mark)
            step=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
            yield from words(step,tail+mark)
rounds=[list(words(q)) for q in ('012012','201201')]
assert len(rounds[0])==len(rounds[1])==20
def inverse_bounds(H,J):
    bot=[h+l*j for h,j in zip(H[0],J)]
    top=[h+l*j for h,j in zip(H[1],J)]
    ml=(max(bot)-b)/l
    mu=(max(top)-b)/l
    assert 0<ml<=mu
    lo=[(ml*(x-b/2)/(max(top)-b/2)-j-m)/v for j,x in zip(J,bot)]
    hi=[(mu*(x-b/2)/(max(bot)-b/2)-j-m)/v for j,x in zip(J,top)]
    return lo,hi
counts=Counter()
groups=defaultdict(list)
words_seen=set()
for a,c in product(*rounds):
    word=a+c
    moves=trace(word)
    results=list(calc(moves))
    previous=([F(0)]*6,)*2
    for obs,(stocks,_,_) in zip(results,moves):
        cand,H,post,J,leader=obs
        assert min(expose(stocks))>=F(5,8)
        assert min(cand[0])>=F(13,16)-F(1,2**110)
        lo,hi=inverse_bounds(H,J)
        for j in range(6):
            assert max(lo[j],previous[0][j])<=min(hi[j],previous[1][j])
            assert hi[j]-lo[j]<F(1,2**105)
            assert H[0][j]-p*(m+v*previous[1][j])>F(9,232)
        previous=H
    assert leader is not None
    counts[leader]+=1
    words_seen.add(word)
    if leader==5:
        assert cand[0][5]==cand[1][5]==1
        key=tuple(paid(moves)),tuple((s[5],s[0],expose(s)[5]) for s,i,r in moves)
        groups[key].append((word,H[0][5],H[1][5]))
assert len(words_seen)==400 and counts=={5:158,2:158,3:42,0:42}
pairs=[]
for vals in groups.values():
    for x,y in combinations(vals,2):
        if sum(a!=b for a,b in zip(x[0],y[0]))!=2:continue
        if x[1]>y[2]:pairs.append((x[0],y[0]))
        if y[1]>x[2]:pairs.append((y[0],x[0]))
assert len(pairs)==22
assert ('105432251403','105432251043') in pairs
print('PASS 400 two-round orders, 4800 samples, six prior memory entries per sample.')
print('PASS terminal unique maximum frequencies',dict(sorted(counts.items())))
print('PASS 22 certified pairs of matched controls with equal terminal K5=1 and distinct H5.')
# The invariant field inverse and the admission projection are separate.
import csv
with (base/'input/joint_history.csv').open() as f:
    fields={(int(r['n']),int(r['j'])):r for r in csv.DictReader(f)}
assert len(fields)==108
X=lambda n,j:int(fields[n,j]['H_over_h'])
gap=lambda n,j:X(n,j)-X(n,(j+1)%6)
for n in (2,8,14):
    assert gap(n,0)==gap(n+1,4)==0
    assert gap(n,5)==gap(n+1,5)==3
    assert X(n-1,0)+X(n+1,0)-2*X(n,0)==1
    assert 2*X(n+1,5)-X(n,5)-X(n+2,5)==1
print('PASS normalized D2 products at the three recorded turn pairs, conditional on that field equation.')

