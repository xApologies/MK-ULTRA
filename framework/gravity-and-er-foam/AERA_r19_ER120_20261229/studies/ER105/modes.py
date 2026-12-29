"""Conditional test for half-turn-even complex Laplacian modes with phase current.

This uses the positive reciprocal weighted Laplacian on the proposed port graph.
It does not assign the physical configuration operator, a mode or a transfer law.
"""
from fractions import Fraction as Q
from itertools import product

def plane(weights):
    """Return the common eigenvalue and two real eigenvectors, or None.

    Take eight strictly positive rational edge weights w[j] on edge j -> j+1.
    The two independent vectors are a basis, not selected amplitudes.
    """
    if len(weights)!=8 or min(weights)<=0:
        raise ValueError('Eight positive weights required')
    w = tuple(map(Q, weights))
    if w[:4]!=w[4:]:
        return None
    for k in (0,1):
        a,b,c,d=(w[k+i] for i in range(4))
        if a==c and 2*b*d==a*(b+d):
            lam=2*a
            t=2-lam/b
            def build(x,u):
                y=(x,u,t*u-x,-u)
                v=tuple((y[(j-k-1)%4]-y[(j-k)%4])/lam for j in range(8))
                return v
            return lam, build(1,0), build(0,1)
    return None

def verify_plane(w,ans):
    lam,f,g=ans
    assert f[:4]==f[4:] and g[:4]==g[4:]
    for h in (f,g):
        assert all(w[j]*(h[j]-h[(j+1)%8])+w[j-1]*(h[j]-h[j-1])==lam*h[j] for j in range(8))
    assert all(w[j]*(f[j]*g[(j+1)%8]-g[j]*f[(j+1)%8])==1/lam for j in range(8))

def repeated(a,b,c,d):
    # char_det(x I - L_C4) = x (x^3 + A x^2 + B x + C)
    A=-2*(a+b+c+d)
    B=3*(a*b+b*c+c*d+d*a)+4*(a*c+b*d)
    C=-4*(a*b*c+b*c*d+c*d*a+d*a*b)
    return A*A*B*B-4*B**3-4*A**3*C-27*C**2+18*A*B*C==0

def tests():
    # Finite exact controls on integers, not model parameters.
    total=ok=0
    for weights in product(range(1,13),repeat=4):
        w=weights*2
        ans=plane(w)
        total+=1
        assert bool(ans)==repeated(*weights)
        if ans:
            ok+=1
            verify_plane(w,ans)
        perturbed=w[:7]+(w[7]+1,)
        assert not plane(perturbed)
    print('PASS',total,'half-lap periodic positive test cases;',ok,'current-carrying eigenspaces')
    print('PASS all constructed planes satisfy the eigenvalue and nonzero current equations')
    print('PASS same number of broken-period controls rejected')
if __name__=='__main__':
    tests()
