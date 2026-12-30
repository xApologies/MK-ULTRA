
import json
import runpy
from collections import Counter
from itertools import product
from pathlib import Path

root=Path(__file__).resolve().parent
q=root/'qmo'
rec=root/'records'
def read(f):return f.read_text(encoding='utf-8')
def load(f):return json.loads(read(f))

def seam():
    d=load(rec/'contact.json')
    assert d['construction']['identifications']==['l_12 ~ r_11']
    assert d['input_A']['matrix']==[['E','N'],['N','E']]
    assert d['input_B']['matrix']==[['N','E'],['E','N']]
    X={}
    for h,i,j,z in product('AB',range(2),range(2),range(2)):
        x=(h,i,j,z)
        uid='q' if x in (('A',0,1,0),('B',0,0,0)) else x
        value=(d['input_'+h]['matrix'][i][j]=='E')^bool(z)
        assert X.setdefault(uid,value)==value
    b0,b1,u=('B',0,1,0),('B',1,0,0),('A',0,1,1)
    assert len(X)==15 and not X['q'] and all(X[v] for v in (b0,b1,u))
    A,B=({k for k in X if k=='q' or k[0]==h} for h in 'AB')
    E=set(product(A,A))|set(product(B,B))
    assert len(E)==127 and (b0,u) not in E and (b1,u) not in E
    assert {v for v in X if (b0,v) in E and (v,u) in E}=={'q'}
    # The image is the same host pair with either arm.
    assert (b0[0],u[0])==(b1[0],u[0])
    # Removal-only filters preserve absence, even for complete internal relations.
    print('PASS 15 joined byte addresses. Neither mixed edge is in the maximal internal image. The host-pair projection merges both arms.')


def simultaneous():
    # Two possible commands, two receiving attachments at the same s
    # (distinct port records). Relations already include all stage checks.
    # Test the quantifier error even if projections individually agree.
    domain=list(product(('g','h'),('p','r')))
    relations=[{v for v,k in zip(domain,mask) if k} for mask in product([0,1],repeat=4)]
    def proj(c,i):
        return {v[i] for v in c}
    count=Counter()
    for a,b in product(relations,repeat=2):
        commands=proj(a,0)&proj(b,0)
        ports=proj(a,1)&proj(b,1)
        count['common command']+=bool(commands)
        count['common port']+=bool(ports)
        count['both projections']+=bool(ports and commands)
        count['common pair']+=bool(a&b)
        count['false positive']+=bool(ports and commands and not a&b)
        assert proj(a&b,0)<=commands
        assert proj(a&b,1)<=ports
        assert bool(a&b)==any(all(w in m for m in (a,b)) for w in domain)
    assert count["common pair"]==4**4-3**4 and count["both projections"]==193 and count["false positive"]==18
    print('PASS 256 ordered pairs of possible eligibility relations.',dict(count))
    # Stronger source test with one action and a shared matched target.
    # If both witnesses are required, an independent test of each can fail.
    # Allow two assignments of distinct roles, track actual successor pairs.
    possible=(('n','m'),('m','n'))
    paths=list(product(possible,repeat=2))
    transitions=[{v for v,k in zip(paths,mask) if k} for mask in product((0,1),repeat=4)]
    def can_reach(stages,start,goal):
        goalset={goal}
        for edges in reversed(stages):
            goalset={x for x,y in edges if y in goalset}
        return start in goalset
    def direct(stages,start,goal):
        return any((start,x) in stages[0] and (x,goal) in stages[1] for x in possible)
    for stages in product(transitions,repeat=2):
        for start,goal in paths:
            assert can_reach(stages,start,goal)==direct(stages,start,goal)
    print('PASS 1024 pair-transition comparisons. Pullback from the receiving pair equals forward path enumeration.')

if __name__=='__main__':
    seam()
    runpy.run_path(str(root/'profile_cases.py'),run_name='__main__')
    runpy.run_path(str(root/'frame176.py'),run_name='__main__')
    simultaneous()

