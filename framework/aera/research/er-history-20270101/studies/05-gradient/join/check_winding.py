"""Verify circulation using conditional graph updates and symbolic two-slice data."""
from itertools import product
from sympy import symbols, Matrix, simplify, expand
a,b,c,d,k,w,F,X=symbols('a b c d k w F X',real=True)
x=Matrix([a,b,-a,-b])
y=Matrix([c,d,-c,-d])
z=2*(1-k)*x-y
om=c*b-d*a
v=(z-y)/2
def zero(expr):assert expand(expr)==0
def det(q,r,i):
    j=(i+1)%4
    return q[i]*r[j]-q[j]*r[i]
J=[]
for i in range(4):
    j=(i+1)%4
    zero(det(y,x,i)-om)
    zero(det(x,z,i)-om)
    J.append(k*(x[i]-x[j])*(v[i]+v[j])/2)
zero(sum(J)-2*k*om)
zero(om.subs({c:F*a,d:F*b}))
zero(sum(J).subs({c:F*a,d:F*b}))
# With different forces at the two sites, the determinant gets the expected source term.
zero(det(x,z+Matrix([F,X,-F,-X]),0)-om-a*X+b*F)
def successor(state,i):
    src=i//2
    dst=(src+1)%4
    label=(i%2)^state[src]^state[dst]
    return dst*2+label
def edges(state):
    return {(i,successor(state,i)) for i in range(8)}
def action(state):
    L=Matrix.zeros(8)
    for i,j in edges(state):
        L[i,i]+=1
        L[j,j]+=1
        L[i,j]-=1
        L[j,i]-=1
    return L
def lift(f):return Matrix([f[i//2] for i in range(8)])
def flip(state,flags):return tuple(i^j for i,j in zip(state,flags))
states=list(product([0,1],repeat=4))
L={s:action(s) for s in states}
for state in states:
    assert L[state]*lift(x)==2*lift(x)
    for start in (0,1):
        verts=[start]
        for _ in range(4):verts.append(successor(state,verts[-1]))
        assert verts[-1]==start and len(set(verts))==4
        zero(sum(J[i//2] for i in verts[:-1])-2*k*om)
    for flags in states:
        new=flip(state,flags)
        assert (L[new]-L[state])*lift(x)==Matrix.zeros(8,1)
        nchanged=sum(flags[i]^flags[(i+1)%4] for i in range(4))
        assert len(edges(state)-edges(new))==2*nchanged
    # Homogeneous labeled input. Assume d <= threshold < 2d and d>0.
    U=lift([1,0,0,0])
    stress=[0]*8
    for i,j in edges(state):
        stress[i]+=abs(U[i]-U[j])
        stress[j]+=abs(U[i]-U[j])
    assert stress==[2,2,1,1,0,0,1,1]
    flags=tuple(int(stress[2*i]==2) for i in range(4))
    assert len(edges(state)-edges(flip(state,flags)))==4
    assert U-w*L[state]*U==lift([1-2*w,w,0,w])
print('PASS 256 matching controls, stress exchange, two lifted loops, signed determinant, circulating current and null branch')
