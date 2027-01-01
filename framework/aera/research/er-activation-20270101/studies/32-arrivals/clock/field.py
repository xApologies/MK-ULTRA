"""Finite inverse under the unforced positive D2 identification. No numeric x."""
from pathlib import Path
import csv,hashlib
from fractions import Fraction as F
from collections import Counter
if not __debug__: raise RuntimeError('Assertions required')
root=Path(__file__).resolve().parents[1]
p=root/'input/joint_history.csv'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
with p.open(encoding='utf8') as f:
    rows={(int(z['n']),int(z['j'])):z for z in csv.DictReader(f)}
J=range(6);T=range(18);I=range(1,17)
def X(t,j):return int(rows[t,j%6]['H_over_h'])
def g(t,e):return X(t,e)-X(t,e+1)
def D(t,j):return 3*(2*X(t,j)-X(t-1,j)-X(t+1,j))
def paid(t,e):return int(rows[t,(e+1)%6]['sent_to_jminus1_units36'])
# At an endpoint incident to one nonzero gap, force its weight from X alone.
known={}
for t in I:
    for e in J:
        if not g(t,e):continue
        ans=[]
        if g(t,e-1)==0: ans.append(F(D(t,e),g(t,e)))
        if g(t,e+1)==0: ans.append(-F(D(t,e+1),g(t,e)))
        assert ans==[1]
        known[t,e]='1' # positive square root
    assert all(D(t,j)==g(t,j)-g(t,j-1) for j in J)
assert len(known)==64
# On the inherited reference, the two neighboring amplitudes sum to
# 1+x for a strong contact and 2 for a weak one. Pairs denote polynomials
# by (constant, coefficient of x). Only the two inherited symbols are used.
val={'1':(1,0),'x':(0,1)}
back={v:k for k,v in val.items()}
def other(r,s,t,e):
    assert (r=='1' and abs(g(t,e))==3) or (r=='x' and g(t,e)==0)
    right=(1,1) if r=='1' else (2,0)
    return back[tuple(x-y for x,y in zip(right,val[s]))]
for e in J:
    seeds=[t for t in range(1,16) if (t,e) in known and (t+1,e) in known]
    assert seeds
    for t in seeds:
        chain={t:'1',t+1:'1'}
        for i in range(t,0,-1):chain[i-1]=other(chain[i],chain[i+1],i,e)
        for i in range(t+1,17):chain[i+1]=other(chain[i],chain[i-1],i,e)
        for k,r in chain.items():
            assert known.setdefault((k,e),r)==r
assert len(known)==108
print('PASS 64 interior paid weights from isolated endpoints. Positive amplitude recurrence fixes all 108 entries for fixed reference parameters.')
C=Counter()
for t in T:
    for e in J:
        high=known[t,e]=='1'
        assert high==bool(g(t,e))==(paid(t,e)==3)
        assert high==(rows[t,e]['bond_to_jplus1']=='high')
        if t not in I:continue
        prev,cur,nxt=[known[k,e] for k in (t-1,t,t+1)]
        s=(e+1-t)%3
        ready=int(rows[t,(e+1)%6]['C_in_units36'])
        assert ready==5+3*(s==1)
        assert (prev,cur,nxt)=={0:('1','1','x'),1:('x','1','1'),2:('1','x','1')}[s]
        C[prev,cur,nxt,ready]+=1
assert len(C)==3 and set(C.values())=={32}
assert sum(known[t,e]=='1' for t in T for e in J)==72
print('PASS three interior patterns, 32 each. 72 payments and 36 quiet contacts in the full record.')
# Two equal current signed gaps and current amplitudes, different successors.
pairs=[]
for e in J:
    for t in range(1,16):
        if known[t-1,e]=='x':
            assert g(t,e)==g(t+1,e) and paid(t,e)==paid(t+1,e)==3
            assert [known[k,e] for k in range(t-1,t+3)]==['x','1','1','x']
            pairs.append((e,t))
assert (4,4) in pairs and (3,9) in pairs and len(pairs)==30
assert [g(t,4) for t in (4,5)]==[3,3]
print('PASS 30 adjacent strong pairs bracketed by weak cuts. Present signed gap and current activation cannot alone predict both successors under a fixed-base binding.')
