"""ER151. Conditional exact-anchor check on ER148's reconstructed forks.
No assignment of a basin readout to the two extreme White grid values.
Use python -I -B anchors151.py [folder containing preferred_moves.tsv].
"""
from pathlib import Path
from collections import Counter,defaultdict
from hashlib import sha256
import sys,csv
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
grid=base/'preferred_moves.tsv'
assert sha256(grid.read_bytes()).hexdigest()=='ede60ad8cd88caf825799bacb89a332cddd3b1bbb3ee68e6a8f9bcba2344cc39'
types=Counter()
counts=defaultdict(Counter)
with grid.open(encoding='utf-8',newline='') as f:
    for r in csv.DictReader(f,delimiter='\t'):
        if r['full_classes']!='2':continue
        a,b=int(r['a']),int(r['b'])
        assert a in range(1,7) and b in range(1,7)
        i,j=(int(r[k][1:],2) for k in ('donor','receiver'))
        x=[a,b,b,a]
        x[i]-=int(r['delta'])
        x[j]+=int(r['delta'])
        flags=tuple(any(x[v] not in range(1,7) for v in d) for d in ((0,3),(1,2)))
        types[flags]+=1
        counts[a,b][any(flags)]+=1
assert types=={(False,False):104,(True,False):24,(False,True):24,(True,True):8}
assert Counter(c[False] for c in counts.values())=={4:14,8:6}
print('PASS Conditional exact-anchor comparison. Of 160 candidate outputs, 104 stay at the six anchors. Out-of-anchor counts are 24 on D0 only, 24 on D1 only, 8 on both.')
print('PASS All eight candidate outputs remain at anchors for 6 forks. Four do for each remaining 14. No assignment of an extreme grid point to a basin.')
