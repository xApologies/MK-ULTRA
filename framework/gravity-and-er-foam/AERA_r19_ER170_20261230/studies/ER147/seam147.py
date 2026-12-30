"""ER147. Exact tests for a single shared class on a conditional tagged chain.
Run with Python 3 and SymPy. No fitted values or physical parameter choices.
"""
from sympy import Matrix, eye, symbols, simplify, zeros

k = symbols("k")
l, m, r, L, M, R, j, p, t = symbols("l m r L M R j p t")
u, a, b, v = [eye(4)[:,i] for i in range(4)]
d = a-b
Q = Matrix.hstack(u,a+b,v)
D = Q.T*Q
C = D.inv()*Q.T
P = Q*C
def step(left, seam, right):
    return eye(4)-k*sum((w*e*e.T for w,e in [(left, u-a), (seam, d), (right, b-v)]),zeros(4))
def match(lhs,rhs):
    assert simplify(lhs-rhs).is_zero_matrix
X = step(l,m,r)
Y = step(L,M,R)
F = step(j,p,t)
Z = (eye(4)-P)*X*Q
match(eye(4)-P, d*d.T/2)
match(d.T*X*Q,k*Matrix([[l,r-l,-r]]))
match(D*(C*X*X*Q-(C*X*Q)**2),Z.T*Z)
match(C*Y*X*Q-C*Y*Q*C*X*Q, C*Y*d*d.T*X*Q/2)
assert (v.T*Y*X*u)[0] == 0
assert (v.T*Y*P*X*u)[0] == k**2*l*R/2
assert (v.T*F*Y*X*u)[0] == k**3*l*M*t
S=step(0,m,0)
match(d.T*S, (1-2*k*m)*d.T)
match(S-P,(1-2*k*m)*(eye(4)-P))
match(S**3-P,(1-2*k*m)**3*(eye(4)-P))
print("Verified single-seam descent, two-step defect, projected vs tagged route and isolated exchange.")
# The only reciprocal split preserving the old aggregate at each singleton
# and giving both tagged rows identical external coefficients is equal.
def balanced(left,seam,right):
    return eye(4)-k*sum((w*e*e.T for w,e in [
        (left/2,u-a),(left/2,u-b),(seam,a-b),(right/2,a-v),(right/2,b-v)]),zeros(4))
A=balanced(l,m,r)
B=balanced(L,M,R)
match(A*Q, Q*C*X*Q)
match(B*Q, Q*C*Y*Q)
match(C*B*A*Q, (C*Y*Q)*(C*X*Q))
assert (v.T*B*A*u)[0] == k**2*l*R/2
print("Verified class-constant evolution for a hypothetical balanced reallocation.")
