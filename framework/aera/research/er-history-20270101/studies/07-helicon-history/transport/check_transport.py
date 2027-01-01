"""Exact phase lift and two decompositions of the same six-site D2 flow."""
from collections import Counter
from itertools import product
import sympy as s

# The time and space phases are tau and tau**2. Exponent arithmetic is mod 6.
tau = (1-s.sqrt(3)*s.I)/2
def zero(x):
    assert s.simplify(s.expand_complex(x))==0, x

def H(j,n):
    return (-1)**(n%2)*(2,-1,-1)[(j-n)%3]
for j,n in product(range(6),repeat=2):
    a,b=H(j,n),H(j,n+1)
    assert H(j,n+2)==b-a
    assert H(j+3,n)==a
    Z=(a+s.I*(2*b-a)/s.sqrt(3))/2
    zero(Z-tau**((2*j+n)%6))
    zero(Z*s.conjugate(Z)-1)
print('PASS normalized phase from two real samples, half-turn, step phase and fixed six-update period')

u,v=s.symbols('u v',real=True)
def norm2(z):
    return s.expand_complex(z*s.conjugate(z)).expand()
space=(1-u)+u*tau**2
time=(1-v)+v*tau
zero(norm2(space)-(s.Rational(1,4)+3*(u-s.Rational(1,2))**2))
zero(norm2(time)-(s.Rational(3,4)+(v-s.Rational(1,2))**2))
zero(space*time-((1-u)*(1-v)+u*(1-v)*tau**2+(1-u)*v*tau+u*v*tau**3))
zero(s.im(space*time).subs(v,u)+s.sqrt(3)*u*(1-u))
# Motion uses the reverse diagonal starting at the right (high-index) site.
zero(((u+(1-u)*tau**2)*time.subs(v,u))/tau**2-
    ((1-u)**2+u**2/tau+u*(1-u)*(tau+1/tau**2)))
zero(tau+1/tau**2)
half=s.sqrt(3)/2-s.I/2
zero(half**2-tau)
for ex,sign in [(12,1),(6,-1),(18,-1),(-6,-1),(0,1)]:
    zero(tau**ex-1)
    zero(half**ex-sign)
print('PASS nonvanishing bilinear interpolation, reverse-diagonal angle, SO(3) and double-cover endpoint signs')

# Each unit of count is h^2/4. Indices indicate departure site and update.
word='MMWMWMWWMWWWWMWWWW'
def path(w,j):
    start=j
    states=[]
    for n,action in enumerate(w):
        k=(j-n)%3
        assert action=='W' or k!=2
        states.append((j,n%6,k,action))
        j=(j-int(action=='M'))%6
    assert j==start and len(w)%6==0
    m,t=w.count('M')//6,len(w)//6
    z=2*m-t
    assert 2*z==-sum(k==0 and act=='W' for _,_,k,act in states)
    return states,z

base,degree=path(word,0)
assert degree==-1 and len(set((j,n) for j,n,_,_ in base))==18
assert ''.join(str(k) for _,_,k,_ in base)=='012121210102101021'
assert Counter((k,act) for _,_,k,act in base)=={(0,'M'):3,(1,'M'):3,(0,'W'):2,(1,'W'):5,(2,'W'):5}

def verify(packets):
    assert len(packets)==36
    flow=Counter()
    for w,j,expected_degree in packets:
        st,z=path(w,j)
        assert z==expected_degree
        # Common replay length 36. Verify every update.
        for n in range(36):
            i,_,k,a=st[n%len(st)]
            assert k==(i-n)%3
            flow[i,n,a]+=1
    for j,n in product(range(6),range(36)):
        k=(j-n)%3
        assert flow[j,n,'M']==(3,3,0)[k]
        assert flow[j,n,'W']==(2,5,5)[k]
        assert flow[j,n,'M']+flow[j,n,'W']==(5,8,5)[k]
        assert flow[(j+1)%6,n,'M']+flow[j,n,'W']==(5,5,8)[k]
    return flow
allmoving=[]
for r,(_,_,k,_) in enumerate(base):
    for j in (k,k+3):
        allmoving.append((word[r:]+word[:r],j,-1))
mixed=[]
for j in range(6):
    mixed += [('W'*6,j,-1)]*2
    # At k=0, moves lead to k=1 and a wait brings k back to 0.
    # At k=1 the two outgoing packets split between 0 and 2.
    if j%3 in (0,1):mixed += [('MW'*6,j,0)]*3
    if j%3 in (1,2):mixed += [('WM'*6,j,0)]*3
assert verify(mixed)==verify(allmoving)
print('PASS two inequivalent path lifts with exactly the same storage, motion and dwell on every event')
# Principal angle of the phase-frame rotation. All choices of historical signs.
zero(s.re(tau**2)+s.Rational(1,2))
for n in range(6):
    matched=[]
    for chi in product((1,-1),repeat=6):
        A=tuple(s.Rational(1,2)-s.Rational(1,4)*chi[j]*chi[(j+1)%6] for j in range(6))
        if all(A[j]==s.Rational(1 if (j-n)%3==1 else 3,4) for j in range(6)):
            matched.append(chi)
    assert len(matched)==2
    assert set(matched)=={tuple(sgn*(1,-1,-1)[(j-n)%3] for j in range(6)) for sgn in (1,-1)}
x=s.Symbol('x',positive=True)
P=x**3+2*x**2-x-1
zero(P.diff(x).subs(x,(s.sqrt(7)-2)/3))
zero(P-(x**2*(x+2)-(1+x)))
xc=s.sqrt(s.Rational(1,3))
zero(P.subs(x,xc)+(1+2*xc)/3)
assert P.subs(x,xc)<0
print('PASS all 64 historical sign choices on all six slices and incompatible amplitude and stability requirements')
