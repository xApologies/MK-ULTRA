"""ER105. Conditional circulation with no fitted coefficients.

Use the square A,B,C,D with one store per seed. All sending steps must
already be permitted. Net-only sends are eligible and exhaust the non-self
transfers, with freely divisible, unlabelled stock and no same-step reuse.
Marked amounts here keep track of where a portion originated and which
arrows it followed. They do not certify physical identity or mode selection.
"""
from fractions import Fraction
from itertools import product
from sympy import symbols, Matrix, expand, zeros


def lap_interval(amounts, inventories):
    """Sharp one-route interval, given fixed gross sends and receiver stocks.

    Send a[0] precedes M[0] at the first intermediate site. Send a[1] can
    then use M[0], and so on. The entire ledger and internal permission to
    access those stocks must be independently established.
    """
    if not amounts or len(amounts) != len(inventories)+1:
        raise ValueError('one fewer intermediate inventory than sends required')
    if any(a < 0 for a in amounts):
        raise ValueError('negative sent amount')
    if any(m < max(a,b) for a,m,b in zip(amounts,inventories,amounts[1:])):
        raise ValueError('intermediate inventory too small')
    return max(0, sum(amounts)-sum(inventories)), min(amounts)


def square_bounds(u,v,p,q):
    """Separate lap bounds and the joint difference band, both laps starting at A.

    Inputs u,v are alternating high and low stocks, with u>v. Clockwise
    conductances on AB,BC,CD,DA on successive steps alternate between
    (p,1-p,p,1-p) and (q,1-q,q,1-q). Use exact arithmetic.
    """
    if not (u>v>=0 and 0<=p<=1 and 0<=q<=1):
        raise ValueError('out of sector')
    d=u-v
    X=(p-q)*d
    F=lap_interval([p*d,(1-q)*d]*2,[u]*3)
    R=lap_interval([(1-p)*d,q*d]*2,[u]*3)
    return F,R,(2*X-u-2*v,2*X+u+2*v)


def algebra():
    u,v,p,q=symbols('u v p q')
    d=u-v
    X=(p-q)*d
    init=Matrix([u,v,u,v])
    state=init
    total=zeros(4,1)
    for i,t in enumerate((p,q,p,q)):
        w=(t,1-t,t,1-t)
        J=Matrix([w[k]*(state[k]-state[(k+1)%4]) for k in range(4)]).expand()
        assert J==((-1)**i*d*Matrix([t,t-1,t,t-1])).expand()
        state=(state+Matrix([J[k-1]-J[k] for k in range(4)])).expand()
        assert state==(Matrix([v,u,v,u]) if i%2==0 else init)
        total+=J
        if i%2:
            assert (total-((i+1)//2)*Matrix([X]*4)).expand()==zeros(4,1)
    print('PASS exact profile swap and common integrated current for the square')
    a,b,c,e=p*d,(1-q)*d,(1-p)*d,q*d
    assert expand(2*a+2*b-3*u-(2*X-u-2*v))==0
    assert expand(2*c+2*e-3*u-(-2*X-u-2*v))==0
    print('PASS four-step lap bound identities in both directions')


def second(incoming, sent, capacity):
    # Enumerate freely split integer sends from one inventory.
    return [t for t in range(incoming+1) if 0<=sent-t<=capacity-incoming]


def oracle(a,b,c,e,v):
    """Enumerate whole A-started route histories by exact stock allocation.
    Forward sends are a,b,a,b and reverse sends c,e,c,e, with a+c=b+e=u-v.
    At C on step three every continuing cohort can move either way or stay.
    """
    assert a+c==b+e
    u=a+c+v
    result=set()
    for f,r in product(second(a,b,u),second(c,e,u)):
        # At C, f arrived via B, r via D, and u-f-r are untracked.
        for f_D,f_B in product(range(f+1),repeat=2):
            if f_D+f_B>f:continue
            for r_D,r_B in product(range(r+1),repeat=2):
                if r_D+r_B>r:continue
                other_D=a-f_D-r_D
                other_B=c-f_B-r_B
                if min(other_D,other_B)<0 or other_D+other_B>u-f-r:continue
                # At D and B on step four the two continuations are separate.
                result.update(product(second(f_D,b,u),second(r_B,e,u)))
    return result


def check():
    algebra()
    count=joint=0
    for d in range(1,9):
        for a,e,v in product(range(d+1),range(d+1),range(4)):
            b,c=d-e,d-a
            p,q=Fraction(a,d),Fraction(e,d)
            F,R,(lo,hi)=square_bounds(d+v,v,p,q)
            attained=oracle(a,b,c,e,v)
            predicted={(f,r) for f in range(min(a,b)+1) for r in range(min(c,e)+1)
                       if lo<=f-r<=hi}
            assert predicted==attained,(d,a,e,v,attained,predicted)
            assert {f for f,r in attained}==set(range(int(F[0]),int(F[1])+1))
            assert {r for f,r in attained}==set(range(int(R[0]),int(R[1])+1))
            joint+=len(attained)
            count+=1
    print('PASS sharp marginal lap intervals on',count,'integer test ledgers')
    print('PASS joint difference band agrees with direct allocation for',joint,'feasible pairs')


if __name__=='__main__':
    check()
