"""Exact algebra for the passive five-field inverse and threshold degeneracy."""
from itertools import combinations
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')
def zero(v):
    for t in (list(v) if isinstance(v, S.MatrixBase) else [v]):
        assert S.cancel(t)==0,t
x,B=S.symbols('x B',positive=True)
t=S.symbols('epsilon',real=True)
A=2/x+B*x*x
C=(A-B-1-x)/9
s=B*x**3
zero(A-3*B*x*x-2*(1-s)/x)
eye=S.eye(6)
D=eye-eye[[1,2,3,4,5,0],:]
assert D.T.rank()==5 and D.T*S.ones(6,1)==S.zeros(6,1)
v=lambda j:eye[:,j]-S.ones(6,1)/6
def nextfield(old,cur,R):
    return 2*cur-old-D.T*S.diag(*[a**2 for a in R])*D*cur/3
def nextbridge(old,cur,F):
    return S.Matrix([(A-B*r*r-C*g*g)*r-o for o,r,g in zip(old,cur,D*F)])
F0=S.Matrix([2,-1,-1]*2)+t*v(1)
F1=S.Matrix([1,-2,1]*2)+t*v(0)
R0=S.Matrix([1,x,1]*2)
R1=S.Matrix([1,1,x]*2)+t*eye[:,2]
F2=nextfield(F0,F1,R1)
R2=nextbridge(R0,R1,F1)
zero(R2.subs(t,0)-S.Matrix([x,1,1]*2))
zero(F2.subs(t,0)-S.Matrix([-1,-1,2]*2))
F=[F0,F1,F2]
R=[R0,R1,R2]
g=[(D*f).applyfunc(S.expand) for f in F]
anchor=[4,2,3]
for n in range(3):
    assert [j for j in range(6) if S.expand(g[n][j])==0]==[anchor[n]]
    assert sum(g[n][j].subs(t,0)!=0 for j in range(6))==4
    zero(sum(F[n]))
zero(g[0][1]-t);zero(g[1][5]+t);zero(g[2][0]-t*(7-x*x)/3)
# The 15 force-difference rows each have a single nonzero derivative
# with respect to the visible amplitude, since the anchor gap is zero.
for n in range(3):
    u=S.Matrix(S.symbols('u0:6'))
    a=anchor[n]
    m=S.Matrix([g[n][j]*u[j]**2-g[n][a]*u[a]**2 for j in range(6) if j!=a])
    jac=m.jacobian(u)
    for j in range(6):
        if j==a: assert jac[:,j]==S.zeros(5,1)
        else:
            assert sum(k!=0 for k in jac[:,j])==1
            assert S.cancel(2*g[n][j]*R[n][j])!=0
# The remaining six columns are the three missing amplitudes and A, B, C.
unknown=S.symbols('z0:3')
U=[r.copy() for r in R]
for k in range(3): U[k][anchor[k]]=unknown[k]
a,b,c=S.symbols('a b c')
res=S.Matrix([U[0][j]+U[2][j]-(a-b*U[1][j]**2-c*g[1][j]**2)*U[1][j] for j in range(6)])
sub={a:A,b:B,c:C,**{unknown[k]:R[k][anchor[k]] for k in range(3)}}
zero(res.subs(sub))
block=res.jacobian([*unknown,a,b,c]).subs(sub)
det=block.det(method='berkowitz')
target=(A-3*B*(x+t)**2)*x*(1-x**2)*(6*t+t*t)
assert S.cancel(det-target)==0 or S.cancel(det+target)==0
assert S.cancel(target.subs(B,x**(-3)))!=0
print('PASS exact five-field witness. 15 force rows and six-row bridge determinant including threshold')
# Over the reference orbit, a zero field perturbation reads each strong
# bridge variation, and its own scalar chain has transfer determinant one.
L,W=S.symbols('L W')
zero(A-3*B-9*C-(1+x-2*B))
def visible(chain,n):
    a,b=S.Matrix([[1,0]]),S.Matrix([[0,1]])
    rows=[]
    for k in range(n):
        weak=(k-chain)%3==0
        if not weak:rows.append(a)
        a,b=b,(W if (k+1-chain)%3==0 else L)*b-a
    return rows
for k in range(5):
    for threshold in (False,True):
        rank=12
        for offset in range(3):
            rows=visible(offset,k)
            if not rows:continue
            M=S.Matrix.vstack(*rows)
            if threshold:M=M.subs(W,0)
            r=M.rank()
            if r==2:
                minors=[
                    S.expand(M.extract(pair,[0,1]).det()) for pair in combinations(range(M.rows),2)]
                assert 1 in minors or -1 in minors or (not threshold and (W in minors or -W in minors))
            else:assert any(entry==1 for entry in M)
            rank+=2*r
        assert rank==[12,16,20,22 if threshold else 24,24][k],(rank,k,threshold)
