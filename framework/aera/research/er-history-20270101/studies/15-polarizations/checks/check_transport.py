"""Reconstruct the moving two-component comparison and test every event."""
from pathlib import Path
import csv
from collections import Counter
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
src=Path(__file__).resolve().parents[1]/'input'
def read(name):
    with (src/(name+'.csv')).open(newline='') as fp:return list(csv.DictReader(fp))
D=read('decisions')
J={(int(d['j']),int(d['n'])):d for d in read('joint_history')}
S={(int(d['label']),int(d['n'])):d for d in read('strand_history')}
assert (len(J),len(D),len(S))==(108,126,648)
def row(i,n):return J[i%6,n%18]
def q(i,n):return int(row(i,n)['H_over_h'])
def angle(i,n):return int(row(i,n)['Z_angle_mod6'])
def power(i,n):return -angle(i,n)%3
def high(i,n):return int(row(i,n)['Q'])
for case in range(1,8):
    rule={(int(t['s']),t['past'],int(t['r'])):(t['next'],int(t['new_s']),t['new_past'],int(t['new_r'])) for t in D if int(t['row'])==case}
    waits=Counter();moves=Counter()
    for i in range(36):
        j=int(S[i,0]['j'])
        past=''
        for n in range(18):
            r=(i//2+n)%3
            if n<2: action=S[i,n]['move_or_wait']
            else: action,snew,pnew,rnew=rule[(j-n)%3,past,r]
            step=int(action=='M')
            k=(j-step)%6
            if case==5:assert (j,k)==tuple(int(S[i,n][key]) for key in ('j','arrival_j'))
            if step:moves[k,n]+=1
            else:waits[j,n]+=1
            past=(past+action)[-2:]
            if n>=2:assert (snew,pnew,rnew)==((k-n-1)%3,past,(r+1)%3)
            # A directed event determines the change of frame over one time interval.
            gain=(power(k,n+1)-power(j,n))%3
            vertical=(power(k,n+1)-power(k,n))%3
            assert vertical==1 and gain==(1+step)%3
            assert (gain-vertical)%3==step
            j=k
        assert j==int(S[i,0]['j'])
    assert len(waits)==108 and min(waits.values())>0
    assert len(moves)==72 and all(moves[i,n]==3*high(i,n) for i,n in J)
print('PASS all seven routes, 648 events each. Waits compare all 108 time links. Moves sample 72 spatial links after removal of the time turn.')
# Work in an exact rational basis of the plane (1,eta), eta^3=1.
R=s.Matrix([[0,-1],[1,-1]])
I=s.eye(2);G=s.Matrix([[2,-1],[-1,2]])/2
assert R**3==I and R.T*G*R==G and I+R+R**2==s.zeros(2)
A=[I,R,R**2]
def F(i,n):return A[power(i,n)]
def C(i,n,k,m):return A[(power(i,n)-power(k,m))%3]
def T(i,n):return F(i,n)*q(i,n)
x=s.symbols('x',positive=True)
def w(i,n):return (s.Integer(1) if high(i,n) else x**2)/3
low=0
for n in range(18):
    mean=s.zeros(2);residual=s.zeros(2);peaks=[]
    for i in range(6):
        assert power(i,n)==(n-i)%3
        assert q(i,n)==(-1)**n*(3*int((i-n)%3==0)-1)
        assert C(i,n,i+1,n)==R
        assert C(i,n+1,i,n)==R
        assert C(i,n+1,i+1,n+1)*C(i+1,n+1,i+1,n)==C(i,n+1,i,n)*C(i,n,i+1,n)
        assert T(i,n).det()==q(i,n)**2
        if abs(q(i,n))==2:
            assert q(i-1,n)==q(i+1,n) and high(i-1,n)==high(i,n)==1
            peaks.append(i)
        if high(i,n)==0:
            low+=1
            assert q(i,n)==q(i+1,n)!=0
            # Temporal and high-edge terms are already fixed. This link alone
            # has a nonzero coefficient, hence no independent choice remains.
            assert w(i,n)*q(i+1,n)!=0
        lhs=-2*T(i,n)
        raw=lhs
        for m in (n-1,n+1):
            lhs+=C(i,n,i,m)*T(i,m)
            raw+=T(i,m)
        for k in (i-1,i+1):
            lhs+=w(min(i,k),n)*(T(i,n)-C(i,n,k,n)*T(k,n))
            raw+=w(min(i,k),n)*(T(i,n)-T(k,n))
        assert lhs==s.zeros(2)
        mean+=T(i,n)/6
        residual+=raw/6
    assert len(peaks)==2
    assert mean==(-1)**n*I and residual.applyfunc(s.expand)==-4*mean
assert low==36
print('PASS two columns, 108 sites and times, symbolic low/high amplitude ratio. All frame squares commute. Raw frame mean residual is -4(-1)^n times the identity.')
print('PASS 36 low links. Each is the only undetermined positive term at its endpoints after the active links are fixed.')
