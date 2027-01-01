"""Check the stored cut data. Label ranks use the analytical fixed-sign result in passive.md."""
from pathlib import Path
import csv,hashlib,io,sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
data=here.parent/'input/joint_history.csv'
assert hashlib.sha256(data.read_bytes()).hexdigest()=='34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
rows=list(csv.DictReader(data.read_text().splitlines()))
N,J=range(18),range(6)
r={(int(o['n']),int(o['j'])):o for o in rows}
assert len(rows)==108 and set(r)=={(n,j) for n in N for j in J}
def field(n,j):return int(r[n,j%6]['H_over_h'])
def gap(n,j):return field(n,j)-field(n,j+1)
for n in N:
    assert sum(not gap(n,j) for j in J)==2
    for j in J:
        f=field(n,j)
        assert f==(-1)**n*(2 if (j-n)%3==0 else -1)
        assert gap(n,j)==int(r[n,j]['gap_over_h'])
        assert r[n,j]['bond_to_jplus1']==('high' if gap(n,j) else 'low')
        if n:
            old=field(n-1,j)
            assert f*f-old*f+old*old==3
        if 0<n<17:
            assert 3*(2*f-old-field(n+1,j))==gap(n,j)-gap(n,j-1)
for j in J:
    assert '0110110' in ''.join(str(int(bool(gap(n,j)))) for n in range(1,17))
buf=io.StringIO()
w=csv.writer(buf,lineterminator='\n')
w.writerow(['first_cut','last_cut','length','zero_gaps_each_interior_cut','rank_s_ne_1_of_27','rank_s_eq_1_of_27','method'])
for k in (5,6,18):
    for n in range(19-k):
        assert all(sum(not gap(t,j) for j in J)==2 for t in range(n+1,n+k-1))
        w.writerow([n,n+k-1,k,2,24 if k==5 else 25,23 if k==5 else 25,'passive.md exact wave theorem, fixed sign'])
p=here/'windows.csv'
if sys.argv[1:]==['--write']:p.write_bytes(buf.getvalue().encode())
assert p.read_text()==buf.getvalue()
print('PASS 108 stored site rows, 96 force balances, 102 two-cut invariants. All 6 edges have two flanked strong pairs.')
print('PASS 14 five-cut and 13 six-cut windows plus the full record. Fixed-sign augmented rank 25 of 27 at 18 cuts.')
