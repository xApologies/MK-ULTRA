"""ER150 conditional discrimination test for ordered six-basin histories.

The four comparison maps are the Cradle actions (16.13–17), (16.23–29).
The directed moves are the R37 single-coordinate comparisons. Neither a
basin valuation nor a transport of these maps at P1 is assumed.
"""
from collections import Counter
from itertools import product

basins=tuple('ROYGBV')
profiles=list(product(basins,repeat=2))
ops=list(product((False,True),repeat=2))
steps=[(axis,d) for axis in (0,1) for d in (-1,1)]
def J(b):
    return basins[-1-basins.index(b)]
def act(op,pair):
    swap,complement=op
    pair=pair[::-1] if swap else pair
    return tuple(map(J,pair)) if complement else pair
def lift(pair):
    a,b=pair
    return a,b,(a,b),(b,a)
def on_byte(op,byte):
    swap,complement=op
    a,b,plus,minus=byte
    if swap:
        a,b,plus,minus=b,a,minus,plus
    if complement:
        a,b=J(a),J(b)
        plus,minus=tuple(map(J,plus)),tuple(map(J,minus))
    return a,b,plus,minus
def take_step(pair,step):
    axis,d=step
    res=list(pair)
    res[axis]=basins[(basins.index(pair[axis])+d)%len(basins)]
    return tuple(res)
def act_step(op,step):
    swap,complement=op
    axis,d=step
    return axis^swap,-d if complement else d

def run():
    stationary=Counter()
    directed=Counter()
    matecount=Counter()
    histories=Counter()
    edge_maps=0
    for a in profiles:
        assert all(act(o,act(o,a))==a for o in ops)
        assert all(on_byte(o,lift(a))==lift(act(o,a)) for o in ops)
        orbit={lift(act(o,a)) for o in ops}
        stationary[len(orbit)]+=1
        fixed={o for o in ops if act(o,a)==a}
        assert ((True,False) in fixed)==(a[0]==a[1])
        assert (False,True) not in fixed
        assert ((True,True) in fixed)==(J(a[0])==a[1])
        for b in profiles:
            choices={o for o in ops if act(o,a)==b}
            matecount[len(choices)]+=1
            # This includes arbitrary two-snapshot words, not necessarily executable.
            # V4 distinguishes all four maps exactly outside the union of words
            # staying in the diagonal or staying in the complementary locus.
            images={(lift(act(o,a)),lift(act(o,b))) for o in ops}
            collision=(a[0]==a[1] and b[0]==b[1]) or (J(a[0])==a[1] and J(b[0])==b[1])
            assert len(images)==(2 if collision else 4)
            histories[len(images)]+=1
        for s in steps:
            b=take_step(a,s)
            assert sum(i!=j for i,j in zip(a,b))==1
            assert {act_step(o,s) for o in ops}==set(steps)
            images=set()
            for o in ops:
                aa,bb=act(o,a),act(o,b)
                # Verify the source and target equations on the R37 comparison graph.
                assert take_step(aa,act_step(o,s))==bb
                images.add((lift(aa),lift(bb)))
                edge_maps+=1
            directed[len(images)]+=1
    assert stationary=={2:12,4:24}
    assert matecount=={0:1176,1:96,2:24}
    assert histories=={2:72,4:1224}
    assert directed=={4:144} and edge_maps==576
    print('PASS Ordered basin comparison. 24/36 profiles distinguish all four actions. Six diagonal and six complementary profiles admit collisions.')
    print('PASS Among 1296 input/target pairs, 1176 have no matching action, 96 have one, 24 have two.')
    print('PASS Among 1296 two-snapshot words, 72 retain collisions. All 144 directed one-coordinate crossings separate all four actions.')
    print('PASS 576 incidence checks on the R37 comparison graph. No P1 event, R34 token or basin assignment presumed.')
if __name__=='__main__':
    run()
