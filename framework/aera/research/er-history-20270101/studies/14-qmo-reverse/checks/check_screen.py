"""Exact aligned screen. G and E are in the reference orthonormal chart here."""
import sympy as s
from itertools import combinations
if not __debug__:raise RuntimeError('Use assertions')
n=s.symbols('n',positive=True)
def shear(D):return s.Matrix([(D[0,0]-D[1,1])/s.sqrt(2),s.sqrt(2)*D[0,1]])
def form(k):
    u,v,w,x,y,z=s.symbols('u%s v%s w%s x%s y%s z%s'%((k,)*6))
    return s.Matrix([[u,v,w],[v,x,y],[w,y,z]])
m=[];e=[]
for i in [0,1]:
    dC=form(i)
    scale=s.symbols('b'+str(i))
    dG=scale*s.eye(3)-dC/n
    m.append(shear(dG));e.append(shear(dC))
    assert (m[-1]+e[-1]/n).applyfunc(s.simplify)==s.zeros(2,1)
assert s.simplify(n**2*s.Matrix.hstack(*m).det()-s.Matrix.hstack(*e).det())==0
print('PASS two-input screen determinant. Any scalar change of scale drops out in a common reference screen.')
a,b,c,d=s.symbols('a b c d',real=True)
x=s.Matrix([a,b]);y=s.Matrix([c,d])
T=x*y.T+y*x.T
assert s.expand(shear(T).norm()**2-2*(x.dot(x))*(y.dot(y)))==0
print('PASS conditional TT swap identity. Both endpoint differences must be visible to give nonzero response.')
