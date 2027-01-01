"""Exact exposure, ledger, scalar, and class-label tests. No model parameters are fitted."""
import csv
import itertools
from collections import Counter, defaultdict
from pathlib import Path

import sympy as sp

if not __debug__:
    raise RuntimeError("Enable Python assertions")

I = sp.eye(2)
q, a, b, x, y = sp.symbols("q a b x y", real=True)
lam = 1 - 2*q
M = sp.Matrix([[1-q, q], [q, 1-q]])
change = sp.Matrix([[1, 1], [1, -1]])
assert sp.simplify(change*M*change.inv()) == sp.diag(1, lam)
state = sp.Matrix([a, b])
assert sp.expand(state.dot(state) - (M*state).dot(M*state) - 2*q*(1-q)*(a-b)**2) == 0
assert M.det().expand() == lam
s = sp.sqrt(3)
turn = sp.Matrix([[-1, -s], [s, -1]]) / 2
assert sp.simplify((M*turn-turn*M).det()) == -3*q**2
print("PASS R2 sum, contrast, norm contraction and one-cell rotation obstruction")

# Three actual class labels interpreted conditionally as three equally spaced rows.
U = sp.Matrix([[2, 0], [-1, s], [-1, -s]]) / 2
left = sp.Rational(2, 3) * U.T
assert left*U == I
assert U*left == sp.eye(3)-sp.ones(3)/3
assert sp.ones(1, 3)*U == sp.zeros(1, 2)
z = U*sp.Matrix([x, y])
assert sp.expand(z.dot(z)/3 - (x*x+y*y)/2) == 0
assert sp.expand((a*sp.ones(3, 1)+sp.sqrt(2)*z).dot(a*sp.ones(3, 1)+sp.sqrt(2)*z)/3 - (a*a+x*x+y*y)) == 0
qs = sp.symbols("q0:3", real=True)
Q = sp.diag(*qs)
assert sp.solve(list(sp.ones(1, 3)*Q*U), qs[:2], dict=True) == [{qs[0]: qs[2], qs[1]: qs[2]}]
assert sp.solve(list((left*Q*U)*turn-turn*(left*Q*U)), qs[:2], dict=True) == [{qs[0]: qs[2], qs[1]: qs[2]}]
# R2 fluxes carried by two stock fields. At all finite n both directions survive.
for n in range(4):
    moved = (sp.eye(3)-2*Q)**n
    gross_contrast = sp.ones(1, 3)*Q*moved*U
    assert gross_contrast.subs(dict.fromkeys(qs, q)) == sp.zeros(1, 2)
    assert moved.subs(dict.fromkeys(qs, q)) == sp.eye(3)*lam**n
    assert (left*moved*U).subs(dict.fromkeys(qs, q)) == I*lam**n
g = sp.Rational(3, 25)
assert lam.subs(q,g)**3 == sp.Rational(6859, 15625)
print("PASS class quadrature, equal exposure criterion, and two recoverable raw columns at cycle 3")

# For distinct nonzero q levels, successive directed differences separate block sums.
V = sp.Matrix(3, 3, lambda k,j: qs[j]*(1-2*qs[j])**k)
assert sp.factor(V.det() - sp.prod(qs)*sp.prod(2*(qs[i]-qs[j]) for i,j in itertools.combinations(range(3),2))) == 0
print("PASS directed ledger separates three distinct active exposures in three cycles")

ranks = Counter()
perms = set()
for p in itertools.permutations(range(3)):
    P = sp.eye(3)[list(p), :]
    T = left*P*U
    assert T.T*T == I and T.det() == P.det() and P*U == U*T
    perms.add(tuple(T))
    ranks[2 - (T-I).rank()] += 1
assert ranks == {0:2, 1:3, 2:1} and len(perms) == 6
# Known class advance r -> r+1. The input column moves forward one slot.
assert left*sp.eye(3)[[2, 0, 1], :]*U == turn
print("PASS known class advance is a 120-degree contrast turn. Relative swap preserves one signed component, 3-cycle zero")

root = Path(__file__).resolve().parents[1] / "input"
def read(file):
    with (root / (file + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))

rules = defaultdict(list)
for row in read("decisions"):
    if row["next"] == "M":
        rules[int(row["row"]), int(row["s"])].append(int(row["r"]))
