"""Finite conditional test on five labels. Standard library only."""
from collections import Counter
from csv import DictReader,writer
from itertools import combinations,product
from math import comb,prod
from pathlib import Path
import io,sys
here=Path(__file__).resolve().parent

def read(name,key):
    with (here.parent/'source'/name).open() as stream:
        return {(int(r['n']),int(r[key])):r for r in DictReader(stream)}
site=read('joint_history.csv','j')
strand=read('strand_history.csv','label')
assert len(site)==108 and len(strand)==648
people=range(36)
times=range(18)
L=tuple(i for i in people if strand[2,i]['j']=='2')
word={i:''.join(strand[n,i]['move_or_wait'] for n in times) for i in people}
saved=tuple(i for i in L if word[i][2]=='M')
assert L==(12,17,22,27,32) and saved==(12,22,32)

def audit(words,join):
    stock=Counter()
    for i in people:
        origin=int(strand[0,i]['j'])
        pos=origin
        spatial=phase=0
        assert len(words[i])==18
        for n,a in enumerate(words[i]):
            r=strand[n,i]
            assert (int(site[n,pos]['Z_angle_mod6'])+2*origin-phase)%6==0
            stock[n,pos,a]+=1
            if n<2 or n>=join or i not in L:
                assert a==r['move_or_wait'] and pos==int(r['j'])
            assert a in ('W','M')
            spatial-=int(a=='M')
            phase+=1 if a=='M' else -1
            pos=(origin+spatial)%6
            if n<2 or n+1>=join or i not in L:
                assert (pos,spatial,phase)==tuple(int(r[k]) for k in
                    ('arrival_j','accumulated_site_steps','accumulated_angle_sixths'))
        assert pos==origin and spatial==phase==-6
    for (n,j),r in site.items():
        hold,send=stock[n,j,'W'],stock[n,j,'M']
        assert (hold,send,hold+send,hold+stock[n,(j+1)%6,'M'])==tuple(int(r[k]) for k in
            ('held_units36','sent_to_jminus1_units36','C_in_units36','C_out_units36'))
audit(word,2)

def pattern(p,m):
    return Counter(((2-x)%6,a) for x,a in zip(p,m))

# State = cumulative moves since boundary 2 by label, first selected triple.
true=(0,)*5
D=Counter({(true,()):1})
path={(true,()):()}
earliest={}
example={}
tot=1
for n in range(2,18):
    orig=tuple(int(word[i][n]=='M') for i in L)
    required=pattern(true,orig)
    tot*=prod(comb(required[j,0]+required[j,1],required[j,1]) for j in range(6))
    true=tuple(x+y for x,y in zip(true,orig))
    E=Counter()
    witness={}
    for (p,g),count in D.items():
        for m in product((0,1),repeat=5):
            if pattern(p,m)!=required:continue
            v=tuple(x+y for x,y in zip(p,m))
            h=g or tuple(i for i,a in zip(L,m) if a)
            E[v,h]+=count
            witness.setdefault((v,h),path[p,g]+(m,))
    D,path=E,witness
    assert sum(D.values())==tot
    assert len({x%6 for x in true})==len(set(true))
    assert all(sorted(p)==sorted(true) for p,g in D)
    for (p,g),count in D.items():
        if p==true and g not in earliest:
            earliest[g]=n+1
            alt=word.copy()
            for i,row in zip(L,zip(*path[p,g])):
                alt[i]=word[i][:2]+''.join('WM'[x] for x in row)+word[i][n+1:]
            assert tuple(i for i in L if alt[i][2]=='M')==g
            audit(alt,n+1)
            example[g]=alt

answers={g:v for (p,g),v in D.items() if p==true}
assert set(answers)==set(combinations(L,3))
assert tot==38880 and sum(answers.values())==tot//comb(5,3)==3888
assert all(v=={1:312,2:408,3:504}[len(set(g)&set(saved))] for g,v in answers.items())
assert Counter(earliest.values())=={3:1,6:5,13:3,14:1}
out=io.StringIO()
w=writer(out,lineterminator='\n')
w.writerow(['departing_labels','continuations','earliest_matched_boundary']+['word_'+str(i) for i in L])
for g,v in sorted(answers.items()):
    w.writerow([' '.join(map(str,g)),v,earliest[g]]+[example[g][i] for i in L])
file=here/'continuations.csv'
if sys.argv[1:]==['--write']:file.write_bytes(out.getvalue().encode())
else:assert file.read_bytes()==out.getvalue().encode()

# A four-update local counterexample.
test=word.copy()
assert (word[12][2:6],word[17][2:6])==('MWWW','WWWM')
for i,j in [(12,17),(17,12)]:
    test[i]=word[i][:2]+word[j][2:6]+word[i][6:]
audit(test,6)
print('PASS 10 possible triples, 3888 matching continuations, 504 for the saved triple')
print('PASS all 10 witnesses rejoin by boundary 14. The 12/17 alternative rejoins at boundary 6.')
