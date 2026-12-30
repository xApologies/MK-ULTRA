"""Finite logical checks, not assumed native portal permissions. No weights."""
from collections import Counter
from itertools import product,permutations
from pathlib import Path
import csv
import sys

root=Path(__file__).resolve().parent
b=(0,1)
def pairing(matrix):
    assert len(matrix)==4
    return bool(matrix[0] and matrix[3]),bool(matrix[1] and matrix[2])
def tally(c):
    return [c[k] for k in [(False,False),(True,False),(False,True),(True,True)]]
# Complete two-by-two independent turn relations.
counts=Counter(pairing(t) for t in product(b,repeat=4))
assert tally(counts)==[9,3,3,1]
print('PASS 16 incoming-to-outgoing turn tables. Neither, direct, crossed, both:',tally(counts))
# M_ij = exists h such that input i can supply h and output j accepts h.
# h is an accessible discriminator, never a change to the null label.
for n in range(1,5):
    counts=Counter()
    for word in product(b,repeat=4*n):
        possible={(i,j):{h for h in range(n) if word[i*n+h] and word[2*n+2*h+j]}
                  for i,j in product(b,repeat=2)}
        table=tuple(bool(x) for x in possible.values())
        ok=pairing(table)
        counts[ok]+=1
        if sum(ok)==1:
            y=int(ok[1])
            assert n>=2 and not possible[0,y]&possible[1,y^1]
        if n==1: assert ok[0]==ok[1]
    if n==1: assert tally(counts)==[15,0,0,1]
    if n>=2: assert min(tally(counts))>0
    print('PASS',n,'accessible interface values,',4**(2*n),'factorizations. Neither, direct, crossed, both:',tally(counts))
# Any single shared value for two different matched edges gives a swap.
# Verify the bound with all three-by-three factorizations over up to two values.
for n in (1,2):
    for word in product(b,repeat=6*n):
        T={(i,j) for i,j in product(range(3),repeat=2)
           if any(word[i*n+h] and word[3*n+3*h+j] for h in range(n))}
        valid=[g for g in permutations(range(3)) if all((i,g[i]) in T for i in range(3))]
        assert len(valid)!=1
print('PASS 3 paired sources require at least 3 values under separate tests.')
# Equal label matching is only a comparison. It is not a site valuation.
C=range(6)
c=Counter()
for a0,a1,k0,k1 in product(C,repeat=4):
    a=(a0,a1)
    k=(k0,k1)
    ans=pairing([x==y for x in a for y in k])
    c[ans]+=1
    assert ans==(a==k,a==k[::-1])
assert tally(c)==[1230,30,30,6]
print('PASS 1296 ordered comparisons under exact basin equality. Neither, direct, crossed, both:',tally(c))
# R34 incidence. A given target oriented token fixes the endpoint images.
# Permitting both orientations leaves both bijections. Two parallel tokens
# can force one role assignment without choosing the token.
for forward,backward in product(range(3),repeat=2):
    es=[(j,1-j,t) for j,n in enumerate((forward,backward)) for t in range(n)]
    lifts=[(P,e) for P in permutations(b) for e in es if (P[0],P[1])==e[:2]]
    assert len(lifts)==forward+backward
    assert len(set(P for P,e in lifts))==int(bool(forward))+int(bool(backward))
print('PASS Nine ordered target families with parallel tokens. Parent and event uniqueness differ.')
# Distinguish a supplied coverage/ancestry record from a per-output pairing.
def projections(y):
    old=('P1',('A01','B00'),'N')
    arms=('a0 in','a1 in','b0 out','b1 out')
    parents=('p0','p1')
    links=tuple((parents[j^y],'b'+str(j)) for j in b)
    witness=(old,arms,parents,links)
    return witness[:3],witness
a,d=projections(0)
c,k=projections(1)
assert a==c and d!=k and d[-1][0]!=k[-1][0]
# A closure retaining a common record can be idempotent yet lose the binding.
def forget(w):return w[:3]
assert forget(d)==forget(k) and forget(forget(d))==forget(d)
assert (forget(d),d[-1])!=(forget(k),k[-1])
print('PASS Common parent list, four actions and unbound closure agree. Bound parent records differ.')
# Two output matchings of an ordered source family with or without
# an admitted current turn relation, compared by available parent readout.
# Roster includes all role parities and conditional future-completion masks.
def ledger():
    yield ('x','z_after_y0','z_after_y1','viable_y','y_forcing_v','parent_of_b0_among_viable','all_completions_reach_v')
    def fmt(x):return ''.join(map(str,sorted(x))) or '-'
    for x in b:
        for w in product(b,repeat=4):
            E=[{z for z in b if w[2*y+z]} for y in b]
            live={y for y in b if E[y]}
            safe={y for y in live if E[y]=={x^y}}
            yield (str(x),fmt(E[0]),fmt(E[1]),fmt(live),fmt(safe),
                   'none' if not live else 'a'+str(min(live)) if len(live)==1 else 'multiple',
                   str(bool(live) and safe==live))
rows=list(ledger())
assert len(rows)==33
assert sum(r[6]=='True' and r[5]=='multiple' for r in rows)==2
p=root/'exit_tests.tsv'
if __name__=='__main__' and sys.argv[1:]==['--write']:
    with p.open('w',encoding='utf8',newline='') as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
assert list(csv.reader(p.open(encoding='utf8'),delimiter='\t'))==list(map(list,rows))
print('PASS 32 exit tests. A fixed endpoint may coexist with an undecided parent at the seam.')

