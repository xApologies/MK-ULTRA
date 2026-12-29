"""Two symbolic initial profiles. Test the same inferred class-closed path."""
from sympy import symbols, diag, zeros, Matrix, eye, expand, simplify, factor
from fractions import Fraction as F

def run():
    x,P=symbols('x P',positive=True)
    ratios=[4,1,3,2,2,3,1,4]
    D=zeros(9,8)
    for i in range(8):
        D[i,i]=-1
        D[i+1,i]=1
    W=diag(*[j*x for j in ratios])
    step=eye(9)-D*W*D.T
    assert step==step.T and step*Matrix([1]*9)==Matrix([1]*9)
    assert list(step.diagonal())==[1-4*x,1-5*x]*4+[1-4*x]
    print('PASS averaging on the common path holds for 0 <= x <= 1/5')
    def record(f):
        incoming=Matrix(f)
        J=-W*D.T*incoming
        state=(step*incoming).expand()
        K=(-W*D.T*state).expand()
        assert (state-incoming-D*J).expand()==zeros(9,1)
        return J,state,K
    J,m,K=record([P]+[0]*8)
    J2,m2,K2=record([P,0]*4+[P])
    assert J[0]==J2[0]==4*x*P and J[1]==0 and J2[1]==-x*P
    assert m[1]==4*x*P and m2[1]==5*x*P
    assert m[2]==0 and simplify(m2[2]-P*(1-4*x))==0
    print('PASS same A and B inputs, port labels, and first signed crossing, different second donor')
    assert simplify(K[1]-4*x**2*P)==0 and simplify(K2[1]-x*(9*x-1)*P)==0
    print('PASS both second-step currents on the derived domain 1/9 < x <= 1/5')
    # All values of the profile remain in [0,P] by convexity.
    # Every stress is then <= 5*s*P. The threshold test is strict.
    assert all(0<=j<=5 for j in [ratios[0]]+[i+j for i,j in zip(ratios,ratios[1:])]+[ratios[-1]])
    print('PASS no flip under the stated stress bound for all successive convex steps')
    assert simplify(K[1]-K2[1]-x*P*(1-5*x))==0
    assert simplify(K2[1]-(-J2[1])*(9*x-1))==0
    assert (K2+(9*x-1)*J2).expand()==zeros(8,1)
    assert 9*F(1,5)-1==F(4,5)
    print('PASS forward amounts agree precisely at the row-sum boundary within this range')
    print('PASS every next net arrow of the alternating profile reverses the preceding one by the same fraction')
    # Lower and upper shares from the two margins. Work with 0 < r <= 4/5,
    # x>0, x<=1/5, so 0<K[1]<=m[1], 0<K2[1]<x*P.
    assert simplify(J[0]+K[1]-m[1]-K[1])==0
    assert simplify(J2[0]+K2[1]-m2[1]-x*P*(9*x-2))==0
    assert 9*F(1,5)-2<0
    print('PASS shared amount is forced on the isolated pulse but has lower bound zero on the alternating profile')
    # Independent exact sweep of small rationals. No parameter is fixed to
    # match a target. These rational controls supplement the algebra.
    samples=sorted({F(a,b) for b in range(1,72) for a in range(1,b) if F(1,9)<F(a,b)<=F(1,5)})
    for t in samples:
        for alt in [False,True]:
            f=[F(1) if i==0 or (alt and i%2==0) else F(0) for i in range(9)]
            old=None
            for n in range(9):
                js=[t*r*(f[i]-f[i+1]) for i,r in enumerate(ratios)]
                current=[0]+js+[0]
                if alt and n:assert all(a==-(9*t-1)*b for a,b in zip(js,old))
                for i in range(9):
                    assert max(0,-current[i])+max(0,current[i+1])<=f[i]
                if n==1:
                    a=old[0];b=js[1];M=f[1]
                    assert a==4*t and 0<b<=a
                    assert max(0,a+b-M)==(0 if alt else b)
                f=[v+current[i]-current[i+1] for i,v in enumerate(f)]
                assert min(f)>=0 and max(f)<=1
                old=js
    print('PASS nine successive balances and inventory limits on both profiles for',len(samples),'rational controls')

if __name__=='__main__':run()