print('PASS sharp reference Jacobian ranks. Five fields lose two directions at s=1, six recover both')
z,d=S.symbols('z d',real=True)
f=A*z-B*z**3
zero((f-2).subs(B,x**(-3))+(z-x)**2*(z+2*x)/x**3)
# Same f(z) at two roots gives same R2, same F3, then R3 differs by minus the root change.
zero((D*nextfield(F1.subs(t,0),F2.subs(t,0),R2.subs(t,0)))[2]-3)
z1,z2,k=S.symbols('z1 z2 k')
zero((k-z1)-(k-z2)+(z1-z2))
zero((k-z1)**2-(k-z2)**2+(z1-z2)*(2*k-z1-z2))
print('PASS threshold cubic and nonzero sixth-cut gap')
# Two independent force variations U,V cover all three coefficient changes.
# F_-1 and F_0 are independently observed. Initial bridge coordinates R_0,R_1
# parametrize the initial bridge pair by reversibility.
U,V=S.symbols('U V')
rows0=S.eye(14)
def extra(n,at_threshold):
    M=[]
    w=0 if at_threshold else W
    for j in range(6):
        r0,r1=rows0[j,:],rows0[j+6,:]
        for k in range(n):
            if (j-k)%3!=1:M.append(r0)
            low=(j-k-1)%3==1
            r0,r1=r1,(w if low else L)*r1-r0+rows0[13 if low else 12,:]
    return S.Matrix.vstack(*M).rank() if M else 0
for at in [False,True]:
    assert [extra(n,at)+12 for n in range(6)]==[12,16,20,23 if at else 24,25,25]
zero((W*U+V).subs(V,-W*U))
print('PASS augmented observational ranks. The repeated normalized wave hides two coefficient directions')

# Exact withheld-cut reconstruction on the symbolic nearby family. No fitted value is used.
from pathlib import Path
import runpy
loc=Path(__file__).resolve().parent
api=runpy.run_path(str(loc/'forecast.py'))
archive=api['read_history'](loc.parent/'input/joint_history.csv')
for start in range(14):
    try:api['reconstruct']([api['snapshot'](archive,i) for i in range(start,start+5)])
    except api['OutsideCase'] as exc:assert 'one zero gap' in str(exc)
    else:raise AssertionError('Unexpected identification on the reference wave')
def localroot(square):
    r=S.powdenest(S.sqrt(S.factor(square)),force=True).replace(S.Abs,lambda arg:arg)
    zero(r**2-square)
    if r.subs(t,0).is_negative:r=-r
    assert r.subs(t,0).is_positive
    return r
Fm=nextfield(F1,F0,R0)
F3=nextfield(F1,F2,R2)
coef,Rhat,cubic,predicted=api['reconstruct']([Fm,F0,F1,F2,F3],root=localroot)
Z=api['z']
zero(S.Matrix(coef)-S.Matrix([A,B,C]))
zero(cubic.subs(Z,x+t))
for r0,rhat in zip([R0,R1,R2],Rhat):zero(rhat.subs(Z,x+t)-r0)
# Avoid expanding the full six field polynomials by comparing before applying D^T.
R3=nextbridge(R1,R2,F2).applyfunc(S.cancel)
R3hat=(R3+(x+t-Z)*eye[:,2]).applyfunc(S.cancel)
assert predicted==api['field'](F2,F3,R3hat)
zero(R3hat.subs(Z,x+t)-R3)
# The only remaining dependence is the square of this central edge.
# Its gap has nonzero constant term. The alternative sign fails generically.
assert S.cancel((D*F3)[2].subs(t,0))!=0
alt=(x+t+2*R3[2]).subs(t,0)
zero(alt-x-2)
assert S.cancel(cubic.subs({t:0,Z:alt}))!=0
# Check withheld-cut common factor using abstract symbols for this same edge.
q,u,g0=S.symbols('q u g0')
model=(A-B*Z**2)*Z-(A-B*q**2)*q
signal=-g0*((u+q-Z)**2-u**2)*(eye[:,2]-eye[:,3])/3
zero(api['compare'](model,signal,S.zeros(6,1))-(Z-q))
zero(api['compare'](model,signal,t*eye[:,0])-1)
print('PASS symbolic passive reconstruction. Generic sixth cut selects the true root. Wrong site rejected.')
