"""Exact event inventory, order-two quadrature and receiver checks."""
import csv
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parents[1]/'input'
def read(name):
    with (root/(name+'.csv')).open(newline='') as stream:
        return list(csv.DictReader(stream))
J={(int(a['j']),int(a['n'])):a for a in read('joint_history')}
L={(int(a['label']),int(a['n'])):a for a in read('strand_history')}
rules=read('decisions')
assert (len(J),len(L),len(rules))==(108,648,126)
N=((2,2,1),(3,2,3),(1,2,2))
def phase(j,n):return int(J[j%6,n%18]['Z_angle_mod6'])
def counts(counter):return tuple(counter[r] for r in range(3))
# The blocked source residue is 2. Class continuity then fixes both preceding sites.
M={2:(0,0,0)}
for p in (1,0):
    M[p]=tuple(N[p][r]+M[p+1][r]-N[(p-1)%3][(r+1)%3] for r in range(3))
assert M[0]==M[1]==(1,1,1)
for p,r in product(range(3),repeat=2):
    assert N[(p-1)%3][(r+1)%3]==N[p][r]-M[p][r]+M[(p+1)%3][r]
for route in range(1,8):
    rule={(int(a['s']),a['past'],int(a['r'])):(a['next'],int(a['new_s']),a['new_past'],int(a['new_r']))
          for a in rules if int(a['row'])==route}
    assert len(rule)==18
    occ=defaultdict(Counter);sent=defaultdict(Counter);received=defaultdict(Counter)
    crossed=defaultdict(list)
    for i in range(36):
        j0=j=int(L[i,0]['j']);h=''
        for n in range(18):
            p=(j-n)%3;r=(i//2+n)%3
            if n<2:act=L[i,n]['move_or_wait']
            else:act,pnew,hnew,rnew=rule[p,h,r]
            m=int(act=='M');k=(j-m)%6;h=(h+act)[-2:];rr=(r+1)%3
            if n>=2:assert (pnew,hnew,rnew)==((k-n-1)%3,h,rr)
            if route==5:assert (j,act,k)==(int(L[i,n]['j']),L[i,n]['move_or_wait'],int(L[i,n]['arrival_j']))
            # Doubled class direction omega^(r-j) changes by omega for waits
            # and by omega^2 for moves, matching the passive recorded frame.
            assert (r-j+phase(j,n)-i//2)%3==0
            assert ((rr-k)-(r-j)+phase(k,n+1)-phase(j,n))%3==0
            occ[j,n][r]+=1
            if m:
                sent[j,n][r]+=1;received[k,n][rr]+=1
                crossed[j,n].append((i,r,rr))
            j=k
        assert j==j0
    assert len(crossed)==72
    if route==5:assert crossed[2,2]==[(12,2,0),(22,1,2),(32,0,1)]
    for j,n in J:
        p=(j-n)%3;k=(j-1)%6
        assert counts(occ[j,n])==N[p] and counts(sent[j,n])==M[p]
        assert counts(received[k,n])==tuple(M[p][(r-1)%3] for r in range(3))
        edge=J[k,n];active=int(edge['Q'])
        assert active==int(p!=2) and 3*active==sum(sent[j,n].values())
        assert sum(sent[j,n].values())==int(J[j,n]['sent_to_jminus1_units36'])
        assert int(edge['gap_over_h'])**2==9*active
        assert phase(j,n)%3==p
    assert sum(sum(a.values()) for a in sent.values())==216
    for n in range(18):
        assert Counter(phase(j,n)%3 for j in range(6))==Counter({0:2,1:2,2:2})
        assert Counter(phase(j,n)%3 for j in range(6) if (j,n) in crossed)==Counter({0:2,1:2})
    for j in range(6):
        assert Counter(phase(j,n)%3 for n in range(18) if (j,n) in crossed)==Counter({0:6,1:6})
print('PASS 7 routes x 648 decisions. Per route 72 balanced transfers, 36 nonmoving link times, 216 moved shares. Site phase alone samples only two of three directions on the moving links.')
omega=(-1+S.I*S.sqrt(3))/2
w=[1,omega,S.expand(omega**2)]
def check(expr):
    vals=list(expr) if isinstance(expr,S.MatrixBase) else [expr]
    for v in vals:assert S.simplify(S.expand_complex(v))==0,v
# Unit mean-square basis in the comparison profile.
P=S.Matrix([[1,S.sqrt(2)*S.re(v),S.sqrt(2)*S.im(v)] for v in w])
check(P.T*P-3*S.eye(3))
weights=S.symbols('p0:3',real=True)
G=P.T*S.diag(*weights)*P
assert S.linsolve([G[0,0]-1,G[0,1],G[0,2]],weights)=={(S.Rational(1,3),)*3}
for k in range(3):
    C=S.Matrix([P[(r+k)%3,:] for r in range(3)])
    check(C.T*C-3*S.eye(3))
for m in range(7):check(sum(v**m for v in w)-3*int(m%3==0))
s,x,y=S.symbols('s x y',real=True)
u=x+S.I*y
a=s*S.ones(3,1)+S.Matrix([u*w[-j]+S.conjugate(u)*w[j] for j in range(3)])
check(a-P*S.Matrix([s,S.sqrt(2)*x,S.sqrt(2)*y]))
E=a.applyfunc(lambda v:S.expand(v**2))
m0=sum(E)/3
m1=S.expand(sum(w[j]*E[j] for j in range(3))/3)
check(m0-s**2-2*(x**2+y**2))
check(m1-2*s*u-S.conjugate(u)**2)
check(sum(w[(j+1)%3]*E[j] for j in range(3))/3-omega*m1)
jac=S.Matrix(m1.as_real_imag()).jacobian([x,y])
check(jac.det()-4*(s**2-x**2-y**2))
check(E.jacobian([s,x,y]).det()**2-2**6*3**3*4*S.prod(E))
print('PASS exact equal weights, gap Parseval identity, indexed squared packet, cyclic reindexing and both Jacobian determinants.')
solutions=set()
for signs in product([-1,1],repeat=3):
    coeff=(P.T*S.Matrix(signs)/3).applyfunc(S.simplify)
    check(P*coeff-S.Matrix(signs))
    if len(set(signs))==2:
        check(coeff[0]**2-S.Rational(1,9))
        check(coeff[1]**2+coeff[2]**2-S.Rational(8,9))
    else:check(coeff[1]**2+coeff[2]**2)
    solutions.add(tuple(coeff))
assert len(solutions)==8
print('PASS three separate fixed-bridge gap constraints admit eight sign choices, six with nonzero angular coefficients.')
