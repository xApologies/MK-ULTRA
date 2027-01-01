"""Recover the signed six-site wave from the D4 class inventory. No chosen rate."""
from pathlib import Path
import sympy as s
import csv
from collections import Counter
if not __debug__:raise RuntimeError('Use assertions')
root=Path(__file__).resolve().parents[1]/'input'
def read(name):
    with (root/name).open(newline='') as f:return list(csv.DictReader(f))
R={(int(r['label']),int(r['n'])):r for r in read('strand_history.csv')}
J={(int(r['n']),int(r['j'])):r for r in read('joint_history.csv')}
D=read('decisions.csv')
P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
B=s.eye(3)-s.ones(3,3)/3
N=s.Matrix([[2,2,1],[3,2,3],[1,2,2]])
c=s.Matrix([1,1,-2]);f=s.Matrix([0,1,-1])
assert N*c==s.Matrix([2,-1,-1]) and N*s.Matrix([1,-1,0])==f
assert N*B==B*N*B and B*N.T*N*B==B
assert N*P*B==P.T*N*B
vals=list(range(36))
phase=[(s.cos(i*s.pi/3),s.sin(i*s.pi/3)) for i in range(6)]
# Units in the cyclotomic calculation are powers of a sixth root of unity.
for case in range(1,8):
    F={(int(r['s']),r['past'],int(r['r'])):(r['next'],int(r['new_s']),r['new_past'],int(r['new_r'])) for r in D if int(r['row'])==case}
    states=[]
    for i in vals:
        j=int(R[i,1]['arrival_j'])
        states.append((j,(j-2)%3,R[i,0]['move_or_wait']+R[i,1]['move_or_wait'],(i//2+2)%3))
    initial=states
    for t in range(2,20):
        n=t%18;cnt=Counter((j,r) for j,b,h,r in states)
        assert all(b==(j-n)%3 for j,b,h,r in states)
        assert all(F[b,h,r][3]==(r+1)%3 for j,b,h,r in states)
        assert all(cnt[j,r]==N[(j-n)%3,r] for j in range(6) for r in range(3))
        X=P**n*N
        assert X*P**n*B==N*B
        for j in range(6):
            assert sum(cnt[j,r]for r in range(3))==int(J[n,j]['C_in_units36'])
            assert (-1)**n*sum(cnt[j,r]*c[r]for r in range(3))==int(J[n,j]['H_over_h'])
            for axis in range(2):
                val=sum(cnt[j,r]*phase[(2*r+2+3+3*n)%6][axis]for r in range(3))
                assert val==phase[int(J[n,j]['Z_angle_mod6'])][axis]
        states=[((j-int(F[b,h,r][0]=='M'))%6,*F[b,h,r][1:])for j,b,h,r in states]
    assert states==initial
print('PASS all seven routes and all 108 site records each. Occupancy recovers both H/h and Z exactly with fixed class orientation and update parity.')
print('PASS the contrast map is isometric in the opposite-site quotient. Co-advancing the coefficients instead cancels the spatial motion.')
x=s.symbols('x',real=True)
G=s.eye(3)-P.T
L=G.T*s.diag(1,x*x,1)*G/3
for a in range(3):
    C=P**a*N*B
    assert (C.T*C-B).applyfunc(s.simplify)==s.zeros(3)
    assert ((P**a*L*P**(-a)-s.eye(3))*C*s.Matrix([1,-1,0])+2*(1-x**2)*P**a*f/3).applyfunc(s.simplify)==s.zeros(3,1)
print('PASS the orthogonal contrast misses the moving wave equation by 2(1-x^2)/3 in relative magnitude.')
