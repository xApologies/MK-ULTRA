"""Exact pre-cut identities for the archived six-site projection and signed D2 stress comparison."""
import hashlib, csv
from pathlib import Path
from fractions import Fraction
import sympy as S
root=Path(__file__).resolve().parent/'input'
def read(name,sha):
    path=root/name
    assert hashlib.sha256(path.read_bytes()).hexdigest()==sha
    with path.open(encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))
J=read('joint_history.csv','34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0')
T=read('strand_history.csv','8ab00acb4840cfe1aa6749eabb357e0e69f05e901abe99662042b191b558de04')
R={(int(q['n']),int(q['j'])):q for q in J}
A={(int(q['n']),int(q['label'])):q for q in T}
assert len(R)==len(J)==108 and len(A)==len(T)==648
def col(t,j,name):return int(R[t,j%6][name])
def pop(t,j,move=False):
    return {k for k in range(36) if int(A[t,k]['j'])==j%6 and (not move or A[t,k]['move_or_wait']=='M')}
def Z(t,j):return col(t,j,'Z_angle_mod6')
x=S.symbols('x',positive=True)
rt=S.sqrt(3)
bO=S.Matrix([[1,0]])
bL=S.Matrix([[-1,rt]])/2
bR=S.Matrix([[-1,-rt]])/2
rot=S.Matrix([[-1,rt],[-rt,-1]])/2
zero=S.zeros(1,2)
def B(t,j):
    a=(Z(t,j)+Z(t,j+1))%6
    return {0:bO,2:bL,4:bR}[a]
def kick(t,j):return B(t,j)*(1 if col(t,j,'Q') else x)
for t in range(18):
    for k in range(36):
        q=A[t,k]
        j=int(q['j'])
        m=q['move_or_wait']=='M'
        assert q['move_or_wait'] in ('W','M')
        assert int(q['arrival_j'])==(j-int(m))%6
        assert int(q['delta_angle_sixths'])==2*int(m)-1
        if t<17:assert q['arrival_j']==A[t+1,k]['j']
    for j in range(6):
        assert len(pop(t,j))==col(t,j,'C_in_units36')
        assert len(pop(t,j,True))==col(t,j,'sent_to_jminus1_units36')
        assert col(t,j,'gap_over_h')==col(t,j,'H_over_h')-col(t,j+1,'H_over_h')
        assert (col(t,j,'gap_over_h')==0)==(col(t,j,'Q')==0)
        assert (sum((kick(t,j+e) for e in (-1,0,1)),zero)+(1-x)*bO).expand()==zero
    assert sum((B(t,j) for j in range(6)),zero)==zero
print('PASS  108 site records, 648 occurrence actions and 108 equal neighborhood sums')
visits=0
for t in range(17):
    gross=[col(t,j,'C_in_units36')+col(t,j+1,'C_in_units36') for j in range(6)]
    target={j for j in range(6) if gross[j]==min(gross)}
    assert len(target)==2 and target=={j for j in range(6) if col(t+1,j,'gap_over_h')==0}
    assert target=={j for j in range(6) if abs(col(t,j+1,'H_over_h'))==2}
    for j in target:
        visits+=1
        assert [Fraction(gross[(j+e)%6],max(gross)) for e in (-1,0,1)]==[1,Fraction(10,13),1]
        assert [col(t,j+e,'Q') for e in (-1,0,1)]==[0,1,1]
        assert [B(t,j+e) for e in (-1,0,1)]==[bO,bL,bR]
        assert [B(t+1,j+e) for e in (-1,0,1)]==[bR,bO,bL]
        assert 2*Z(t,j+1)%6==0 and 2*Z(t,j)%6==4
        assert bR*rot==bO and all(B(t+1,j+e)*rot==B(t,j+e) for e in (-1,0,1))
        paid=pop(t,j+1,True)
        assert len(pop(t,j))==5 and len(paid)==3 and not pop(t,j,True)
        assert pop(t+1,j)==pop(t,j)|paid
        assert len(pop(t+1,j,True))==3 and len(paid & pop(t+1,j,True))==1
        assert not pop(t+1,j+1,True)
        wanted=-(1-x)*bR
        Bsum=sum((kick(t,j+e) for e in (-1,0,1)),zero)
        assert (Bsum*rot.T-wanted).expand()==zero
        assert (wanted-x*Bsum*rot.T+(1-x)**2*bR).expand()==zero
assert visits==34
print('PASS  34 prior-cut selectors, phase transports, occurrence overlaps and weak-drift residuals')
a,b,c=S.symbols('a b c')
eq=a*x*bO+b*bL+c*bR+(1-x)*bO
assert S.solve([d for q in eq for d in S.Poly(q,x).all_coeffs()],(a,b,c),dict=True)==[{a:1,b:1,c:1}]
print('PASS  Unique x-independent scalar combination on the three adjacent kick rows')
