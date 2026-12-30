"""Distinguish knowledge of a selected class from a common possible lift.
The symbols stand for two comparison classes, never invented P1 events.
"""
from itertools import product
from collections import Counter
labels=('alpha','beta')
families=[frozenset(k for k,bit in zip(labels,w) if bit) for w in product([0,1],repeat=2)]
tally=Counter()
for a,b in product(families, repeat=2):
    # Compare across two possible fine origins with the same observation.
    common=a&b
    if not a or not b:
        tally['one or more empty']+=1
    elif not common:
        tally['nonempty disjoint']+=1
    elif len(common)==1 and a==b:
        tally['same singleton']+=1
    elif len(common)==1:
        tally['one common with extra choice']+=1
    else:tally['two common']+=1
    # All possible choices from the two sets agree iff same singleton.
    agrees=bool(a and b) and all(x==y for x,y in product(a,b))
    assert agrees==(len(common)==1 and a==b)
assert tally=={'one or more empty':7,'nonempty disjoint':2,'same singleton':2,'one common with extra choice':4,'two common':1}
print('PASS Two origins and two comparable classes, 16 family pairs. 7 have an empty set, 2 nonempty disjoint, 2 same singleton, 4 one common plus an extra, 1 two common.')
# A known terminal object and prefix, with unknown maintained word family.
H=('prefix',)
def allowed(W):
    return frozenset(a for a in labels if H+(a,) in W)
assert {allowed({(),H}|{H+(a,) for a in S}) for S in families}==set(families)
# Four tokens with the same source/target, two lifts and two histories.
tokens=[(idx,'src',l,'dst',h) for idx,(l,h) in enumerate(product(labels,('h','k')))]
assert len({(x,y) for _,x,l,y,h in tokens})==1
assert len({(x,l,y) for _,x,l,y,h in tokens})==2
assert len({(x,l,y,h) for _,x,l,y,h in tokens})==4
print('PASS A prefix alone does not determine a word family. A shared endpoint pair can hide differences of lift and ordered record.')

