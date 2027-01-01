"""Exact historical-pair and live-phase tests. No choice of physical coupling."""
from pathlib import Path
from itertools import permutations, product
from fractions import Fraction as F
import csv
import sympy as S

root = Path(__file__).resolve().parents[1]
def read(p):
    with (root/'source'/p).open() as f:
        return list(csv.DictReader(f))
record = {(int(r['n']),int(r['j'])):r for r in read('joint_history.csv')}
labels = {(int(r['n']),int(r['label'])):r for r in read('strand_history.csv')}
assert len(record)==108 and len(labels)==648
J = range(6)
def counts(n, col):
    return [int(record[n,j][col]) for j in J]

x,y,k=S.symbols('x y k',real=True)
assert S.expand(x*x+y*y-(x-k*(x-y))**2-(y+k*(x-y))**2 - 2*k*(1-k)*(x-y)**2)==0
d=S.symbols('d', nonzero=True)
assert S.solve(S.Eq(k*d,d),k)==[1]
# Equality in the first-firing bound. The two root identities follow by
# multiplying out over a third-turn phase, using 1+xi+xi^2=0.
assert S.expand((x-k*(x-y))-((1-k)*x+k*y))==0
xi=(-1+S.I*S.sqrt(3))/2
assert S.simplify(1+xi+xi**2)==0 and S.simplify(xi**3)==1
for offset in range(3):
    triple=[S.simplify(2-2*S.re(S.expand_complex(xi**(i+1+offset)))) for i in range(3)]
    assert sorted(triple)==[0,3,3]
    assert sum(bool(t>0) and triple[(i+1)%3]==0 for i,t in enumerate(triple))==1
# Test the fixed-angle sign products as formal multiples of q.
for e in (1,-1):
    p=[1,e,e]
    u=[e,1,1]
    assert all(p[i]*p[i-1]*u[i]==u[(i-1)%3] for i in range(3))
    assert u[1]==e*u[0]==1
print('PASS pair norm deficit, required gain 1, fixed-angle parity recurrence')

for n in range(18):
    stock=counts(n,'C_in_units36')
    target=counts(n,'C_out_units36')
    out=counts(n,'sent_to_jminus1_units36')
    edges=[j for j in J if out[j]>0]
    assert len(edges)==4
    accepted=[]
    for order in permutations(edges):
        c=stock[:]
        for j in order:
            if c[j]-c[j-1]!=out[j]:break
            c[j],c[j-1]=c[j-1],c[j]
        else:
            assert c==target
            accepted.append(order)
    assert len(accepted)==6
    for j in edges:
        if stock[j]==5:
            assert all(order.index((j+1)%6)<order.index(j) for order in accepted)
            assert target[j-1]==8
    if n==2: assert all(order.index(3)<order.index(2) for order in accepted)
print('PASS 6 of 24 transfer orders per round, X32 precedes X21 at depth 2')

# On the live-frame test, a sender has not yet rotated. The receiver may have.
# Use twice the cosine to avoid rounding. At every executed event it is +/-1.
cos2 = (2,1,-1,-2,-1,1)
for e in (1,-1):
    for q2 in (-1,1):  # 2q forced by an initial first transfer in a chain
        affinity=(2+q2)*F(1,4)
        coupling=1/affinity
        assert coupling in (F(4),F(4,3)) and coupling*affinity==1
        # A sign vector predicts the entire sequence of boundary
        # vectors through one period. Test all initial vectors, with no fit.
        compatible=[]
        for init in product((-1,1),repeat=6):
            chi=list(init)
            for n in range(3):
                # Every first transfer must see q. Its relay has not yet fired.
                if any(-chi[j]*chi[j-1]!=q2 for j in J if (j-n)%3==1):break
                chi=[s*(1 if (j-n)%3==0 else e) for j,s in enumerate(chi)]
            else:
                compatible.append(init)
                assert tuple(chi)==init
                assert all(-init[j]*init[j-1]==q2*(e if j%3==0 else 1) for j in J)
        assert len(compatible)==2 and all(a==-b for a,b in zip(*compatible))
        chi0=list(compatible[0])
        for n in range(18):
            stock=counts(n,'C_in_units36')
            target=counts(n,'C_out_units36')
            out=counts(n,'sent_to_jminus1_units36')
            phase=counts(n,'Z_angle_mod6')
            nextchi=[s*(1 if (j-n)%3==0 else e) for j,s in enumerate(chi0)]
            matches=0
            for order in permutations(J):
                chi=chi0[:]
                c=stock[:]
                z=phase[:]
                for j in order:
                    if out[j]:
                        if c[j]-c[j-1]!=3:break
                        rel=cos2[(z[j]-z[j-1])%6]
                        if chi[j]*chi[j-1]*rel!=q2:break
                        c[j],c[j-1]=c[j-1],c[j]
                        chi[j]*=e
                        chi[j-1]*=e
                    z[j]=(z[j]-1)%6
                else:
                    assert c==target and chi==nextchi
                    assert z==counts((n+1)%18,'Z_angle_mod6')
                    assert all(order.index(j)<order.index((j-1)%6) for j in J if out[j])
                    matches+=1
            assert matches==20
            chi0=nextchi
        assert tuple(chi0)==compatible[0]
print('PASS 64 initial sign vectors per branch and 20 of 720 live-phase orders in all 18 rounds')

# Counterexample to identifying the linear value operator with tracked labels.
positions=[int(labels[0,i]['j']) for i in range(36)]
start=positions[:]
for n in range(18):
    assert [sum(x%6==j for x in positions) for j in J]==counts(n,'C_in_units36')
    edges=[j for j in J if (j-n)%3==1]
    for j in edges:
        for sender in (j,(j-1)%6):
            recipient=(sender-1)%6
            assert sum(x%6==sender for x in positions)==8
            assert sum(x%6==recipient for x in positions)==5
            positions=[x-1 if x%6==sender else x+1 if x%6==recipient else x for x in positions]
    assert [sum(x%6==j for x in positions) for j in J]==counts(n,'C_out_units36')
w=[(x-y)//6 for x,y in zip(positions,start)]
assert all((x-y)%6==0 for x,y in zip(positions,start))
assert w.count(-6)==16 and w.count(3)==20 and sum(w)==-36
phase=[-2*z-3 for z in w]
assert phase.count(9)==16 and phase.count(-9)==20 and sum(phase)==-36
assert all(int(labels[17,i]['accumulated_site_steps'])==-6 for i in range(36))
print('PASS same net ledger, different label turns under K: 16 x (-6) and 20 x (+3)')
