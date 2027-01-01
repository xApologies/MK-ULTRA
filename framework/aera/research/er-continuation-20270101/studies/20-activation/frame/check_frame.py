"""Audit the receipt and order counts offline. The original evaluator requires replay.py."""
from pathlib import Path
from collections import Counter
from itertools import permutations
from csv import reader
if not __debug__:raise RuntimeError('Enable assertions')
lines=(Path(__file__).parent/'receipt.txt').read_text().splitlines()
assert len(lines)==14 and lines[0]=='PASS pinned QMO implementation digests'
J=range(6)
for k,line in enumerate(reader(lines[1:-1])):
    sign,n,words,marked,common,one,other,length=map(int,line)
    assert sign==(-1,1)[k//6] and n==k%6 and length==6*(n+1)
    shuffles={o for o in permutations(J) if all(o.index((j+1)%6)<o.index(j)<o.index((j-1)%6) for j in (n,(n+3)%6))}
    a=(n+2)%6
    assert Counter(o.index((a-1)%6)<o.index((a+2)%6) for o in shuffles)=={True:one,False:other}
    assert len(shuffles)==words==20 and len({o[-1] for o in shuffles})==marked==2
    assert {tuple(o.count(i) for i in J) for o in shuffles}=={(1,)*6} and common==1
assert '240 ordered continuations, 1440 marked updates' in lines[-1]
print('PASS frame replay receipt, chronology and terminal marker counts. Use replay.py for the pinned QMO run.')
