"""Exact six-angle test. Requires only Python 3 and input/joint_history.csv.

Complex numbers live in Z[w], w^2+w+1=0. Pairs (a,b) represent a+b*w.
A dyadic angle pi*Z/3 therefore contributes w**Z. No physical units are inferred.
"""
import csv
from fractions import Fraction
from hashlib import sha256
from pathlib import Path


def require(statement):
    if not statement:
        raise ValueError("history identity failed")


def rotate(v, k):
    a, b = v
    for _ in range(k % 3):
        a, b = -b, a-b
    return a, b


def moment(cut, field, use_site=False):
    parts = [0, 0, 0]
    for row in cut:
        exponent = int(row["j" if use_site else "Z_angle_mod6"])
        parts[exponent % 3] += int(row[field])
    a, b, c = parts
    return a-c, b-c


src = Path(__file__).resolve().parent / "input" / "joint_history.csv"
require(sha256(src.read_bytes()).hexdigest() ==
        "34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0")
with src.open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
data = {(int(row["n"]), int(row["j"])): row for row in rows}
require(len(data) == len(rows) == 18*6)
for n in range(18):
    cut = [data[n, j] for j in range(6)]
    for j, row in enumerate(cut):
        require(int(row["Z_angle_mod6"]) == (-n-2*j) % 6)
        require(int(row["Q"]) == int(row["bond_to_jplus1"] == "high"))
        require(int(row["C_in_units36"]) == 8 - 3*int(row["Q"]))
        # Same-cut identity, no extra cut after the final sample.
        require(int(row["C_out_units36"]) == 8 - 3*int(cut[(j-1)%6]["Q"]))
        if n+1 < 18:
            nxt = data[n+1, j]
            require(int(nxt["Q"]) == int(cut[(j-1)%6]["Q"]))
            require(int(row["C_out_units36"]) == int(nxt["C_in_units36"]))
    for field, expected in [("C_in_units36", (0,6)),
                            ("C_out_units36", (-6,-6)),
                            ("Q", (0,-2)),
                            ("H_over_h", (6*(-1)**n,0))]:
        require(moment(cut, field) == expected)
        require(moment(cut, field, use_site=True) == rotate(expected,n))
    a,b = moment(cut, "C_in_units36")
    c,d = moment(cut, "C_out_units36")
    require(rotate((a,b),1) == (c,d))
    # Im(conj(A)*B)^2 = 3(ad-bc)^2/4. Each tensor is normalized by 36.
    area2 = Fraction(3*(a*d-b*c)**2,16*36**4)
    require(area2 == Fraction(1,6912))
print("Verified all 108 rows and 17 transitions. Projected area squared =", area2)
print("A fixed relation between input and output moments allows no inference")
print("of independent physical excitations or a causal activation rule.")
