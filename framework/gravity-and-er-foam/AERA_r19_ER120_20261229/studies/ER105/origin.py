"""ER105. Every portion returns to its starting seed after four steps.
The exact result concerns an independently imposed transport ledger, not
a physical identity proof. Set +1 clockwise and -1 anticlockwise.
"""
from fractions import Fraction
from itertools import product
from collections import defaultdict


def lap_totals(u,v,p,q):
    """Inclusive forward and reverse ranges, coupled by F-R=2X."""
    if not u>v>=0 or not (0<=p<=1 and 0<=q<=1):
        raise ValueError("outside alternating sector")
    D=u-v
    X=(p-q)*D
    return (2*max(0,X),2*min(p,1-q)*D),(2*max(0,-X),2*min(1-p,q)*D),2*X


def construct(u,v,p,q,F):
    """All sends have the same orientations as the signed historical net.
    Each tuple is (starting vertex, route word in execution order, amount).
    Vertices A,B,C,D correspond to 0,1,2,3. Supply exact inputs.
    """
    (lo,hi),_,offset=lap_totals(u,v,p,q)
    if not lo<=F<=hi:raise ValueError('requested forward total outside the ledger')
    D=u-v
    f=F*Fraction(1,2)
    r=(F-offset)*Fraction(1,2)
    for i in range(4):
        yield i,(0,)*4,v
    for i in (0,2):
        yield i,(1,)*4,f
        yield i,(-1,)*4,r
        yield i,(1,-1)*2,p*D-f
        yield i,(-1,1)*2,(1-p)*D-r


def inspect(u,v,p,q,F):
    stock=[[0]*4 for t in range(5)]
    arrows=defaultdict(int)
    turns=defaultdict(int)
    for origin,route,mass in construct(u,v,p,q,F):
        assert mass>=0
        i=origin
        stock[0][i]+=mass
        for t,s in enumerate(route):
            if s:arrows[t,i,s]+=mass
            i=(i+s)%4
            stock[t+1][i]+=mass
        assert i==origin
        turns[sum(route)//4]+=mass
    assert turns[1]==F and turns[-1]==F-2*(p-q)*(u-v)
    for t,row in enumerate(stock):
        for i,amount in enumerate(row):
            high=(i+t)%2==0
            assert amount==(u if high else v)
            if t==4: continue
            share=p if t%2==0 else 1-q
            assert arrows[t,i,1]==(share*(u-v) if high else 0)
            assert arrows[t,i,-1]==((1-share)*(u-v) if high else 0)


def check():
    # A closed origin path takes values -1,0,1 in winding. The signed count
    # on each edge coincides with its winding. Include possible holds.
    count=0
    for i in range(4):
        for route in product((-1,0,1), repeat=4):
            if sum(route)%4: continue
            turns=sum(route)//4
            site=i
            J=[0]*4
            for s in route:
                if s==1:J[site]+=1
                if s==-1:J[(site-1)%4]-=1
                site=(site+s)%4
            assert site==i and J==[turns]*4
            assert not turns or route==(turns,)*4
            count+=1
    print('PASS origin-return winding equality,',count,'closed paths including waits')
    runs=0
    for D in range(1,9):
        for a,e,v in product(range(D+1),range(D+1),range(4)):
            u=D+v
            p,q=Fraction(a,D),Fraction(e,D)
            (lo,hi),(rl,rh),offset=lap_totals(u,v,p,q)
            assert lo==rl+offset and hi==rh+offset
            for F in sorted({lo,hi,(lo+hi)*Fraction(1,2)}):
                inspect(u,v,p,q,F)
                runs+=1
    print('PASS sharp four-word construction returns every portion to its starting seed,',runs,'allocations')


if __name__=='__main__':check()
