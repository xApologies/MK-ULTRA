"""ER146 structural and symbolic checks. Give the folder containing contact.json
and the R07_verifier.py.txt and R10_verifier.py.txt primary files.
The four variables in symbolic polynomials are C_A, C_B, C_C, C_D.
"""
from pathlib import Path
from collections import Counter
from itertools import product,permutations
from contextlib import redirect_stdout
from io import StringIO
import runpy,sys,json
if not __debug__:raise RuntimeError('Run without -O')
base=Path(sys.argv[1]).resolve()
with redirect_stdout(StringIO()):
    R7,R10=[runpy.run_path(str(base/('R%02d_verifier.py.txt'%n))) for n in (7,10)]
A=json.loads((base/'contact.json').read_text())
assert A['construction']['shared_state_label']=='N'
host={'q11':'A','q12':'B','q22':'C','q21':'D'}
hands={host[i.name]:i.chirality for i in R10['s2'].values()}
seams=R10['ep']
assert [(host[a]+host[b],hands[host[a]]+hands[host[b]],s,t) for _,a,s,b,t in seams]==[
    ('AB','LR',0,0),('DC','RL',0,0),('AD','LR',1,1),('BC','RL',1,1)]
ports={k:[(k,r,c) for r,c in product((0,1),repeat=2) if not R7[hands[k]][r][c]] for k in hands}
slots=[((ports[host[a]][s],ports[host[b]][t])) for _,a,s,b,t in seams]
assert slots[0]==(R7['a_star'],R7['b_star'])
assert len(set(sum(slots,())))==8
# Every canonical inclusion between fixed seam subsets is well-defined on
# quotient classes and acts identically on all occupied lower and upper tags.
symbols=tuple(range(4))
sets=[frozenset(i for i,v in enumerate(inc) if v) for inc in product(range(2),repeat=4)]
q={}
for S in sets:
    _,classes,labels=R10['quotient'](list(R10['s2'].values()),seams,sorted(S))
    assert len(classes)==16-len(S)
    lower={x:frozenset(c) for c in classes for x in c}
    filled={x for x in lower if labels[x]=='E'}
    assert len(filled)==8
    columns={(k,r,c,z) for k in hands for r,c,z in product(range(2),repeat=3)}
    upper={p for p in columns if R7[hands[p[0]]][p[1]][p[2]]!=p[3]}
    assert len(upper)==16
    ibyte={p:frozenset([p]) for p in columns}
    for j in S:
        a,b=(slot+(0,) for slot in slots[j])
        ibyte[a]=ibyte[b]=frozenset([a,b])
    assert len(set(ibyte.values()))==32-len(S)
    q[S]=((lower,filled),(ibyte,upper))
for mode in range(2):
    arrows={}
    for S,T in product(sets,repeat=2):
        if not S<=T:continue
        p,E=q[S][mode];r,F=q[T][mode]
        assert E==F
        f={p[x]:r[x] for x in p}
        assert all(f[p[x]]==r[x] for x in p)
        assert all(f[p[x]]==p[x]==frozenset([x]) for x in E)
        arrows[S,T]=f
    assert len(arrows)==81
    triples=0
    for S,T,U in product(sets,repeat=3):
        if S<=T<=U:
            assert all(arrows[S,U][x]==arrows[T,U][arrows[S,T][x]] for x in arrows[S,U])
            triples+=1
    assert triples==256
    print('PASS',('lower','complementary byte')[mode],len(arrows),'canonical maps,',triples,'compositions. Marked filled tags fixed.')
# This is a symmetry of unsigned positions only. It reverses P1 parent order.
m={'A':'B','B':'A','C':'D','D':'C'}
def mirror(p):
    a,r,c=p
    return m[a],r,1-c
slots=[frozenset(s) for s in slots]
perm=tuple(slots.index(frozenset(map(mirror,s))) for s in slots)
assert perm==(0,1,3,2)
words=set(permutations(symbols))
mates={w:tuple(perm[i] for i in w) for w in words}
assert all(w!=v and mates[v]==w for w,v in mates.items())
assert Counter(sum(i in {2,3} for i in w[:w.index(0)]) for w in words)=={0:8,1:8,2:8}
print('PASS 12 reflected unsigned pairs. 8 full orders each with 0, 1, 2 of P3 and P4 preceding P1.')
# Compare the signs of D1-D2 and D3-D4 by weak orders only. No magnitude assigned.
count=Counter()
for ranks in product(range(4),repeat=4):
    if set(ranks)!=set(range(max(ranks)+1)):continue
    p,q,r,s=ranks
    high=p>q and s>r
    low=p<q and s<r
    assert (high or low)==((p-q)*(r-s)<0)
    count['high' if high else 'low' if low else 'neither']+=1
print('PASS 75 weak orders of contributions. Nonempty B intervals only on strict reversal:',dict(count))
# Exact identities of quadratic polynomials. Rank values are never substituted.
def mult(v,w):
    out=Counter()
    for i,a in enumerate(v):
        for j,b in enumerate(w):out[tuple(sorted((i,j)))]+=a*b
    return out
def combine(v,w,k=1):return tuple(a+k*b for a,b in zip(v,w))
def sub(v,w):return combine(v,w,-1)
a,b,c,d=(tuple(int(i==j) for i in symbols) for j in symbols)
T=sub(combine(b,d),combine(a,c));U=sub(b,d);V=sub(a,c)
for x,y,z in [(sub(a,b),sub(d,c),sub(U,V)),(sub(b,c),sub(a,d),combine(U,V))]:
    f=mult(x,x)
    f.subtract(mult(y,y))
    f.subtract(mult(T,z))
    assert not any(f.values())
print('PASS coefficient identities for T(U-V) and T(U+V). No numerical assignment of C, a, threshold or Bandwidth.')
# All-step conditional invariant of Test 1 with equal opposite affinities alpha, beta.
# Derive each update on linear forms by its two graph Laplacians separately.
def lapvec(v,edges):
    w=[0]*4
    for i,j in edges:
        w[i]+=v[i]-v[j]
        w[j]+=v[j]-v[i]
    return tuple(w)
for vector,ev in [(T,(2,2)),(sub(U,V),(2,0)),(combine(U,V),(0,2))]:
    for es,k in zip([[(0,1),(2,3)],[(0,3),(1,2)]],ev):
        assert lapvec(vector,es)==tuple(k*i for i in vector)
for f in product([False,True],repeat=4):
    a0,b0,c0,d0=f
    p1,p2,p3,p4=(a0!=b0,d0!=c0,a0!=d0,b0!=c0)
    if a0==d0 and b0==c0: # equal D1 and D2 force these equal tests
        assert p1==p2 and not p3 and not p4
    if a0==b0 and c0==d0: # equal D3 and D4 force these equal tests
        assert p3==p4 and not p1 and not p2
print('PASS symbolic update factors for T, U-V, U+V via the two unit incidence Laplacians. Opposite affinity-pair preservation on the zero-product locus.')
# Same directed current at a single snapshot implies B lies between A and C.
# Then B cannot be above all in the paired-affinity comparison. Under B alone
# the next edge carries the complement of the initial affinity on edge BC.
x=sub(a,b);y=sub(b,c)
assert sub(x,sub(d,c))==combine(U,sub(x,y))
assert sub(sub(c,b),sub(b,c))==tuple(-2*i for i in y)
print('PASS linear coefficients for next B-C contrast in Test 1.')
