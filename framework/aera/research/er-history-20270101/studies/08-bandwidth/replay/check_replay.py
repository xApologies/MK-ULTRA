"""Chronological replay with recorded targets reserved for scoring."""
import csv,hashlib,io,sys,runpy
from pathlib import Path
from fractions import Fraction as F
import sympy as S
here=Path(__file__).resolve().parent
predict=runpy.run_path(str(here/'predict.py'))['predict']
src=here.parent/'source'/'joint_history.csv'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
rows=list(csv.DictReader(src.open()))
assert len(rows)==108
ref={(int(r['n']),int(r['j'])):r for r in rows}
def read(n,col):return [int(ref[n,j][col]) for j in range(6)]
C=[read(n,'C_in_units36') for n in range(18)]
H=[read(n,'H_over_h') for n in range(18)]
# Field-based path uses only H[n-1],H[n] and the derived fixed graph.
def from_wave(x,y):
    V=[F(y[j]-x[j])-F(2*y[j]-y[j-1]-y[(j+1)%6],6) for j in range(6)]
    return [F(4,6)*(y[j]-y[(j+1)%6])*(V[j]+V[(j+1)%6]) for j in range(6)]
wave={n:from_wave(H[n-1],H[n]) for n in range(1,18)}
stock={n:predict(*C[n-2:n+1]) for n in range(2,18)}
# No wraparound, no use of later times for prediction.
lines=[['update','site','oldest','previous','current','predicted_sent','move_fraction','predicted_bond','wave_bond','saved_bond','predicted_next','saved_next']]
n_equal=0
for n,p in wave.items():
    assert p==read(n,'F_to_jplus1_units36')
for n,p in stock.items():
    assert p['shift']==1
    assert p['send']==read(n,'sent_to_jminus1_units36')
    assert p['next']==read(n,'C_out_units36')
    assert p['signed']==read(n,'F_to_jplus1_units36')
    assert all(p['fraction'][j]*C[n][j]==p['send'][j] for j in range(6))
    for j in range(6):
        if C[n][j]==C[n][(j+1)%6]:
            assert p['signed'][j]!=0
            n_equal+=1
        lines.append([n,j,C[n-2][j],C[n-1][j],C[n][j],p['send'][j],p['fraction'][j],p['signed'][j],
                      wave[n][j],ref[n,j]['F_to_jplus1_units36'],p['next'][j],ref[n,j]['C_out_units36']])
    # Opposite orientation, fixed offsets at every site and independent global field sign.
    rev=predict(*[[v[-j%6] for j in range(6)] for v in C[n-2:n+1]])
    assert rev['shift']==-1 and rev['signed']==[-p['signed'][5-j] for j in range(6)]
    assert predict(*[[v[j]+j*j for j in range(6)] for v in C[n-2:n+1]])['send']==p['send']
assert len(lines)==97 and n_equal==32
out=io.StringIO(newline='')
csv.writer(out,lineterminator='\n').writerows(lines)
dst=here/'predictions.csv'
if sys.argv[1:]==['--write']:dst.write_bytes(out.getvalue().encode())
else:assert out.getvalue().encode()==dst.read_bytes()
print('PASS 102 two-wave forecasts, 96 storage-only bond, sent and next-site forecasts, including 32 equal-stock transfers')
# A scalar record containing only the last two measurements need not suffice given unknown offsets.
def amp(u):return S.sqrt(S.Rational(2,3)*sum((v-S.Rational(sum(u),3))**2 for v in u))
def motion(u):return amp(u)+S.Rational(sum(u),3)-u[0]
A=[8,5,5];B=[2,5,5]
assert A[1:]==B[1:] and motion(A)==0 and motion(B)==4
# reject flat and incompatible patterns
for bad in ((C[0],C[0],C[0]),(C[0],C[1],C[0])):
    try:predict(*bad)
    except ValueError:pass
    else:raise AssertionError
# General phase, positive calibration and arbitrary fixed offsets, not just sampled D2 trace.
a,b=S.symbols('a b',real=True)
u=[(a,b),(b,b-a),(b-a,-a)]
D=lambda x,y:7*x*x-10*x*y+7*y*y
T=[D(*v) for v in u] # current, previous, oldest
G=a*a-a*b+b*b
assert S.expand(sum(T)-18*G)==0
assert S.expand(S.Rational(2,3)*sum((x-6*G)**2 for x in T)-(2*G)**2)==0
assert S.expand(8*G-T[2]-(2*a-b)**2)==0
assert S.expand(8*G-T[0]-(a+b)**2)==0
print('PASS orientation reversal, offset invariance, ambiguity of two scalar readings, arbitrary pure-phase identities and negative controls')
