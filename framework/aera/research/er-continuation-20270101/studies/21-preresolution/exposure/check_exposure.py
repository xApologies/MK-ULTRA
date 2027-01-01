"""Reconstruct the 20 schedules and the projected H2 memory using exact fractions.
No repository code required. Run replay_all.py separately against the pinned code.
"""
import csv,itertools,sys
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
data=here.parent/'input'/'all_steps.csv'
with data.open() as f:
    edges={(r['phase_before'],int(r['mark'])):(tuple(map(int,r['stocks_before'].split())),int(r['debit'])) for r in csv.DictReader(f)}
assert len(edges)==108

def traverse(s):
    phase='012012'
    rows=[]
    c=(5,8,5,5,8,5)
    for mark in s:
        if (phase,mark) not in edges:return None
        orig,debit=edges[phase,mark]
        assert c==orig
        after=list(c)
        after[mark]-=debit
        after[mark-1]+=debit
        c=tuple(after)
        assert sum(c[i] for i in (1,5,0))==sum(c[i] for i in (2,4,3))==18
        l,r=c[1]+c[2],c[5]+c[4]
        rows.append((c,debit,(F(l,max(l,r)),F(r,max(l,r)))))
        phase=phase[:mark]+str((int(phase[mark])-1)%3)+phase[mark+1:]
    assert c==(5,5,8,5,5,8)
    return rows
def render(s):return ''.join(map(str,s))
words={render(s):rows for s in itertools.permutations(range(6)) if (rows:=traverse(s))}
assert len(words)==20
assert {e for rows in words.values() for _,_,d in rows for e in d}=={1,F(5,8),F(10,13)}
assert {104*(d[0]-d[1]) for rows in words.values() for _,_,d in rows}=={0,24,-24,39,-39}
assert max(abs(a-b) for a in [0,24,-24,39,-39] for b in [0,24,-24,39,-39])<81

def evolve(rows,reset=False):
    a=b=u=v=F(0)
    for _,_,(x,y) in rows:
        if reset:a=b=u=v=F(0)
        a,b=((90*k+10*h)/F(100) for k,h in zip((a,b),(x,y)))
        u,v=(F(89*k+11,100) for k in (u,v))
        L=max(a+u,b+v)
        p,q=((1+(i+j)/L)/2 for i,j in zip((a,b),(u,v)))
        assert 0<p<=1 and 0<q<=1 and max(p,q)==1
        u,v=(F(9,10)*(F(67,100)*k+F(33,100)*t) for k,t in zip((u,v),(p,q)))
        a,b=F(9,10)*a,F(9,10)*b
    return a-b,(p,q),(p*p+q*q)/(p+q)
def selected(rows,mode):
    if mode=='debits':return [r for r in rows if r[1]]
    return [r for i,r in enumerate(rows,1) if i in mode]
def classify(mode):
    v={s:evolve(selected(rows,mode)) for s,rows in words.items()}
    for s,rows in words.items():
        t=render([(int(m)+3)%6 for m in s])
        d,(p,q),scl=v[s]
        assert v[t]==(-d,(q,p),scl)
        assert evolve(selected(rows,mode),True)==(0,(1,1),1)
        a=sum((F(81,100)**k)*(x-y) for k,(_,_,(x,y)) in enumerate(reversed(selected(rows,mode))))
        assert d==F(9,100)*a
    for s,t in itertools.combinations(words,2):
        g=lambda n:tuple(r[-1] for r in selected(words[n],mode))
        assert (v[s][0]==v[t][0])==(g(s)==g(t))==(v[s][1]==v[t][1])
        assert (v[s][2]==v[t][2])==(v[s][1] in (v[t][1],v[t][1][::-1]))
    return tuple(len(set(c)) for c in zip(*v.values())),v
def evidence():
    modes={'endpoint':(6,),'second_and_end':(2,6),'debits':'debits','all':tuple(range(1,7))}
    expected=dict(endpoint=(1,1,1),second_and_end=(3,3,2),debits=(6,6,3),all=(14,14,7))
    for tag,mode in modes.items():
        sizes,v=classify(mode)
        assert sizes==expected[tag]
        print('PASS',tag,'classes in adjacency contrast, addressed R4, pooled R4',sizes)
        for s,(d,(p,q),z) in v.items():
            dig=' '.join(str(int(104*(x-y))) for _,_,(x,y) in selected(words[s],mode))
            yield [tag,s,dig,str(d),str(p),str(q),str(z)]
    assert v['143025'][0]==F(9,100)*F(3,13)*(F(81,100)**3-F(81,100)**5)>0
    assert v['143025'][0]==-v['410352'][0] and v['143025'][2]==v['410352'][2]
    assert sorted(r[-1] for r in words['143025'])==sorted(r[-1] for r in words['410352'])
    assert len(set(tuple(j for j in s if j not in '25') for s in words))==6
    assert all((v[s][0]==v[t][0])==(tuple(r[0] for r in words[s])==tuple(r[0] for r in words[t]))
               for s,t in itertools.combinations(words,2))
    for s,t in itertools.combinations(words,2):
        if v[s][0]==v[t][0]:assert s[:4]==t[:4] and set(s[4:])=={'2','5'}
    spectra={}
    for n in range(6):
        for c in itertools.combinations(range(1,6),n):
            spectra[c]=classify(c+(6,))[0]
    assert [c for c,t in spectra.items() if t==(14,14,7)]==[(1,2,3,4),(1,2,3,4,5)]
    print('PASS all 32 fixed schedules ending on mark 6. Full 14 classes require marks 1 through 4.')
    print('PASS equal exposure totals in different order. Addressed responses split and scalar strengths agree.')
if __name__=='__main__':
    write_flag=len(sys.argv)>1 and sys.argv[1]=='--write'
    path=here/'results.csv'
    rows=[['schedule','word','digits_104','final_adjacency_difference','candidate_left','candidate_right','candidate_strength'],*evidence()]
    if write_flag:
        with path.open('w',newline='') as f:csv.writer(f).writerows(rows)
    with path.open() as f:assert list(csv.reader(f))==rows
