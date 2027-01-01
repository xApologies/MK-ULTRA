"""Conditional angular action, switch work, and pre-square pairing."""
from csv import DictReader
from pathlib import Path
from itertools import permutations,combinations
from collections import Counter
import sympy as S
if not __debug__: raise RuntimeError("Enable assertions")
def ok(x): assert S.expand(x)==0,x
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open() as stream:
    J={(int(x['j']),int(x['n'])):x for x in DictReader(stream)}
def data(j,n,col): return S.Integer(J[j%6,n%18][col])
def q(j,n):return data(j,n,'H_over_h')
def dh(j,n):return q(j,n)-q(j+1,n)
def en(j,n):return data(j,n,'C_in_units36')/4
def flux(j,n):return data(j,n,'F_to_jplus1_units36')/4
s,a,b,g,r,c=S.symbols('s a b gamma r c',real=True)
v=S.Matrix([a,b]); C=S.Matrix([[2,0],[-1,S.sqrt(3)],[-1,-S.sqrt(3)]])/S.sqrt(2)
f=s*S.ones(3,1)+C*v
m=s**2+a**2+b**2
ok(f.dot(f)/3-m)
for j,n in J:
    assert dh(j,n)**2==12*abs(flux(j,n))==12*abs(en(j,n-1)-en(j+1,n-1))
    for t in range(3):
        e=f[t]**2/3
        ok(4*en(j,n)*e-(S.Rational(5,3)+int((j-n)%3==1))*f[t]**2)
        ok(-4*flux(j,n)*e-data(j,n,'Q')*f[t]**2)
    gap=dh(j,n)*f
    potential=c**2*r**2*gap.dot(gap)/6
    ok(S.diff(potential,r)-c**2*r*dh(j,n)**2*m)
print('PASS 108 link times. Angular currents, delayed gradients, stocks and the single D1 force')
P0=S.ones(3)/3; M=(P0+g*(S.eye(3)-P0))/3
ok((f.T*M*f)[0]-s*s-g*v.dot(v))
assert S.solve(M[0,1],g)==[1]
gen=S.symbols("m0:6")
x,y,z,u,w,l=gen
A=S.Matrix([[x,y,z],[y,u,w],[z,w,l]])
rot=S.eye(3)[[1,2,0],:]
assert S.linsolve([*(rot.T*A*rot-A),sum(A)-1],gen)=={(l,S.Rational(1,6)-l/2,S.Rational(1,6)-l/2,l,S.Rational(1,6)-l/2,l)}
print('PASS symmetry and scalar calibration leave one undetermined norm. Additivity fixes it')
D=[]
for indices in permutations(range(3)):
    P=S.eye(3)[list(indices),:]
    U=C.T*P*C/3; D.append(U)
    assert P*C==C*U and U.T*U==S.eye(2)
    defect=v-U*v
    gap=x*f-y*P*f
    ok(gap.dot(gap)/3-(x-y)**2*m-x*y*defect.dot(defect))
counts=Counter()
for n in range(1,7):
    for group in combinations(D,n):
        counts[2-S.Matrix.vstack(*(T-group[0] for T in group)).rank()]+=1
assert counts=={2:6,1:9,0:48}
print('PASS all six endpoint pairings and all 63 correspondence sets. Relative dimensions 2/1/0 with counts 6/9/48')
