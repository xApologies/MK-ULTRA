"""ER181. Finite consequences of stipulated types and observations only."""
from pathlib import Path
from itertools import product
import inverse181, ranks181
import json
import triangle181 as tri
import anchors181 as cuts
import stage_checks as stages
import frame181 as fr
base=Path(__file__).resolve().parent

def geometry():
    data=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    assert data['construction']['fusion_relation_nonempty'] is True
    assert data['construction']['empty_set_mutated'] is False
    assert data['input_A']['matrix']==[['E','N'],['N','E']]
    assert data['input_B']['matrix']==[['N','E'],['E','N']]
    q,s,t,u,b0,b1=(0,0,0),(0,-1,0),(1,0,0),(0,0,1),(0,1,0),(-1,0,0)
    def cube(c):return {tuple(x+y for x,y in zip(c,v)) for v in product((0,1),repeat=3)}
    def filled(Z):return {x for x in Z if sum(x)%2}
    A,B,X=map(cube,(s,(-1,0,-1),(-1,-1,0)))
    assert {s,t,u}<=filled(A) and {b0,b1}<=filled(B)
    assert A&B=={q} and filled(A&X)=={s,u} and filled(B&X)=={b1}
    assert not any({b1,y}<=Z for Z in (A,B) for y in (s,u))
    assert {b1,s,u}<=filled(X)
    print('PASS R01 and ER178 conditional cube incidences. No mixed relation added.')

def boundary_examples():
    s,b,u,e=tri.S,tri.B,tri.U,tri.E
    assert tri.view((s,b,u))==((s,b),(s,u),(b,u))
    assert tri.decode(((s,b),(u,s),(b,u))) is None
    example=((e,u,s),(u,e,s),(e|u,s))
    assert len({tri.view(w) for w in example})==1
    assert {cuts.replay(w) for w in example}=={((s,(1,1,1),(2,2,1)),)}
    # Erase empty entries in the incident rows. These three cases then agree.
    assert len({tri.view(w)[1:] for w in ((s,b),(b,s),(s|b,))})==1
    print('PASS Inconsistent cyclic order rejected. EU, UE or together preserve the next s cuts. Incident-only ambiguity verified.')

def stages_example():
    # The same diagnostic closure is applied to both intermediate points.
    # Pairs are (a,d), not the stored X role order (d,a).
    points={(a,d) for a,d in product(range(1,7),repeat=2)
            if (a+4)//2==(a+d)//2==(2+4)//2}
    assert points=={(2,5),(2,4),(3,4),(3,3)}
    def close(z):return (3,3) if z==(3,4) else z
    assert all(close(close(z))==close(z) and close(z) in points for z in points)
    def snapshots(z):
        a,d=z
        return ((d,a),(a,3),(d,3))
    def trial(post):
        start=(2,4)
        read=post
        end=close(read)
        tagged=(post[1]!=start[1],read[1]!=post[1],end[1]!=read[1])
        # No microscopic excursions assumed here.
        active=tri.S|tri.B
        outer=(snapshots(start),snapshots(end),tri.view((active,)))
        return outer,tagged,snapshots(read)
    t,c=trial((3,3)),trial((3,4))
    assert t[0]==c[0] and t[1]==(True,False,False) and c[1]==(False,False,True)
    assert t[2][-1]!=c[2][-1]
    print('PASS Common k=3, same idempotent closure, identical outer snapshots and masks, different b1 stages. A matched preclosure b1u read separates this pair.')

def frame():
    case=base/'qmo/test_native_configuration_correspondence.py.txt'
    conf=base/'qmo/native_configuration_correspondence.py.txt'
    fr.check(case,conf)
    inverse181.check(case)

def verify():
    geometry()
    boundary_examples()
    stages_example()
    frame()
    stages.verify()
    tri.run()
    cuts.run()
    ranks181.run()
    print('PASS Conditional tests only. No P1 admissions, coefficients or physical mechanism inferred.')
if __name__=='__main__':verify()
