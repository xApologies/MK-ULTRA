"""Exact three-occurrence check, once no loss, no mixing and a common triple are certified."""
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import csv
G=list(permutations(range(3)))
I=G[0]
def then(p,q):return tuple(q[k] for k in p)
def options(mask):
    return [p for p in G if all(mask&(1<<(3*i+j)) for i,j in enumerate(p))]
allm=[options(m) for m in range(512)]
counts=Counter(map(len,allm))
print('Three-by-three relations by number of allowed bijections',sorted(counts.items()))
assert len(allm[-1])==6 and allm[0]==[]
assert [sum(all(p[i]==i for i in range(n)) for p in G) for n in range(4)]==[6,2,1,1]
all_paths=Counter(then(then(p,q),r) for p,q,r in product(G,repeat=3))
assert len(all_paths)==6 and all(v==36 for v in all_paths.values())
# Anonymous middle step still gives 6 outputs even with unique left and right matches.
assert all(len({then(then(p,q),r) for q in G})==6 for p,r in product(G,repeat=2))
rows=list(csv.DictReader((Path(__file__).resolve().parents[1]/'source/strand_history.csv').open()))
H={(int(r['label']),int(r['n'])):r['move_or_wait'] for r in rows}
ids=(12,22,32)
assert len({tuple(H[i,n] for n in range(3)) for i in ids})==1
# If a map binds origin to the three specific future slots of the recorded itinerary,
# its first two distinctions are needed in the next update and at n=8.
def fits(p,end):
    return all(H[i,n]==H[ids[p[k]],n] for k,i in enumerate(ids) for n in range(3,end+1))
assert [sum(fits(p,n) for p in G) for n in (2,3,7,8,17)]==[6,2,2,1,1]
print('PASS all 512 relations, 216 unconstrained three-stage paths, 36 paths per final assignment.')
print('PASS 6, 2, 1 possibilities with zero, one, two distinct bound pairs. Future actions cannot serve as advance inputs.')