assert set(rules) == set(itertools.product(range(1,8),range(2)))
assert all(sorted(v) == [0, 1, 2] for v in rules.values())
rows = read("strand_history")
S = {(int(i["n"]), int(i["label"])): i for i in rows}
J = {(int(i["n"]), int(i["j"])): i for i in read("joint_history")}
assert len(rows) == len(S) == 18*36 and len(J) == 18*6
groups = defaultdict(list)
for (n,i), row in S.items():
    j = int(row["j"])
    move = row["move_or_wait"] == "M"
    arrival = int(row["arrival_j"])
    assert arrival == (j-int(move))%6 == int(S[(n+1)%18, i]["j"])
    assert int(row["delta_angle_sixths"]) == (1 if move else -1)
    groups[n,j,move].append((i//2+n)%3)
for (n,j), row in J.items():
    m = groups.get((n,j,True), [])
    w = groups[n,j,False]
    assert (len(m),len(w)) == (int(row["sent_to_jminus1_units36"]),int(row["held_units36"]))
    assert int(row["C_in_units36"]) == len(m)+len(w)
    if m:
        assert sorted(m) == [0,1,2]
    assert len(w)%3 != 0
    assert int(row["Z_angle_mod6"]) == (-2*j-n)%6
assert sum(m for n,j,m in groups) == 72 and len(groups)==180
print("PASS all seven routing tables and all 72 saved moving triples are class-balanced. No waiting group in 108 is balanced. Each moving triple shares one recorded site phase and increment")

# The site frame reconciles the class advance with the double-angle response.
rotations = [I, turn, turn**2]
for (n,i), row in S.items():
    j = int(row["j"])
    jp = int(row["arrival_j"])
    delta = int(row["delta_angle_sixths"])
    assert rotations[-jp%3]*turn*rotations[j%3] == rotations[-delta%3]
    assert rotations[(n-j)%3] == rotations[-int(J[n,j]["Z_angle_mod6"])%3]
for idx in range(3):
    one_row = U[idx,:]
    G = one_row.T*one_row
    assert G.eigenvals() == {0:1,1:1}
    assert (U.T*U-G).eigenvals() == {sp.Rational(1,2):1,sp.Rational(3,2):1}
print("PASS all 648 site-frame transfers and all three possible singleton/doubleton power spectra")

# Starting from each displayed moving triple, follow its original members with no re-encoding.
def split(steps):
    prefix = []
    for motions in steps:
        prefix.append(motions)
        if len(set(motions)) > 1:
            return tuple(prefix)
    raise AssertionError("No split on this route")

future = Counter()
arrivals = defaultdict(list)
for (n,i), row in S.items():
    if row["move_or_wait"] == "M":
        arrivals[n,int(row["j"])].append(i)
for (n,j), members in arrivals.items():
    ordered = sorted(members, key=lambda i: (i//2+n)%3)
    prefix = split(''.join(S[(n+t)%18,i]["move_or_wait"] for i in ordered) for t in range(1,19))
    future[(j-n)%3, prefix] += 1
assert future == {(0,("MWW",)):36, (1,("WWW","MMW")):36}
assert sorted(arrivals[2,2], key=lambda i:(i//2+2)%3) == [32,22,12]
print("PASS saved route. 36 triples split on the next decision and 36 on the second. Triple 32,22,12 splits MWW")

D = read("decisions")
delays = []
for case in range(1,8):
    f = {(int(r["s"]),r["past"],int(r["r"])):(int(r["new_s"]),r["new_past"],int(r["new_r"]))
         for r in D if int(r["row"])==case}
    assert set(f) == set(f.values()) and len(f) == 18
    assert all((k[2]+1)%3 == f[k][2] for k in f)
    for p in (0,1):
        keys = sorted((k for k in f if k[0]==p and f[k][1][-1]=="M"),key=lambda k:k[2])
        assert [k[2] for k in keys] == [0,1,2]
        words = []
        for t in range(18):
            keys = [f[k] for k in keys]
            words.append(''.join(f[k][1][-1] for k in keys))
        if p == 0:
            assert split(words) == ("MWW",)
        else:
            delays.append(len(split(words)))
assert delays == [3,2,2,3,2,2,4]
print("PASS first split delays for routes 1 to 7 at residue 0 all 1 and at residue 1", delays)

# Conditional amplitude code. A fixed coefficient f_k is carried by every member
# with initial class k. Physical envelope and indexed readout are separate inputs.
P = sp.ones(3, 1).row_join(sp.sqrt(2)*U)
assert P.T*P == 3*sp.eye(3)
for n,j,r in itertools.product(range(3),repeat=3):
    assert U[(r-j)%3,:] * rotations[(n-j)%3] == U[(r-n)%3,:]
for case in range(1,8):
    table = {(int(r["s"]),r["past"],int(r["r"])):r["next"] for r in D if int(r["row"])==case}
    bins, moving = defaultdict(list), defaultdict(list)
    for i in range(36):
        k = (i//2)%3
        j = int(S[0,i]["j"])
        past = ""
        for n in range(18):
            r = (k+n)%3
            move = S[n,i]["move_or_wait"] if n<2 else table[(j-n)%3,past,r]
            if case==5:
                assert (j,move) == (int(S[n,i]["j"]),S[n,i]["move_or_wait"])
            bins[n,j,k].append(i)
            if move=="M":
                moving[n,j,k].append(i)
            past = (past+move)[-2:]
            j = (j-int(move=="M"))%6
        assert j == int(S[0,i]["j"])
    assert len(bins)==18*6*3
    for (n,j,k), members in bins.items():
        assert members and all((i//2)%3==k for i in members)
        gap = int(J[n,j]["H_over_h"])-int(J[n,(j-1)%6]["H_over_h"])
        assert gap in (-3,0,3)
        assert len(moving[n,j,k]) == int(gap!=0) == int((j-n)%3!=2)
    # Within each class the row consists of 1/count for present members.
    # Integer numerator rows have the same rank. Test every cyclic start.
    for cut in range(18):
        matrices = [[],[],[]]
        ranks = []
        omitted = set()
        for t in range(3):
            n = (cut+t)%18
            for j,k in itertools.product(range(6),range(3)):
                matrices[k].append([int(i in bins[n,j,k]) for i in range(36) if i//2%3==k])
            ranks.append(sum(sp.Matrix(block).to_DM().rank() for block in matrices))
            if t<2:
                for j,k in itertools.product(range(6),range(3)):
                    omitted.update(moving[n,j,k])
                counts = Counter(len(set(bins[cut,j,k])-omitted) for j,k in itertools.product(range(6),range(3)))
                assert counts == ({0:2,1:8,2:8} if t==0 else {0:4,1:14})
        assert ranks == [18,28,36]
print("PASS conditional class-mean observation. Every site contains all three initial classes. Exact ranks 18, 28 and 36 over one to three cuts at each of 126 starts")

# Read current class from a linked past, for a fixed calibrated routing convention.
lengths = []
for case in range(1,8):
    previous = {(int(r["new_s"]),r["new_past"],int(r["new_r"])):(int(r["s"]),r["past"],int(r["r"]))
                for r in D if int(r["row"])==case}
    words = {}
    for key in previous:
        cursor = key
        word = ""
        for _ in range(18):
            word = cursor[1][-1] + word
            cursor = previous[cursor]
        words[key] = word
    for length in range(1,19):
        decoder = defaultdict(set)
        for (p,_,r),word in words.items():
            decoder[p,word[-length:]].add(r)
        if all(len(values)==1 for values in decoder.values()):
            break
    assert len(decoder)==18
    lengths.append(length)
    if case==5:
        for n in range(length,18):
            observed = defaultdict(set)
            for i in range(36):
                word = ''.join(S[t,i]["move_or_wait"] for t in range(n-length,n))
                observed[(int(S[n,i]["j"])-n)%3,word].add((i//2+n)%3)
            assert observed == decoder
        for i in (10,20):
            assert int(S[9,i]["j"])==4 and ''.join(S[t,i]["move_or_wait"] for t in range(1,9))=="WWMWWWWM"
        assert {(i//2+9)%3 for i in (10,20)}=={1,2}
assert lengths==[9,5,4,8,9,8,12]
print("PASS minimal individual motion memory for a calibrated class decoder",lengths)
