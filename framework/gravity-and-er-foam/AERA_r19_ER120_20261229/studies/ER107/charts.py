"""ER107 chart maps. These checks impose no physical dynamics."""
from itertools import permutations, product
Q=tuple(product((0,1),repeat=2))
def flip(h,x):
    r,c=x
    return r,c^1
def quarter(h,x):
    r,c=x
    return 1^h^c,h^r
def reflection(h,x):
    r,c=x
    return 1^h^c,1^h^r
def port(h,i):return i,1^h^i
def corner(h,i):return i,h^i
def dist(x,y):return sum(a!=b for a,b in zip(x,y))
def check():
    for h in (0,1):
        for i in (0,1):
            assert port(h,i)==corner(1-h,i)
            assert quarter(h,port(h,i))==port(1-h,i)
            assert quarter(h,corner(h,1-i))==corner(1-h,i)
            assert flip(h,corner(h,1-i))==corner(1-h,1-i)
            before=port(h,i)
            after=port(1-h,i)
            valid=[]
            for perm in permutations(Q):
                f=dict(zip(Q,perm))
                if f[before]!=after: continue
                if not all(dist(x,y)==dist(f[x],f[y]) for x,y in product(Q,repeat=2)):continue
                valid.append(f)
            assert len(valid)==2
            assert all({x:F(h,x) for x in Q} in valid for F in (quarter,flip))
        for a,b in Q:
            def g(x):return x[0]^a,x[1]^b
            for F in (quarter,flip):
                for x in Q:
                    assert F(1-h,F(h,x))==x
                    assert F(h^a^b,g(x))==g(F(h,x))
        for x in Q:
            assert reflection(1-h,flip(h,x))==quarter(h,x)
            assert flip(h,reflection(h,x))==quarter(h,x)
    print("Both registered graph extensions survive role-wise chart relabelings.")
    print("Column flip transports predecessor. Quarter-turn transports successor.")
    print("Reflecting one target chart exchanges these identifications.")
if __name__=='__main__': check()
