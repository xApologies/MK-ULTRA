"""Test the information available without importing an origin-to-slot map."""
import csv
from collections import Counter
from itertools import permutations, product
from math import factorial, prod
from pathlib import Path
base=Path(__file__).resolve().parents[1]/"source"
with (base/"strand_history.csv").open(newline="") as f:
    rows={(int(r.pop("label")),int(r["n"])):r for r in csv.DictReader(f)}
with (base/"joint_history.csv").open(newline="") as f:
    site={(int(r["j"]),int(r["n"])):tuple(r.values()) for r in csv.DictReader(f)}
assert len(rows)==648 and len(site)==108

def prefix(i,t):
    out=[]
    for k in range(t+1):
        r=rows[i,k]
        j,v=int(r["j"]),int(r["arrival_j"])
        # Include every strand field except its supplied name. The site data are
        # shared by all occurrences at the given address, including both endpoints.
        out.append((tuple(r.values()),site[j,k],site[v,k]))
    return tuple(out)

def sym(ids,t):
    return prod(factorial(v) for v in Counter(prefix(i,t) for i in ids).values())
T=(12,22,32)
A=tuple(i for i in range(36) if rows[i,2]["arrival_j"]=="1")
O=tuple(i for i in range(36) if rows[i,2]["j"]=="2")
assert O==(12,17,22,27,32) and A==(1,4,8,12,18,22,28,32)
assert tuple(i for i in O if i in A)==T
assert len({prefix(i,2) for i in T})==1
assert [sym(T,t) for t in range(2,9)]==[6,2,2,2,2,2,1]
assert [sym(A,t) for t in range(2,9)]==[24,4,4,2,2,2,1]
assert [i for i in T if rows[i,3]["move_or_wait"]=="M"]==[32]
assert [i for i in T if rows[i,8]["move_or_wait"]=="M"]==[22]
print("PASS all motion, phase and site histories. Receipt symmetries through updates 2 to 8: 6,2,2,2,2,2,1 on arrivals and 24,4,4,2,2,2,1 on all eight.")
# Permutations use positions 0,1,2 in T; position 2 is share 32.
G=tuple(permutations(range(3)))
I=G[0]
def compose(p,q):return tuple(p[j] for j in q)
def subgroup(s):return I in s and all(compose(p,q) in s for p,q in product(s,repeat=2))
subgroups=[{g for g,x in zip(G,mask) if x} for mask in product([0,1],repeat=6)]
subgroups=[s for s in subgroups if subgroup(s)]
assert len(subgroups)==6
fix32={p for p in G if p[2]==2}
rot={p for p in G if all(p[(k+1)%3]==(p[k]+1)%3 for k in range(3))}
assert (len(rot),len(fix32),rot & fix32)==(3,2,{I})
def permits(group,t):
    return all(all(prefix(T[i],t)==prefix(T[g[i]],t) for i in range(3)) for g in group)
assert [sum(permits(s,t) for s in subgroups) for t in [2,3,8]]==[6,2,1]
assert not permits(rot,3) and permits(fix32,3) and not permits(fix32,8)
assert [s for s in subgroups if permits(s,8)]==[{I}]
# Timing of a hidden identification lost under an unchanged source-level read.
# A single common two-valued read per occurrence leaves some pair swappable.
for bits in product([0,1],repeat=3):
    preserving={g for g in G if tuple(bits[j] for j in g)==bits}
    assert len(preserving)>=2 and not permits(preserving,8)
print("PASS all six symmetry subgroups and eight binary readings. One inherited occurrence plus an oriented cycle determines the full match if both survive.")
# A completed return of the ancestry map does not prove intermediate recovery.
hop={compose(r,compose(q,p)) for p,q,r in product(rot,repeat=3)}
assert hop==rot
assert sum(compose(r,compose(q,p))==I for p,q,r in product(rot,repeat=3))==9
assert all(compose(r,compose(q,p))==I for p,q,r in product(rot & fix32, repeat=3))
print("PASS all 27 oriented three-stage matchings. Nine return the original assignment. One keeps the anchor throughout.")
