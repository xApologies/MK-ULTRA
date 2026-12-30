"""ER160. Synthetic incidence controls and exact counting. No physical choices."""
from itertools import product,combinations
from collections import Counter
from math import comb
def subsets(items):
    return [frozenset(i for j,i in enumerate(items) if (mask>>j)&1) for mask in range(1<<len(items))]
# Edge flags of one recorded interval. Both flags do not imply a joint operation.
symbols=('','X','Y','XY')
# Through length two, the root has four possible subtrees, each missing or with any of 16 subsets of children.
options=[None]+subsets(symbols)
def supp(words,key):
    return {w for w in words if any(key in step for step in w)}
def first_both(w):
    return next((i for i in w if i),'XY')=='XY'
count=Counter()
for tree in product(options,repeat=4):
    L={()}
    for a,children in zip(symbols,tree):
        if children is None:continue
        L.add((a,))
        L.update((a,b) for b in children)
    X,Y=supp(L,'X'),supp(L,'Y')
    first=all(first_both(w) for w in L)
    assert (X==Y)==first
    assert (X<=Y)==all(next((i for i,s in enumerate(w) if 'Y' in s),3)<=next((i for i,s in enumerate(w) if 'X' in s),3) for w in X)
    # Check restarted supports at every non-leaf cut, including empty prefix.
    restart=first
    for h in L:
        if len(h)!=1:continue
        suffix={w[1:] for w in L if w[:1]==h}
        restart=restart and supp(suffix,'X')==supp(suffix,'Y')
    assert restart==all(all(s in ('','XY') for s in w) for w in L)
    count['all']+=1
    count['first']+=first
    count['restart']+=restart
assert count['all']==17**4 and count['first']>count['restart']>0
bad={('X','Y')}
assert supp(bad,'X')==supp(bad,'Y') and not first_both(('X','Y'))
print('PASS Prefix-closed families through depth two:',count['all'],'with equal first supports:',count['first'],'restarted:',count['restart'])
slots=list(product(range(3),repeat=2))
good=0
for F in subsets(slots):
    xs={x for x,y in F}
    ys={y for x,y in F}
    rect=all((x,v) in F and (u,y) in F for (x,y),(u,v) in product(F,repeat=2))
    assert rect==(set(product(xs,ys))==F)
    good+=rect
assert good==50
print('PASS Crossed-pair criterion on 512 relations, 50 products including the empty relation.')
# Assign consecutive indices to the six test positions, consistent with arithmetic on any equally spaced grid.
def grouped_by_sum(n):
    out={}
    for a,b in product(range(n),repeat=2):out.setdefault(a+b,[]).append((a,b))
    return out
for n in (6,8):
    G=grouped_by_sum(n)
    totals=Counter()
    # Independent before/after checks: X carries signed x from b1 to s and Y signed y from b0 to t.
    for s,t,c,d in product(range(n),repeat=4):
        for (S,D),(T,C) in product(G[s+d],G[t+c]):
            x,y=S-s,T-t
            assert (D-d,C-c)==(-x,-y)
            H=s==t and c==d
            U=s==c and t==d
            hf=S==T and C==D
            uf=S==C and T==D
            if H:assert hf==(x==y)
            if U:assert uf==(x==-y)
            if H and U and hf and uf:assert x==y==0
            totals['total']+=1
            totals['host']+=H and hf
            totals['upper']+=U and uf
            totals['both']+=H and hf and U and uf
            totals['host_move']+=H and hf and (x,y)!=(0,0)
            totals['upper_move']+=U and uf and (x,y)!=(0,0)
            totals['positive']+=H and hf and x>0 and y>0
    count=sum((n-abs(d))**2 for d in range(1-n,n))
    assert totals['total']==count**2
    assert totals['host']==totals['upper']==count and totals['both']==n
    assert totals['host_move']==totals['upper_move']==2*totals['positive']==count-n*n
    print('PASS',n,'ordered levels.',totals['total'],'conservative transitions.',count,'per constraint,',count-n*n,'nonzero,',n,'stationary under both.')

