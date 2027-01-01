"""Exact checks on the saved comparison. Python standard library only."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
src = Path(__file__).resolve().parents[1] / "input"
def read(name):
    with (src / name).open(newline="") as f:
        return list(csv.DictReader(f))

rows = read("strand_history.csv")
sites = read("joint_history.csv")
R = {(int(a["label"]), int(a["n"])): a for a in rows}
J = {(int(a["n"]), int(a["j"])): a for a in sites}
I = range(36)
depths = range(18)
assert len(R) == len(rows) == 648 and len(J) == len(sites) == 108

def site(i, n):
    return int(R[i, n % 18]["j"])

def angle(j, n):
    return int(J[n % 18, j]["Z_angle_mod6"])

def residue(i, n):
    # Audit against the previous cyclic construction. This naming is a premise.
    return (i // 2 + n) % 3

def cells(n, inherit):
    return [(site(i,n), residue(i,n) if inherit else None) for i in I]

for n in depths:
    counts = Counter(site(i,n) for i in I)
    assert sum(counts.values()) == 36
    blocked = []
    for j in range(6):
        s = J[n,j]
        z = angle(j,n)
        assert z == (-2*j-n) % 6
        H = int(s["H_over_h"])
        Hnew = int(J[(n+1)%18,j]["H_over_h"])
        # Twice cosine and twice sine divided by sqrt(3), exact sixth-turn values.
        assert H == (2,1,-1,-2,-1,1)[z]
        assert 2*Hnew-H == 3*(0,1,1,0,-1,-1)[z]
        moved = sum(site(i,n)==j and site(i,n+1)==(j-1)%6 for i in I)
        assert moved == int(s["sent_to_jminus1_units36"])
        assert counts[j] == int(s["C_in_units36"]) in (5,8)
        assert counts[j]-moved == int(s["held_units36"]) > 0
        if not moved:
            blocked.append(j)
    assert len(blocked)==2
    for i in I:
        a = R[i,n]
        j,k = site(i,n),site(i,n+1)
        m = int(a["move_or_wait"]=="M")
        assert int(a["arrival_j"])==k==(j-m)%6
        assert int(a["delta_angle_sixths"]) == 2*m-1
        assert (angle(k,n+1)-angle(j,n)) % 6 == (2*m-1)%6
    for inherit in (False, True):
        # Divide each cell amplitude by its common Z and sqrt(cell size).
        # Compression is then a rational weighted average with no radicals.
        x,y = cells(n,inherit), cells(n+1,inherit)
        X,Y = Counter(x),Counter(y)
        assert len(X)==len(Y)==(18 if inherit else 6)
        overlaps = Counter(zip(y,x))
        assert all(sum(Fraction(overlaps[out,inp],Y[out]) for inp in X)==1 for out in Y)
        assert sum(Fraction(X[k],36) for k in X)==1
        if inherit:
            assert Counter(v for j,v in x)=={0:12,1:12,2:12}
            assert all(b[1]==(a[1]+1)%3 for b,a in overlaps)
            for r in range(3):
                assert sum(Fraction(X[k],12) for k in X if k[1]==r)==1
        for j in range(6):
            assert sum(Fraction(Y[k],36) for k in Y if k[0]==j)==Fraction(int(J[n,j]["C_out_units36"]),36)
for i in I:
    assert sum(R[i,t]["move_or_wait"]=="M" for t in depths)==6
    assert sum(int(R[i,t]["delta_angle_sixths"]) for t in depths)==-6
print("PASS 648 phase increments and 108 site counts. Both cell embeddings carry the normalized aligned state exactly.")

def dimensions(start,inherit):
    # Joint constancy of dephased occurrence amplitudes across every observed cell.
    blocks = [{i} for i in I]
    result = []
    for n in range(start,start+18):
        groups = defaultdict(set)
        for i,x in enumerate(cells(n,inherit)):
            groups[x].add(i)
        for g in groups.values():
            merged = set.union(*(b for b in blocks if b & g))
            blocks = [b for b in blocks if b.isdisjoint(g)]+[merged]
        result.append(len(blocks))
    if inherit:
        assert {frozenset(b) for b in blocks} == {
            frozenset(i for i in I if residue(i,start)==r) for r in range(3)}
    return result

for start in depths:
    assert dimensions(start,False) == [6,2]+[1]*16
    assert dimensions(start,True) == [18,8,5,4]+[3]*14
print("PASS every cyclic start. Lossless dimensions by snapshots are 6,2,1 for site and 18,8,5,4,3 for site plus inherited class.")
# General proof in phase.md. This checks the nonnegative mass identities for the
# full two-output simplex of rational masses on the recorded 1/36 grid.
for a in range(37):
    for b in range(37-a):
        x,y = Fraction(a,36),Fraction(b,36)
        assert 1-x*x-y*y == (1-x-y)*(1+x+y)+2*x*y
        assert (x*x+y*y==1) == (x==1 or y==1)
print("PASS rational two-output controls for the mass bound. The general unitary restriction uses the analytic proof.")
