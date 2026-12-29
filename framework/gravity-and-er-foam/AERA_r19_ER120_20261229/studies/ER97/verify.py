"""ER97. Run with python -B verify.py from this directory. No data downloaded."""
from pathlib import Path
import sys,subprocess
from itertools import product
from collections import deque,Counter
import sympy as s
import forecast as f
from forecast import x,y
def check(ok,name):
    if not ok: raise AssertionError(name)
    print('PASS  ',name)

# Part 1. General symbolic checks. All weights and coefficients remain variables.
g,a,b,c,d,e,k = s.symbols('g a b c d e k', nonzero=True)
r1,r2,r3,r4,r5=[v*x+w*y for v,w in zip(s.symbols('u1:6'),s.symbols('v1:6'))]
E=lambda u,v,w:2*g*w*u*v
for j,w,t in [(r4,c,e),(r5,d,k)]:
    P=s.cancel(t*b/(a*w)*E(r1,r2,a)*E(r3,j,w)/E(r2,r3,b))
    check(s.expand(P-E(r1,j,t))==0,'four-edge formula with arbitrary weights and linear readings')
    mixed=s.expand((P.subs({x:1,y:1})-P.subs({x:1,y:-1}))/4)
    check(s.expand(mixed-P.expand().coeff(x,1).coeff(y,1)/2)==0,'polarization and both orderings')
R=s.Matrix([[a,b],[c,d]])
u=s.Matrix([x,y])
Q=s.Matrix([[e,g],[g,k]])
check(s.expand(((R*u).T*Q*(R*u)-u.T*(R.T*Q*R)*u)[0])==0,'change of return coordinates')
h1,h2,h3,h4=s.symbols('h1:5',positive=True)
check(s.cancel(e/(h1*h4)*b/(h2*h3)/(a/(h1*h2)*c/(h3*h4))-e*b/(a*c))==0,
      'vertex rescalings leave the weight ratio invariant')
# Two arbitrary port-response matrices and arbitrary diagonal bridge resistances.
T=s.Matrix([[-1,-1],[1,0],[0,1]])
def symmetric(prefix):
    p=s.symbols(prefix+'0:6')
    return s.Matrix([[p[0],p[1],p[2]],[p[1],p[3],p[4]],[p[2],p[4],p[5]]])
R0=symmetric('A')+symmetric('B')+s.diag(*s.symbols('r:3'))
P0=R0*T+s.ones(3,1)*s.Matrix([[x,y]])
check(T.T*P0==T.T*R0*T and (T.T*P0).is_symmetric(),'work matrix and common drive shift')
subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('component_checks.py'))],check=True)

# Part 2. Replay only the ER96 example. Its unit weights are NOT defaults.
bead=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
edges=bead+[(i+12,j+12) for i,j in bead]+[(0,12),(2,14),(4,16)]
N=[[] for _ in range(24)]
for i,j in edges: N[i].append(j);N[j].append(i)
D=s.zeros(12)
for i,j in bead:
    D[i,i]+=1;D[j,j]+=1;D[i,j]-=1;D[j,i]-=1
I=s.zeros(12,2)
for j in range(2): I[0,j]=-1;I[2+2*j,j]=1
H=s.zeros(1,2).col_join(D[1:,1:].inv()*I[1:,:])
check(D*H==I and len({tuple(H.row(i)) for i in range(12)})==12,
      'distinct two-mark responses on a bead')
Z=s.Matrix([2,1])
t,q=s.symbols('t q',real=True)
z=H*Z
U=(z+(q+t)*s.ones(12,1)).col_join(-z+(q-t)*s.ones(12,1))
A=s.expand(sum(2*U[i]*U[j] for i,j in edges))
L=2*U[1]*U[15]
beta=s.Rational(10,33)
h=beta*U[1]
K,J,D0,N0=A.subs({q:0,t:0}),A.coeff(t,1)/2,A.coeff(t,2),A.coeff(q,2)
m=K-J**2/D0; delta=z[1]-J/D0; S=1/D0+1/N0
check(s.expand(A-(m+D0*(t+J/D0)**2+N0*q*q))==0 and m==s.Rational(402220,29403),
      'positive completed square for closed A per gain')
r=s.symbols('r',real=True)
X=t+J/D0
check(s.expand(r*(r*A-U[1])-(m*r*r-delta*r-S/4+D0*(r*X-1/(2*D0))**2
                    +N0*(r*q-1/(2*N0))**2))==0,'sharp ratio inequality by sum of squares')
