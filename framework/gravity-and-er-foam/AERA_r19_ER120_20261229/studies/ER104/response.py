"""ER104 symbolic calculations for the two opposed-seed examples.
No physical step sizes, gains, measurements, thresholds or rates are supplied.
"""
from sympy import symbols, Matrix, diag, ones, zeros, expand, simplify, factor, solve, eye
from itertools import product

def path_action(n):
    q=symbols(f'q1:{n+1}')
    T=zeros(n)
    T[0,1]=T[n-1,n-2]=1
    for i in range(1,n-1):T[i,i-1],T[i,i+1]=1-q[i],q[i]
    return T

def checks():
    P=path_action(9)
    z=Matrix([1,-1,1,-1,1,-1,1,-1,1])
    assert P*ones(9,1)==ones(9,1) and P*z==-z
    print("PASS path alternating substrate eigenvector for every neighbor-only normalized row")
    q=symbols('q0:4')
    T=zeros(4)
    for i in range(4):T[i,(i-1)%4],T[i,(i+1)%4]=1-q[i],q[i]
    u,v=symbols('u v')
    assert (T*Matrix([u,v,u,v])).applyfunc(expand)==Matrix([v,u,v,u])
    g=Matrix([1,1,-1,-1])
    assert all(simplify(((T*g)[i]-g[i-1])/(g[(i+1)%4]-g[i-1])-q[i])==0 for i in range(4))
    print("PASS half-turn-even square inputs hide row splits, one admitted odd input recovers them")
    # Rows on handedness classes for historical symmetric, unnormalized exchange.
    a=Matrix(symbols('A1:9'))
    left,right=symbols("d_L d_R")
    incidence=zeros(9,8)
    for i in range(8):
        incidence[i,i]=-1
        incidence[i+1,i]=1
    deg=abs(incidence)*a
    target=Matrix([left,right]*4+[left])
    solution=solve(list(deg-target),[*a,right],dict=True)
    shape=Matrix([4,1,3,2,2,3,1,4])
    assert len(solution)==1 and a.subs(solution[0])==shape*left/4 and solution[0][right]==5*left/4
    print('PASS unique path affinity ratios under exact two-class closure',list(shape))
    assert solve(list(deg-ones(9,1)*left),[*a,left])=={k:0 for k in [*a,left]}
    print('PASS no nonzero equal-degree path on these nine sites')
    assert solve(list(deg-target)+[a[0]-a[2]], [*a,left,right])=={k:0 for k in [*a,left,right]}
    print('PASS identical strengths at edges one and three preclude nonzero class closure')
    s,k=symbols('s k')
    L=incidence*diag(*(s*shape))*incidence.T
    f=Matrix([u,v]*4+[u])
    out=((eye(9)-k*L)*f).applyfunc(expand)
    assert all(expand(out[i]-([u-4*k*s*(u-v),v+5*k*s*(u-v)][i%2]))==0 for i in range(9))
    assert expand(out[0]-out[1]-(1-9*k*s)*(u-v))==0
    j= -k*diag(*(s*shape))*incidence.T*f
    assert expand(5*j[0]-sum((-1)**i*j[i] for i in range(8)))==0
    assert (incidence*j-(out-f)).applyfunc(expand)==zeros(9,1)
    print('PASS recurrence, first contact share and net change under two-class closure')
    # Conservation alone with class-uniform changes.
    t=symbols('t')
    assert incidence*Matrix([(-1)**i*t*shape[i] for i in range(8)])==Matrix([-4*t,5*t]*4+[-4*t])
    print('PASS one fifth of aggregate signed loss follows independently from balances')
    # Square: exactly alternating opposite weights.
    w=Matrix(symbols('w0:4'))
    sqdeg=Matrix([w[i-1]+w[i] for i in range(4)])
    sol=solve([sqdeg[0]-sqdeg[2],sqdeg[1]-sqdeg[3]],[w[2],w[3]])
    assert sol=={w[2]:w[0],w[3]:w[1]}
    print("PASS square closure leaves two independent opposing-edge strengths")
    # Given balances, solve the no-drive circulation condition on the square.
    a,b,c,d=symbols('a b c d',positive=True)
    pb,pc,pd=symbols('p_B p_C p_D')
    p=[0,pb,pc,pd]
    x=sum(pi/ai for pi,ai in zip(p,(a,b,c,d)))/sum(1/ai for ai in (a,b,c,d))
    assert factor(sum((x-pi)/ai for pi,ai in zip(p,(a,b,c,d))))==0
    print("PASS simultaneous reciprocal historical law uniquely fixes the square net offset for known positive affinities")
    # Unrestricted historical step on the path.
    f=Matrix(symbols("C1:10"))
    j= -k*diag(*a_path())*incidence.T*f
    dC=incidence*j
    assert sum(dC)==0 and dC[0]==-j[0]
    new=f+dC
    assert expand(new[1]-new[2]-f[1]+f[2]-j[0]+2*j[1]-j[2])==0
    assert expand(new[0]-new[1]-f[0]+f[1]+2*j[0]-j[1])==0
    print('PASS updated contrasts on the same contact and on its successor')
    incoming=Matrix(9,9,lambda i,l: 0 if abs(i-l)!=1 else k*a_path()[min(i,l)]*(f[l]-f[i]))
    assert (incoming*ones(9,1)-dC).applyfunc(expand)==zeros(9,1)
    assert ((incoming.T-incoming)*ones(9,1)+2*dC).applyfunc(expand)==zeros(9,1)
    print('PASS direct substitution of signed influx as ER directional transfer gives minus twice the change')
    H=symbols('H')
    for i,l in product([0,1],repeat=2):
        A=(1-H)/2
        Anew=(1-(-1)**(i+l)*H)/2
        assert expand(Anew-(1-A if i!=l else A))==0
    print('PASS simultaneous double flip preserves historical affinity but complements both old port labels')
    for d1,d2,d3,limit in product(range(4),repeat=4):
        f1=d1>limit
        f2=d1+d2>limit
        f3=d2+d3>limit
        assert not f1 or f2
        assert (not (f1 or f2))==(limit>=d1+d2)
        assert (not (f1 or f2 or f3))==(limit>=d2+max(d1,d3))
    print('PASS strict threshold cases, including all equalities on the finite stress control')

def a_path():
    return symbols('A1:9')

if __name__=='__main__':checks()
