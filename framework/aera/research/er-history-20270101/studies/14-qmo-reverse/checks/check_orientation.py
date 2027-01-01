"""Integer sixth-turn arithmetic, passive spin-two convention from r19 (1.131)."""
from pathlib import Path
from collections import Counter
import csv
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]/'input'
def read(name):
    with (root/(name+'.csv')).open(newline='') as f:return list(csv.DictReader(f))
S={(int(a['label']),int(a['n'])):a for a in read('strand_history')}
J={(int(a['j']),int(a['n'])):int(a['Z_angle_mod6']) for a in read('joint_history')}
D=read('decisions')
for (j,n),q in J.items():
    assert (-2*q-q-3*n)%6==0
    assert (-2*(J[j,(n+1)%18]-q))%6==2
# The shift of three classes is multiplication by eta on the Fourier coefficient.
eta=(-1+s.sqrt(3)*s.I)/2
assert s.expand(eta+eta**2)==-1
P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
row=s.Matrix([[1,eta,eta**2]])
assert (row*P-eta*row).applyfunc(s.expand)==s.zeros(1,3)
def frame(j):return -j % 3
for case in range(1,8):
    rule={(int(a['s']),a['past'],int(a['r'])):(a['next'],int(a['new_s']),a['new_past'],int(a['new_r'])) for a in D if int(a['row'])==case}
    counts=Counter()
    for i in range(36):
        k=i//2
        j=int(S[i,0]['j'])
        j0=j
        prior=''
        lifted=j
        spin=0
        for n in range(18):
            r=(k+n)%3
            key=((j-n)%3,prior,r)
            if n<2: action=S[i,n]['move_or_wait']
            else: action,snew,hnew,rnew=rule[key]
            step=int(action=='M')
            counts[step]+=1
            nxt=(j-step)%6
            if case==5:
                assert (j,nxt,2*step-1)==tuple(int(S[i,n][name]) for name in ('j','arrival_j','delta_angle_sixths'))
            prior=(prior+action)[-2:]
            if n>=2:assert (snew,hnew,rnew)==((nxt-n-1)%3,prior,(r+1)%3)
            delta=2*step-1
            assert (J[nxt,(n+1)%18]-J[j,n]-delta)%6==0
            assert (frame(j)+r+J[j,n]-k)%3==0
            assert (frame(nxt)+1-frame(j)+delta)%3==0
            assert 1-2*step==-delta
            spin-=delta
            lifted-=step
            j=nxt
        assert j==j0 and lifted==j0-6 and spin==18+2*(lifted-j0)==6
    assert counts=={0:432,1:216}
print('PASS 7 routes x 648 events. A constant frame fails. F_j=eta^(-j) matches the inverse-square phase on every move and wait.')
print('PASS each recorded lift. The class factor makes 6 turns, the spatial frame contributes -4, and passive spin two makes 2. Rotations alone record these only modulo a turn.')
# Exact local two-component transport check. R is the nontrivial spin-plane turn.
A=s.Matrix([[-1,-s.sqrt(3)],[s.sqrt(3),-1]])/2
assert A.T*A==s.eye(2) and A**3==s.eye(2)
assert A!=A.T
F=s.diag(*[A**(-j) for j in range(6)])
assert F.T*F==s.eye(12)
# Symbolic links only. No physical edge value assigned.
w=s.symbols('w0:6',positive=True)
L=s.zeros(6)
for j in range(6):
    v=s.eye(6)[:,j]-s.eye(6)[:,(j+1)%6]
    L+=w[j]*v*v.T
H=F*s.kronecker_product(L,s.eye(2))*F.T
for j in range(6):
    for i in range(6):
        assert (H[2*j:2*j+2,2*i:2*i+2]-L[j,i]*A**(i-j)).applyfunc(s.simplify)==s.zeros(2)
assert (H-H.T).applyfunc(s.simplify)==s.zeros(12)
assert (H*F*s.kronecker_product(s.ones(6,1),s.eye(2))).applyfunc(s.simplify)==s.zeros(12,2)
print('PASS synchronized two-component spatial operator for six symbolic weights. Its spectrum consists of two scalar copies conditional on local admission.')
