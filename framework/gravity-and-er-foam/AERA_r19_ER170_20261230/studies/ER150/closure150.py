"""ER150. Exact conditional checks of reflection and three different operations.
Uses records/R07_verifier.py.txt from the pinned P1 inputs beside this script.
Alternatively supply the parent directory of records/ as the only argument.
There is no postulated closure, site frame group or physical evolution at P1.
"""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from collections import Counter
import runpy,sys

base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    data=runpy.run_path(str(base/'records'/'R07_verifier.py.txt'))
F=data['M_Q']
a,b,c,d=('A',0,0),('B',0,1),('A',1,1),('B',1,0)
V=(a,b,c,d)                 # a0, b0, a1, b1
I=tuple(range(4))
s=tuple(V.index(F(x)) for x in V)
assert s==(1,0,3,2)
assert {x for x in data['Q'] if F(x)==x}=={data['q']}
assert set(V)=={x for x in data['Q'] if data['label_Q'](x)==1}

# D10. Keep all vertices. Admit two possible orientations per host as
# *test* tokens. Any subset of these four tokens defines a subgraph.
edges=((a,c),(b,d),(c,a),(d,b))
assert tuple(edges.index((F(u),F(v))) for u,v in edges)==s
masks=range(16)
def transport(mask):return sum(1<<s[i] for i in I if mask&(1<<i))
symmetric=0
systems=0
for lower in range(1<<15):
    closed=[m for m in masks if m==15 or lower&(1<<m)]
    if any((p&q) not in closed for p in closed for q in closed):continue
    systems+=1
    def closure(x):
        a=15
        for y in closed:
            if x&y==x:a&=y
        assert a in closed and x&a==x
        return a
    cls=list(map(closure,masks))
    symmetric_family=all(transport(x) in closed for x in closed)
    commutes=all(transport(cls[x])==cls[transport(x)] for x in masks)
    assert symmetric_family==commutes
    symmetric+=int(commutes)
assert (systems,symmetric)==(2480,72)
print('PASS D10 test. Four candidate directed tokens,',systems,'intersection-closed families containing the full set,',symmetric,'mirror invariant and precisely those commute.')

# §34.1800. These are four tagged model states, not a claim that the
# chart points are the actual states of a recursive closure operation.
counts=Counter()
role=Counter()
for C in product(I,repeat=4):
    if any(C[C[i]]!=C[i] for i in I):continue
    desc=all(C[s[C[i]]]==C[s[i]] for i in I)
    kern=all(C[i]!=C[j] or C[s[i]]==C[s[j]] for i,j in product(I,repeat=2))
    preserves=all(s[j] in C for j in set(C))
    strict=all(s[C[i]]==C[s[i]] for i in I)
    assert desc==kern and strict==(desc and preserves)
    if desc:assert all(C[s[C[s[i]]]]==C[i] for i in I)
    counts[desc,preserves]+=1
    if all(i//2==C[i]//2 for i in I):role[desc,strict]+=1
assert counts=={(0,0):16,(0,1):4,(1,0):16,(1,1):5}
assert role=={(1,0):8,(1,1):1}
print('PASS 41 idempotent tests. 21 induce a closed mirror, 5 commute strictly. With outer role fixed, all 9 induce it, 1 commutes strictly.')

# (32.380b). For any frame assignment, a pure address permutation changes
# both members of a mismatched pair. Test every binary decoration on the
# seven positions of the registered quotient, including the fixed null.
chart=tuple(sorted(data['Q']))
freq=Counter()
for assignment in product((0,1),repeat=len(chart)):
    fr=dict(zip(chart,assignment))
    support={i for i in chart if fr[i]!=fr[F(i)]}
    assert data['q'] not in support and not len(support)%2
    for m in chart: assert support!={m}
    freq[len(support)]+=1
assert freq=={0:16,2:48,4:48,6:16}
print('PASS R07 quotient comparison. 128 binary decorations have change-support counts 16,48,48,16 at sizes 0,2,4,6. None realizes a single nonidentity frame update by pure reindexing.')

# Structural relabeling of ordered words versus an actual append.
def change(word):return tuple(s[t] for t in word)
for length in range(5):
    for history in product(I,repeat=length):
        assert change(change(history))==history
        for token in I:
            assert change(history+(token,))==change(history)+(s[token],)
            continued=history+(token,)+(s[token],)
            assert len(continued)==length+2 and continued!=history
print('PASS Ordered comparisons commute with matched appends. A nonempty return word changes the finite History.')
