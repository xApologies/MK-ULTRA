from itertools import product,permutations
from pathlib import Path
import csv
import sympy as S
if not __debug__:raise RuntimeError('Enable assertions')
J=range(6)
history={(int(r['n']),int(r['j'])):r for r in csv.DictReader((Path(__file__).resolve().parents[1]/'input/joint_history.csv').open())}
Q=lambda n,j:int(history[n,j]['Q'])
# The sign of q suffices to test high/low order and delay.
def pat(e,t):return (t,t,e*t)
fits=[]
for e,t,d in product((1,-1),(-1,0,1),range(3)):
    if all(pat(e,t)[(j-n)%3]==2*Q(n+d,j)-1 for n in range(16) for j in J):
        fits.append((e,t,d))
assert fits==[(-1,1,1)]
h,k,x=S.symbols('h k x',positive=True)
assert S.simplify(((1-h)/h).subs(h,1/k)-(k-1))==0
assert S.expand((1-x)*(x**3+2*x**2-x-1)-x**3*(3/x-1/x**3-1-x))==0
assert 3*S.Rational(4,5)**2>1 and (x**3+2*x**2-x-1).subs(x,S.Rational(4,5))<0
print('PASS one delay class modulo three, endpoint flips, affinity ratio, and live-angle exclusion')
# Common mismatch cosine q>0. Compare signs after factoring it out.
sgn=[1,1,1,-1,-1,-1]
for n in range(18):
    expected=tuple(pat(-1,1)[(j-n)%3] for j in J)
    def contrasts(sign): return tuple(sign[j]*sign[(j+1)%6] for j in J)
    assert contrasts(sgn)==expected
    chains=[tuple((n+o+t)%6 for t in (1,0,-1)) for o in (0,3)]
    orders=[p for p in permutations(J) if all(p.index(a)<p.index(b)<p.index(c) for a,b,c in chains)]
    assert len(orders)==20
    ends=set()
    for p in orders:
        s=sgn[:]
        c=[int(history[n,j]['C_in_units36']) for j in J]
        for j in p:
            if (j-n)%3==2:
                assert not int(history[n,j]['sent_to_jminus1_units36'])
                continue
            assert c[j]-c[j-1]==int(history[n,j]['sent_to_jminus1_units36'])==3
            assert s[j]*s[j-1]==1
            c[j],c[j-1]=c[j-1],c[j]
            s[j]*=-1;s[j-1]*=-1
        assert c==[int(history[n,j]['C_out_units36']) for j in J]
        ends.add(tuple(s))
    assert len(ends)==1
    sgn=list(ends.pop())
assert sgn==[1,1,1,-1,-1,-1]
q=S.symbols('q',positive=True)
c=S.sqrt(1-q*q)
rot=S.Matrix([[q,-c,0],[c,q,0],[0,0,1]])
assert rot*rot.T==S.eye(3) and rot.det()==1
assert (rot*rot.T)**3==S.eye(3) and (rot.trace()-1)/2==q
print('PASS alternating frames. Every chain-preserving shuffle fits the conditional ordered transfers in every round')
# Partial-weight constraints propagate through the exact differential.
B,C,g,f,v=S.symbols('B C g f v')
A=2/x+B*x**2
rhs=(A-B*v*v-C*g*g)*v
assert S.expand(rhs.subs(v,x)-1-(1-C*x*g*g))==0
assert S.diff(rhs,g).subs(g,0)==0 and S.diff(rhs,g).subs(v,1)==-2*C*g
E=S.eye(6); D=E-E[[1,2,3,4,5,0],:]
def turn(u,n):return S.Matrix([u[(j-n)%6] for j in J])
def u(n):return turn([1,1,-1,-1,-1,1],n)
forced={(n,j) for n in range(7) for j in J if (j-n)%3 in [1,2]}
for n in range(1,6):
    for j in J:
        if (j-n)%3==1:
            assert (n-1,j) in forced and (n,j) in forced
            forced.add((n+1,j))
assert all((n,j) in forced for n in range(2,7) for j in J)
for n in J:
    W=turn([1,x**2,1]*2,n)
    L=D.T*S.diag(*W)*D/3
    constraints=D[[j for j in J if (j-n)%3!=1],:].col_join(S.ones(1,6))
    assert constraints.rank()==5 and constraints*u(n)==S.zeros(5,1)
    assert S.expand(L*u(n)-x**2*(2*u(n)-u(n-1)-u(n+1))/3)==S.zeros(6,1)
    assert abs(S.Matrix.hstack(u(n-1),u(n),u(n+1))[:3,:].det())==4
print('PASS seven-cut propagation of partial constraints and field rank proof for arbitrary 0 < x < 1')
