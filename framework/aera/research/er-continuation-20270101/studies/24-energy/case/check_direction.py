"""Exact finite-record checks. Use only recorded neighbors for two-sided tests."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import csv,sys,hashlib,io
import sympy as S
if not __debug__:raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parent
f=root.parent/'input'/'joint_history.csv'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
R={(int(z["n"]),int(z["j"])):z for z in csv.DictReader(f.read_text().splitlines())}
assert len(R)==108
x,y,C=S.symbols('x y C',positive=True)
A=2/x+y*x*x
c=(A-y-1-x)/9
def zero(z):assert S.factor(z)==0,z
def h(n,i):return int(R[n,i%6]['H_over_h'])
def gap(n,i):return h(n,i)-h(n,i+1)
def amp(n,i):return S.Integer(1) if R[n,i]['Q']=='1' else x
def velocity(n,i):return Q(h(n+1,i)-h(n-1,i),2)
out=io.StringIO()
w=csv.writer(out,lineterminator='\n')
w.writerow(['cut','bond','phase','previous_R','present_R','next_R','gap_previous','gap_current','graph_work','interaction_work_over_M','sin_double_phase_over_sqrt3_half','signed_current_over_h_squared'])
count=Counter()
for n in range(1,17):
    tally=0
    for i in range(6):
        l,g=gap(n-1,i),gap(n,i)
        assert g==int(R[n,i]['gap_over_h']) and g*g-g*l+l*l==9
        p,r,t=(amp(k,i) for k in (n-1,n,n+1))
        f=(2-A+y*r*r+c*g*g)*r
        v=r-p-f/2
        zero(r-f/2+v-t);zero(v-(t-p)/2)
        G=(r*r-p*p)*l*g/6
        P=-r*g*g*v/3
        J=r*r*g*(velocity(n,i)+velocity(n,i+1))/6
        zero(G);zero(J-Q(int(R[n,i]['F_to_jplus1_units36']),4))
        si=Q(g*(g-2*l),9)
        sign=int(-si)
        zero(P-S.Rational(3,2)*(1-x)*sign)
        phase=['first strong','weak','second strong'][(i-n)%3]
        count[phase]+=1
        assert sign=={'first strong':-1,'weak':0,'second strong':1}[phase]
        assert (sign>0)==(t==x)
        if r==1:
            zero(J+S.Rational(3,4))
            zero((r-p)*(t-r))
        w.writerow([n,i,phase,p,r,t,l,g,0,sign,si,J])
        tally+=sign
    assert tally==0
assert set(count.values())=={32}
path=root/'visits.csv'
if sys.argv[1:]==['--record'] and not path.exists():path.write_text(out.getvalue())
assert path.read_text()==out.getvalue()
print("PASS 96 interior cut-edge readings. Counts",dict(count))
print("PASS zero graph work, opposite strong interaction work, actual currents, past-only phase tag and next label")
b,m,I,u,h2,e,a=S.symbols('b m I u h2 epsilon a',positive=True)
zero((b+e)**2-(b-e)**2-4*b*e)
zero((a*x*x-a)/(3*h2*(1-x))+a*(1+x)/(3*h2))
# At a weak amplitude x the predecessor and successor are 1+epsilon and 1-epsilon.
zero((A-y*x*x)*x-(1+e)-(1-e))
zero((x-(1+e))*(1-e-x)-(x-(1-e))*(1+e-x))
X,Y,Z,phi=S.symbols('X Y Z phi',real=True)
load=lambda t:X*S.cos(t)**2+Y*S.sin(t)**2+2*Z*S.cos(t)*S.sin(t)
zero(S.expand_trig(load(phi)-load(-phi)-2*Z*S.sin(2*phi)))
zero(load(S.pi/6)-load(-S.pi/6)-S.sqrt(3)*Z)
print("PASS signed ambiguity at fixed storage, native proposal secant and reflected load contrast")

