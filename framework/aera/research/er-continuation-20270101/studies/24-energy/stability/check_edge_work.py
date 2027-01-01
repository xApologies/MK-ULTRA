"""Algebraic checks only. No physical parameter point is selected."""
import sympy as s
if not __debug__:
    raise RuntimeError('Enable assertions')
def zero(expr):
    assert s.cancel(s.expand(expr)) == 0, expr

# Edge contribution to wave balance at i, where g=X_i-X_j
K,K0,g,g0,vi,vj,B=s.symbols('K K0 g g0 vi vj B')
W=(K-K0)*g0*g/2
J=K*g*(vi+vj)/2
g1=g0+2*(vi-vj)
dEi=-K*g*vi+(K*g*g1-K0*g0*g)/4
dEj= K*g*vj+(K*g*g1-K0*g0*g)/4
B1=B-W
zero(dEi+J-W/2)
zero(dEj-J-W/2)
zero(dEi+dEj-W)
zero(dEi+(B1-B)/2+J)
zero(dEj+(B1-B)/2-J)
zero(W.subs({g:-g,g0:-g0},simultaneous=True)-W)
zero(W.subs({K:K0,K0:K,g:g0,g0:g},simultaneous=True)+W)
zero(J.subs({g:-g,vi:vj,vj:vi},simultaneous=True)+J)
print('PASS two endpoint balances, signed history cancellation, time and direction reversals')

# Rotation equivariance on generic current, previous and following slices.
U=s.symbols('u0:6'); V=s.symbols('v0:6'); Z=s.symbols('z0:6')
A=s.symbols('a0:6'); D=s.symbols('d0:6')
def frame(X,n):return tuple((-1)**n*X[(k-n)%6] for k in range(6))
def gap(X,j):return X[j]-X[(j+1)%6]
def read(j,n):
    m=(j-n)%6
    F=frame(U,n);old=frame(V,n-1);new=frame(Z,n+1)
    dn=(new[j]+new[(j+1)%6]-old[j]-old[(j+1)%6])/2
    strength=A[m]**2/3
    previous=D[(m+1)%6]**2/3
    return ((strength-previous)*gap(F,j)*gap(old,j)/2,strength*gap(F,j)*dn/2)
for n in range(1,7):
    for j in range(6):
        for a,b in zip(read(j,n),read((j-n)%6,6)):
            zero(a-b)

x=s.symbols('x')
U=V=Z=(s.Integer(2),-s.Integer(1),-s.Integer(1))*2
A=D=(s.Integer(1),x,s.Integer(1))*2
for n in range(1,7):
    vals=[read(j,n) for j in range(6)]
    for w,j in vals: zero(w)
    zero(sum(j for w,j in vals)+3)
print('PASS cyclic work and current dependence, exact zero reference work, mean directed current -1/2')

# The cohomological solution uses these identities mode by mode.
L,z=s.symbols('L z')
zero((1-L)*sum(L**j for j in range(6))-(1-L**6))
zero(z/(1-L)-L*z/(1-L)-z)
for n in range(1,8):
    zero(sum(z*L**j for j in range(n))-z*(1-L**n)/(1-L))
for j in range(1,6):
    assert 2-2*s.cos(2*s.pi*j/6)>=1
print('PASS six-shift denominator factorization and geometric telescoping')

# A predecessor-dependent difference cannot be a one-position potential.
r0,k2,g2=s.symbols('r0 k2 g2')
def work(k,h):return (k-r0**2/3)*g0*h/2
d=work(K,g)-work(k2,g2)
zero(d-g0*(K*g-k2*g2-r0**2*(g-g2)/3)/2)
zero(s.diff(d,r0,2,g0)+(g-g2)/3)
print('PASS previous-state dependence and one-slice potential obstruction')
