"""Verify marked prefixes and re-use all labeled transfers of the previous History."""
from pathlib import Path
from itertools import permutations
import csv
import sympy as S

# Symbolic phase readout. x,y are the real and imaginary parts of Y.
x,y=S.symbols('x y', real=True)
xi=(-1+S.I*S.sqrt(3))/2
Y=x+S.I*y
def Re(q): return S.simplify(S.re(S.expand_complex(q)))
def d(m): return S.simplify(m-Re(xi*Y*(1-xi**(-m))/(1-xi**-1)))
def s(m): return 1-Re(xi*Y*xi**(-m))
def c(m): return 3+Re(xi**(-m-1)*Y)
for m in range(3):
    assert S.simplify(d(m+1)-d(m)-s(m))==0
    assert S.simplify(c(m+1)-c(m)+s(m)-s(m-1))==0
    assert S.simplify(d(m+3)-d(m))==3
src=Path(__file__).resolve().parents[1]/'source'
def read(f):
    with (src/f).open() as file: return list(csv.DictReader(file))
r=read('strand_history.csv')
rec=read('joint_history.csv')
assert len(r)==648 and len(rec)==108
flows={(int(a['n']),int(a['j'])):a for a in rec}
by={(int(a['n']),int(a['label'])):a for a in r}
assert len(by)==648 and len(flows)==108
stock=lambda j,n:(5,8,5)[(j-n)%3]
out=lambda j,n:(3,3,0)[(j-n)%3]
def D(j,m):
    q,r=divmod(m,3)
    return 6*q+sum(out(j,k) for k in range(r))
def ledger(j,M):
    k=(j+1)%6
    return stock(j,0)+D(k,M[k])-D(j,M[j])
assert ledger(0,[6,0,0,0,0,0])<0
assert [D(j,18) for j in range(6)]==[36]*6
N=range(6)
cnt=antipodal=0
for n in range(18):
    moves=[[] for _ in N]
    waits=[[] for _ in N]
    for i in range(36):
        a=by[n,i]
        j=int(a['j'])
        b=int(a['arrival_j'])
        assert int(by[(n+1)%18,i]['j'])==b
        delta=int(a['delta_angle_sixths'])
        if a['move_or_wait']=='M':
            assert b==(j-1)%6 and delta==1
            moves[j].append(i)
        else:
            assert b==j and a['move_or_wait']=='W' and delta==-1
            waits[j].append(i)
    for j in N:
        assert len(moves[j])==out(j,n)==int(flows[n,j]['sent_to_jminus1_units36'])
        assert len(waits[j])+len(moves[j])==stock(j,n)==int(flows[n,j]['C_in_units36'])
        assert int(flows[n,j]['Z_angle_mod6'])==(-2*j-n)%6
    for order in permutations(N):
        M=[n]*6
        labels=[set(moves[j]+waits[j]) for j in N]
        angles=[0]*36
        for j in order:
            k=(j-1)%6
            # Transfer labeled starting shares only, before the local rotation.
            assert set(moves[j])<=labels[j]
            for i in moves[j]:
                labels[j].remove(i)
                labels[k].add(i)
                angles[i]+=2-(M[k]-n)
            for i in labels[j]: angles[i]-=1
            M[j]+=1
            assert [len(t) for t in labels]==[ledger(l,M) for l in N]
            assert all(len(t)>0 for t in labels) and sum(map(len,labels))==36
            gaps=[-2+M[l]-M[(l+1)%6] for l in N]
            assert sum(gaps)==-12 and min(gaps)>=-3 and max(gaps)<=-1
            if M!=[n+1]*6:
                assert -3 in gaps
                antipodal+=1
            cnt+=1
        assert [len(t) for t in labels]==[stock(l,n+1) for l in N]
        assert angles==[int(by[n,i]['delta_angle_sixths']) for i in range(36)]
        for j in N:
            assert all(int(by[n,i]['arrival_j'])==j for i in labels[j])
assert cnt==77760 and antipodal==64800
for i in range(36):
    assert sum(int(by[n,i]['delta_angle_sixths']) for n in range(18))==-6
    assert sum(by[n,i]['move_or_wait']=='M' for n in range(18))==6
print('PASS exact phase sum, 18 rounds x 720 orders x 6 prefix occurrences =',cnt)
print('PASS',antipodal,'proper nonempty prefix occurrences with an antipodal edge. Lifted spatial degree -2.')
print('PASS 36 saved labels, one backward circuit and phase degree -1 each. No schedule admission assumed.')
