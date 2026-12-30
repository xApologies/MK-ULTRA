"""Finite logical tests of the ER159 gate without a physical model."""
from itertools import product,combinations
from pathlib import Path
import re
def subsets(universe):
    u=tuple(universe)
    return [frozenset(s) for j in range(len(u)+1) for s in combinations(u,j)]
def partitions(xs):
    if not xs:
        yield ()
        return
    a=xs[0]
    for part in partitions(xs[1:]):
        yield (frozenset({a}),)+part
        for i,g in enumerate(part):
            yield part[:i]+(g|{a},)+part[i+1:]
# Compare the full available family before and after, including nontrivial classes.
names=('u','J','x','y','other')
families=subsets(names)
n=got=one=0
for parts in partitions(names):
    for before,after in product(families,repeat=2):
        B={p for p in parts if p&before}
        A={p for p in parts if p&after}
        n+=1
        if len(A)==len(B)==1 and A!=B:
            assert A.isdisjoint(B) and not before<=after and not after<=before
            assert before.isdisjoint(after)
            got+=1
        if len(B)>1 and len(A)==1 and A<B:one+=1
assert n==52*32*32
print('PASS',n,'pairs of available families with partitions. Distinct successive singleton classes:',got,'with no pure inclusion. Multiple to a surviving singleton:',one)
# All prefix-closed languages of length <= 3 over a and J, including the empty word.
def words(d):
    for k in range(d+1):yield from product('aJ',repeat=k)
def D(h,L):
    return {w[len(h):] for w in L if w[:len(h)]==h}
U=list(words(3))
prefix=0
for rest in subsets(U[1:]):
    L=rest|{()}
    if not all(w[:-1] in L for w in L):continue
    prefix+=1
    for u in words(2):
        for v in words(2):
            assert D(u+v,L)==D(v,D(u,L))
assert prefix==676
def nexts(L,h):
    return {w[0] for w in D(h,L) if len(w)==1}
frozen={(),('a',),('a','a')}
changed={(),('a',),('a','J')}
expanded=changed|frozen
assert all(nexts(L,())=={'a'} for L in (frozen,changed,expanded))
assert [nexts(L,('a',)) for L in (frozen,changed,expanded)]==[{'a'},{'J'},{'a','J'}]
print('PASS All',prefix,'prefix-closed binary languages through length three. Same first append with distinct future gates verified.')
# Full path case. Deterministic partial maps on three vertices.
loops=0
for graph in product(range(-1,3),repeat=6):
    def end(s,w):
        for e in w:
            if s<0:return -1
            s=graph[2*s+(e=='J')]
        return s
    for s in range(3):
        if end(s,'a')!=s:continue
        loops+=1
        for w in words(3):
            assert end(s,('a',)+w)==end(s,w)
assert loops==3072
print('PASS',loops,'typed self-loops in 4096 deterministic partial graphs. All suffixes through length three agree.')
# Historical reconciliation. Check the printed evidence without claiming to rerun the original physics.
q=Path(__file__).resolve().parent/'qmo'
def content(glob):
    p,=q.glob(glob)
    return p.read_text(encoding='utf-8')
r32=content('*COUPLED_CHIRALITY_CONTEXT_R32*')
assert '{2: 2880}' in r32 and 'cases:\n\n[]' in r32 and 'PASS AS EXISTENCE WITNESS' in r32
r34=content('*RESOLUTION_HISTORY_NETWORK_R34*')
assert 'could not distinguish any' in r34 and 'signatures: ' in r34 and '20/20' in r34
assert 'working realization' in r32
print('PASS R32 printed distribution and contrary success claim checked against R34. This is source comparison only.')