for sign in [-1,1]:
    R=(delta+sign*s.sqrt(delta**2+m*S))/(2*m)
    arg={q:1/(2*N0*R),t:1/(2*D0*R)-J/D0}
    check(s.simplify((h-R*beta*A).subs(arg))==0,'attainment of exact bound '+str(s.factor(R*beta)))
cases=[]
for i in range(3):
    shift=-(T*Z)[i]/2-z[2*i]
    cases.append(tuple(s.cancel(p.subs({q:0,t:shift})) for p in (shift,A,L,h,h/A)))
check([c[-1] for c in cases]==[s.Rational(1830,1129483),-s.Rational(375,123613),-s.Rational(218,49879)],
      'three earlier passive-drive cases, different complete driving records')
print('Unit replay only. Rows of (t,A/gain,L/gain,h/gain,h/A):',cases)
# Exercise the closed-only forecast, compare afterwards with direct algebra.
V=H+s.ones(12,2)/2
V=V.col_join(-V)
linear=V*s.Matrix([x,y])
def block(i,j):
    return list(map(str,f.unpack(2*linear[i]*linear[j])))
data={k:block(*map(int,k.split('-'))) for k in ('1-2','2-14','14-15','14-13')}
data.update(rho_X='1',rho_Y='1',closed_ER=list(map(str,f.unpack(sum(2*linear[i]*linear[j] for i,j in edges)))))
out=f.predict(data)
check(out['P_X']==block(1,15) and out['P_Y']==block(1,13) and
      [out[k] for k in ('A','L','h')]==list(map(str,cases[0][1:4])),'ER96 four-block replay')
import json
check(data==json.loads(Path(__file__).with_name('ER96_example.json').read_text()),'exact example input')
# Rejection checks derived by corrupting earlier data, not new realizations.
err=0
for key,val in [('2-14',[0,0,0]),('2-14',[1,0,1]),('rho_Y',0),('rho_X',-1),
                ('rho_X',0.5),('14-15',[1,0,1]),('1-2',[1,2])]:
    try: f.predict(dict(data,**{key:val}))
    except ValueError: err+=1
check(err==7,'seven malformed or incompatible inputs rejected')

# Full-edge fallback. Polynomial coefficients stored in ascending powers of y.
def mul(u,v):
    out=[0]*(len(u)+len(v)-1)
    for i,a0 in enumerate(u):
        for j,b0 in enumerate(v):out[i+j]+=a0*b0
    return out
def odd(start,stop,present):
    todo=deque([(start,0,[start])])
    seen={(start,0)}
    while todo:
        i,b0,path=todo.popleft()
        if (i,b0)==(stop,1):return path
        for j in N[i]:
            if j in present and (j,b0^1) not in seen:
                seen.add((j,b0^1));todo.append((j,b0^1,path+[j]))
    raise AssertionError('no odd walk')
pairs=[list(map(int,33*H.row(i))) for i in range(12)]
# No zero uses a shift from a previously reproduced passive case (half).
def shifted(j,sgn):
    return [[sgn*(2*v+33 if j is None else 2*(v-pairs[j][k])) for k,v in enumerate(pair)] for pair in pairs]
counts=Counter()
for ia,ib,sign in product([None,*range(12)],[None,*range(12)],(-1,1)):
    rows=shifted(ia,1)+shifted(ib,-1)
    def form(i,j):return [sign*2*z for z in mul(rows[i],rows[j])]
    live=set(i for u,v in edges if any(form(u,v)) for i in (u,v))
    if live!={i for i,row in enumerate(rows) if any(row)}:raise AssertionError('hidden site')
    for endpoint in [13,15]:
        if 1 not in live or endpoint not in live:
            if any(form(1,endpoint)):raise AssertionError('expected zero')
            counts[0]+=1;continue
        path=odd(1,endpoint,live);num,den=[1],[1]
        for j,(u,v) in enumerate(zip(path,path[1:])):
            if j%2:den=mul(den,form(u,v))
            else:num=mul(num,form(u,v))
        if not any(den) or num!=mul(den,form(1,endpoint)):raise AssertionError('walk mismatch')
        counts[len(path)-1]+=1
check(sum(counts.values())==676,'all 169 possible zero patterns, both gain signs and both endpoints')
print('Counts by walk length (0 means forced zero):',dict(sorted(counts.items())))
print('No imposed physical coefficient, native event or physical metric value.')
