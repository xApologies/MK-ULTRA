"""Exact ER99 ordered cell response and cone test, using SymPy.
All inputs to physical comparisons must be determined independently.
The only built-in numerical wave run replays the historical ER90 controls.
"""
import sympy as sp
from collections import defaultdict,Counter
from returns import arcs, SUPPORT, increment, check

def exact(x):
    if isinstance(x,sp.Rational) or type(x) in (str,int):
        return sp.Rational(x)
    raise TypeError('Use integer, rational string, or SymPy rational')

def response(word,step_squared,weights,merge=False):
    """Return D_H of (16). weights indexed by (slot,i,j), once per edge.
    Use the orientations in SUPPORT. No post-hoc parameter adjustment.
    """
    z = arcs(word,merge)
    r = len(next(iter(z.values())))
    t = exact(step_squared)
    keys = {(k,i,j) for k,c in enumerate(word) for i,j in SUPPORT[c]}
    if keys != set(weights):
        raise ValueError('Missing or extra wave weights')
    L = sp.zeros(96)
    F = sp.zeros(96,r)
    H = sp.zeros(r)
    for e in sorted(keys):
        k,i,j = e
        w = exact(weights[e])
        if w<=0:
            raise ValueError('This support requires positive weights')
        i+=24*k
        j+=24*k
        x = sp.Matrix(z[e])
        L[i,i]+=w
        L[j,j]+=w
        L[i,j]-=w
        L[j,i]-=w
        F[i,:]-=w*x.T
        F[j,:]+=w*x.T
        H += w*x*x.T
    bound = 2*t*max(L.diagonal())
    # Exact comparison to 2 - sqrt(2).
    if not (0<bound<2 and (2-bound)**2>2):
        raise ValueError('Inconclusive outside the sufficient stability range')
    for i in range(96):
        j=(i+24)%96
        L[i,i]-=1/t
        L[j,j]-=1/t
        L[i,j]+=1/t
        L[j,i]+=1/t
    # Fix a redundant constant for the linear solve and replay all 96 rows.
    x = sp.zeros(1,r).col_join(-L[1:,1:].inv(method='DM')*F[1:,:])
    if L*x+F!=sp.zeros(96,r):
        raise ArithmeticError('Saddle residual failed')
    return (H+F.T*x)*t/(4*24)

def compare_cone(D,clock,metric):
    """Test a separately supplied covariant Gram in the (t,y) chart.
    Pass a successful returns.test_clock result for the SAME branch.
    A zero residual is conditional agreement of the leading scalar forms only.
    """
    if not clock['consistent']:
        raise ValueError('Clock did not descend')
    G=sp.Matrix(metric).applyfunc(exact)
    D=sp.Matrix(D).applyfunc(exact)
    tau=sp.Rational(clock['tau'])
    a=sp.Matrix([sp.Rational(x) for x in clock['a']])
    if G.shape!=(4,4) or D.shape!=(3,3) or a.shape!=(3,1):
        raise ValueError('Need exactly three returns and one time mark')
    if not (tau>0 and G==G.T and D==D.T and D.is_positive_definite):
        raise ValueError('Invalid tick or nonsymmetric or degenerate forms')
    m=G[1:,0]
    S=G[1:,1:]
    if not S.is_positive_definite:
        raise ValueError('Spatial metric must be positive definite')
    beta=S.inv()*m
    lapse2=m.dot(beta)-G[0,0]
    v=D*a
    A=tau**2-a.dot(v)
    if lapse2<=0 or A<=0:
        raise ValueError('Time covector is outside the required timelike domain')
    drift=beta-v/A
    form=lapse2*S.inv()-D/A-v*v.T/A**2
    return dict(drift_residual=drift,form_residual=form,
                match=drift==sp.zeros(3,1) and form==sp.zeros(3),
                timelike_site=bool(G[0,0]<0))

def simple_cycles(letter):
    # One start (lowest vertex) and one orientation per simple cycle.
    g=defaultdict(list)
    for i,j in SUPPORT[letter]:
        g[i].append(j)
        g[j].append(i)
    found=Counter()
    def visit(path,x):
        for j in g[path[-1]]:
            y=tuple(a+b for a,b in zip(x,increment(path[-1],j)))
            if j==path[0] and len(path)>=3 and path[1]<path[-1]:
                found[min(y,tuple(-v for v in y))]+=1
            elif j>path[0] and j not in path:
                visit(path+[j],y)
    for i in range(24):
        visit([i],(0,0,0,0))
    return found

def regression():
    for letter,n,directions in [('X',471,9),('Y',466,7)]:
        h=simple_cycles(letter)
        check(sum(h.values())==n and len(h)-1==directions and (0,0,0,0) in h,
              f'{letter} static: {n} simple cycles with {directions} nonzero count directions up to sign')
    check(sp.Rational(1,17)==(sp.Rational(9,8)-1)/(sp.Rational(9,8)+1),
          'radial error conversion for nine opposite vertex pairs')
    # Reuse exactly the ER90 verifier's unit edges and s^2 = 1/32 fixture.
    t=sp.Rational(1,32)
    def replay(h,merged=False):
        return response(h,t,{(k,i,j):1 for k,c in enumerate(h) for i,j in SUPPORT[c]},merged)
    R=replay('XOXO')
    F=replay('XOYO')
    M=replay('XOYO',True)
    Q=sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,1]])
    check(F.is_positive_definite and F.rank()==4,'full alternating 96-variable saddle has rank four in the response')
    check(M==Q*F*Q.T and M.is_positive_definite and M.rank()==3,
          'merged three-dimensional cell agrees exactly with restriction of the four-dimensional one')
    hidden=sp.Matrix([0,0,1,-1])
    check(Q*hidden==sp.zeros(3,1) and hidden.dot(F*hidden)>0,
          'the discarded direction has a nonzero leading cost in the full model')
    w=sp.Matrix([17,0,7])
    p=sp.Matrix([1,2,1])
    for name,D in [('repeat',R),('alternate',M)]:
        K=D*24/t
        check(K.is_positive_definite and K*w==sp.Matrix([6,-3,0]) and w.dot(K*w)==102,
              name+' matches the independent ER90 common-direction check')
        check((p.dot(K*p)==sp.Rational(66,73))==(name=='repeat'),
              name+' matches the independent ER90 second probe')
    # Algebra-only manufactured controls, never input to a physical comparison.
    # An independently named metric is required for the actual test.
    sym=sp.eye(3)
    fixture=dict(consistent=True,tau=1,a=(0,0,0))
    ok=compare_cone(sym,fixture,sp.diag(-1,1,1,1))
    bad=compare_cone(sym,fixture,sp.diag(-1,1,2,1))
    check(ok['match'] and not bad['match'],'cone diagnostic accepts a matched identity and rejects an anisotropic arithmetic control')
    try:
        replay_bad=response('XOXO',1,{(k,i,j):1 for k,c in enumerate('XOXO') for i,j in SUPPORT[c]})
    except ValueError as error:
        check('stability' in str(error),'domain failure reported as inconclusive')
    else:
        raise AssertionError('Missing stability guard')

if __name__=='__main__':
    regression()

