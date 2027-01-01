"""One simultaneous witness on the declared comparison. No inferred native identifiers."""
import csv,io,sys
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
out=Path(__file__).resolve().parent
word="MMWMWMWWMWWWWMWWWW"
def ledgers(name,rows):
    f=out/name
    s=io.StringIO(newline='')
    csv.writer(s,lineterminator='\n').writerows(rows)
    if sys.argv[1:]==['--write']:f.write_bytes(s.getvalue().encode())
    else:assert f.read_bytes()==s.getvalue().encode(),f
joint=[('n','j','s','H_over_h','Z_angle_mod6','bond_to_jplus1','Q','gap_over_h','C_in_units36','C_out_units36','F_to_jplus1_units36','sent_to_jminus1_units36','held_units36')]
strands=[('label','n','j','move_or_wait','arrival_j','delta_angle_sixths','accumulated_angle_sixths','accumulated_site_steps')]
def field(j,n):
    return (-1)**(n%2)*(2,-1,-1)[(j-n)%3]
def velocity(j,n):
    return F(field(j,n+1)-field(j,n-1),2)
def gap(j,n):
    return field(j,n)-field(j+1,n)
def phase(j,n):return (-2*j-n)%6
def current(j,n):
    # K=1/3 on nonzero gaps and K*g=0 otherwise.
    return F(4,6)*gap(j,n)*(velocity(j,n)+velocity(j+1,n))
def stock(j,n):
    return (2*(field(j,n)-field(j,n-1))**2+
            sum(F(gap(i,n)*gap(i,n-1),3) for i in (j,j-1)))
records=Counter()
for k in range(18):
    for z in (0,3):
        j=(-word[:k].count('M')-k)%3+z
        init=j
        angle=offset=0
        for n,ch in enumerate(word[k:]+word[:k]):
            move=int(ch=='M')
            to=(j-move)%6
            delta=2*move-1
            assert (phase(to,n+1)-phase(j,n)-delta)%6==0
            assert not move or current(to,n)<0
            records[n,j,ch]+=1
            angle+=delta
            offset-=move
            strands.append((2*k+z//3,n,j,ch,to,delta,angle,offset))
            j=to
        assert (j,angle,offset)==(init,-6,-6)
        assert phase(j,18)==phase(init,0) and field(j,18)==field(init,0)
for n in range(18):
    for j in range(6):
        s=(j-n)%3
        Q=int(s!=1)
        assert Q==F(gap(j,n)**2,9)==-current(j,n)/3==F(8-stock(j,n),3)
        C=stock(j,n)
        C1=stock(j,n+1)
        assert C1==stock(j-1,n)
        assert C1-C==current(j-1,n)-current(j,n)
        sent,held=records[n,j,'M'],records[n,j,'W']
        assert sent==-current(j-1,n) and held+sent==C
        assert records[n,(j+1)%6,'M']+held==C1
        joint.append((n,j,s,field(j,n),phase(j,n),'high' if Q else 'low',Q,
                      gap(j,n),C,C1,current(j,n),sent,held))
assert len(strands)==649 and len(joint)==109
ledgers('joint_history.csv',joint)
ledgers('strand_history.csv',strands)
print('PASS 108 joint records and 648 linked events across 36 labels, including all angle lifts and transfers')
