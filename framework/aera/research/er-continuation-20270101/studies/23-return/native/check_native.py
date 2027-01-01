"""Exact checks on archived cuts, conditional on the fixed-base and support tests."""
import csv
import hashlib
import itertools
from pathlib import Path
from sympy import Matrix, Rational, expand, symbols, zeros

data = Path(__file__).resolve().parents[1] / 'input' / 'joint_history.csv'
assert hashlib.sha256(data.read_bytes()).hexdigest() == '34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
rows = list(csv.DictReader(data.read_text().splitlines()))
R = {(int(r['n']), int(r['j'])):r for r in rows}
assert len(R) == len(rows) == 18*6
x = symbols('x', positive=True)
def H(n):
    return Matrix([int(R[n%18,j]['H_over_h']) for j in range(6)])

def weak(n):
    return {j for j in range(6) if R[n%18,j]['bond_to_jplus1']=='low'}

D = zeros(6)
for j in range(6):
    D[j,j], D[j,(j+1)%6] = 1, -1

def K(n, drop=()):
    W = zeros(6)
    for j in range(6):
        W[j,j] = (0 if j in drop else x**2 if j in weak(n) else 1)*Rational(1,3)
    return D.T * W * D

def qform(k,h):
    return expand(h.dot(k*h))

for j in range(6):
    bits = []
    for n in range(18):
        s = (j-n)%3
        row = R[n,j]
        assert int(row['s']) == s
        high = (s!=1)
        assert (j not in weak(n)) == high
        assert int(row['F_to_jplus1_units36']) == -3*high
        assert int(R[n,(j+1)%6]['sent_to_jminus1_units36']) == 3*high
        bits.append(high)
    # The only possible nonconstant threshold mask is precisely the high cuts.
    for n in range(18):
        assert sum((bits+bits)[n:n+3]) == 2
        if not bits[n]:
            assert (bits+bits)[n:n+4] == [False,True,True,False]
print('PASS directed transfer support and two-cut runs on every edge, including periodic boundaries')

for n in range(18):
    w = weak(n)
    assert len(w) == 2 and {j for j,v in enumerate(D*H(n)) if v == 0} == w
    h = H(n-1)
    z = qform(K(n-1),h)
    assert z == 12
    for choices in itertools.product((0,1),repeat=2):
        drop = {j for j,c in zip(sorted(w),choices) if c}
        m = 2-len(drop)
        k = K(n,drop)
        assert (k*H(n)-H(n)).expand() == zeros(6,1)
        assert expand(qform(k,h)/z - Rational(1,2) - m*x**2/4) == 0
        v = ((K(n)-k)*h).expand()
        assert {j for j,c in enumerate(v) if c!=0} == drop.union({(j+1)%6 for j in drop})
        assert all(c==0 or expand(c*c - x**4)==0 for c in v)
        assert k.rank()==(4 if m==0 else 5)
print('PASS 18 cuts times four masks. Same instantaneous field force, exact preceding-field ratios, local residuals and ranks')
