"""Exact D2 modal stocks, net transfers and labeled lifts, in integer multiples of 1/36."""
from fractions import Fraction as Q
from collections import Counter

# Sign-changing branch. These units divide out h and the squared field amplitude.
def wave(j,n):
    return (-1 if n%2 else 1)*(2 if (j-n)%3==0 else -1)

def gap(j,n):
    return wave(j,n)-wave(j+1,n)

def velocity(j,n):
    return Q(wave(j,n+1)-wave(j,n-1),2)

def term(j,n):
    # The unknown x^2 multiplies zero on every zero-gap bond.
    return Q(gap(j,n)*gap(j,n+1),3)

def energy(j,n):
    return Q((wave(j,n+1)-wave(j,n))**2,2)+(term(j,n)+term(j-1,n))/4

def current(j,n):
    return Q(gap(j,n),6)*(velocity(j,n)+velocity(j+1,n))

for n in range(18):
    assert sum(energy(j,n) for j in range(6))==9
    for j in range(6):
        s=(j-n)%3
        assert (gap(j,n)==0)==(s==1)
        assert 4*energy(j,n-1)==(5,8,5)[s]
        assert 4*energy(j,n)==(5,5,8)[s]
        assert 4*current(j,n)==(-3,0,-3)[s]
        assert energy(j,n)-energy(j,n-1)==current(j-1,n)-current(j,n)
        assert energy(j,n-1)+current(j-1,n)>0
        # Equal incoming amount on a bond at s=2. This bond MUST carry
        # a negative modal current, contrary to a local scalar gradient.
        if s==2:
            assert energy(j+1,n-1)==energy(j,n-1)
            assert current(j,n)<0
        # Storage alone requires a different current under the historical law.
        alternative=current(j,n)+Q(3,4)
        assert 4*alternative==(0,3,0)[s]
        if s==1:
            assert current(j,n+1)+Q(3,4)==0
            assert energy(j,n)!=energy(j+1,n)
for j in range(6):
    assert sum(current(j,n) for n in range(6))/9==Q(-1,3)
    assert sum(current(j,n) for n in range(18))/9==-1
    assert sum(energy(j,n-1)==energy(j+1,n-1) and current(j,n)<0 for n in range(3))==1
print('PASS modal stocks, exact balance, active transfers, 6- and 18-step cut totals and historical obstructions')

def step(s,letter):
    if letter=='M':
        assert s in (0,1)
        return s+1
    assert letter=='W'
    return (s-1)%3

# Either support s=0,1 moves or s=2 cannot move.
for s in (0,1,2):
    assert 2 in {(s+i)%3 for i in range(3)}
assert 12//3<6 and 18//3==6

# A packet is (initial site, weight in units of 1/36, move/wait word).
def orbit_packets(start,word,weight):
    s=start
    packets=[]
    for k,letter in enumerate(word):
        for j in (s,s+3):
            packets.append((j,weight,word[k:]+word[:k]))
        s=step(s,letter)
    assert s==start
    return packets

def check(packets,N):
    assert sum(p[1] for p in packets)==36
    sites=[p[0] for p in packets]
    windings=Counter()
    for n in range(N):
        stock=Counter()
        sent=Counter()
        for k,(start,w,word) in enumerate(packets):
            j=sites[k]%6
            stock[j]+=w
            s=(j-n)%3
            letter=word[n%len(word)]
            s2=step(s,letter)
            if letter=='M':
                sent[(j-1)%6]+=w
                sites[k]-=1
            assert (sites[k]-n-1)%3==s2
        for j in range(6):
            assert stock[j]==4*energy(j,n-1)
            assert sent[j]==-4*current(j,n)
            assert stock[j]-sent[(j-1)%6]>0
    for k,(start,w,word) in enumerate(packets):
        assert (sites[k]-start)%6==0 and N%len(word)==0
        windings[(sites[k]-start)//6]+=w
    assert sum(d*w for d,w in windings.items())==-2*N
    return windings

p12=[(j,2,'W') for j in range(6)]+orbit_packets(0,'MW',3)+orbit_packets(1,'MW',3)
assert check(p12,12)=={0:12,-1:24}
word='MMWMWMWWMWWWWMWWWW'
assert len(word)==18 and word.count('M')==6
p18=orbit_packets(0,word,1)
assert len(p18)==len(set(p18))==36
assert check(p18,18)=={-1:36}
print('PASS 12-step mixed lift and 18-step all-moving lift, every labeled path, site and bond at each update')
