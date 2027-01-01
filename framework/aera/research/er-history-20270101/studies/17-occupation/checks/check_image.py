"""Compute the scalar wave's occurrence projection and the second signed direction from the actual saved History."""
from pathlib import Path
import csv
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')
data=Path(__file__).resolve().parents[1]/'input'
def rows(f):
    with (data/(f+'.csv')).open(newline='') as h:return list(csv.DictReader(h))
tracks={(int(v['label']),int(v['n'])):v for v in rows('strand_history')}
site={(int(v['j']),int(v['n'])):v for v in rows('joint_history')}
def mask(k):
    return S.Matrix(6,36,lambda j,i:int(int(tracks[i,int(k)]['j'])==j))
F=S.Matrix([[int(int(tracks[i,n]['j'])==j and tracks[i,n]['move_or_wait']=='M') for i in range(36)] for n in range(18) for j in range(6) if int(site[j,n]['sent_to_jminus1_units36'])])
W=S.Matrix.hstack(*F.nullspace())
assert W.shape==(36,2) and F.shape==(72,36)
PK=W*(W.T*W).inv()*W.T
assert PK==S.Matrix(36,36,lambda i,l:S.Rational(3*int(i//2%3==l//2%3)-1,36))
I=S.eye(3); V=I-S.ones(3)/3
PV=V.row_join(V).col_join(V.row_join(V))/2
def q(n):return S.Matrix([int(site[j,n%18]['H_over_h']) for j in range(6)])
D=S.eye(6)-S.eye(6)[[1,2,3,4,5,0],:]
t=S.symbols('t')
R=S.Matrix([[1,-S.sqrt(3)],[S.sqrt(3),1]])/2
for n in range(18):
    B=mask(n)
    assert B*PK==mask(0)*PK
    assert 6*PK*B.T*B*PK==PK and 6*B*PK*B.T==PV
    H=q(n); pi=H-q(n-1); w=(2*pi-H)/S.sqrt(3)
    X=H.row_join(pi)
    assert X.T*X==S.Matrix([[12,6],[6,12]]) and PV*X==X
    lift=6*PK*B.T*X
    assert B*lift==X and F*lift==S.zeros(72,2)
    assert lift==S.Matrix(36,2,lambda i,k:-X[(2-i//2)%3,k])
    naive=B.T*H
    assert (PK*naive).dot(PK*naive)/naive.dot(naive)==S.Rational(1,33)
    PS=B.T*(B*B.T).inv()*B
    angles=(W.T*W).inv()*W.T*PS*W
    assert angles.eigenvals()=={S.Rational(1,40):1,S.Rational(1,30):1}
    Y=H.row_join(w)
    assert Y.T*Y==12*S.eye(2)
    assert Y*R==q(n+1).row_join((q(n+1)-2*H)/S.sqrt(3))
    L=D.T*S.diag(*(1 if site[j,n]['bond_to_jplus1']=='high' else t for j in range(6)))*D/3
    assert (L*Y-Y*S.diag(1,(1+2*t)/3)).applyfunc(S.expand)==S.zeros(6,2)
    def vec(k):return (q(k)-2*q(k-1))/S.sqrt(3)
    assert q(n+1)-2*H+q(n-1)+L*H==S.zeros(6,1)
    assert (vec(n+1)-2*w+vec(n-1)+L*w-2*(t-1)*w/3).applyfunc(S.expand)==S.zeros(6,1)
    raw=D*H
    for j in range(6):
        if raw[j]==0:assert ((D*w)[j])**2==12
print('PASS 72 x 36 crossing kernel reconstructed. Exact site isometry, unique inverse and signed two-slice lift on 18 cuts')
print('PASS raw site replication has 1/33 squared overlap. Principal squared cosines 1/40 and 1/30')
print('PASS field and momentum span the plane. The orthogonal profile fails on both weak edges at each cut for every 0 < x < 1')
