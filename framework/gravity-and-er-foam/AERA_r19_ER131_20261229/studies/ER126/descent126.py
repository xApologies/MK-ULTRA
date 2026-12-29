"""Finite audit of the criterion for a self-contained update on a recovered class."""
from itertools import product

def check():
    # Four formal records in two B classes, two independent external possibilities.
    # -1 means outside the domain. The numbers are only indices.
    def key(t):return -1 if t==-1 else t//2
    def visible(f):return tuple(key(y) for y in f)
    laws=[]
    for f in product(range(-1,4),repeat=4):
        answer=visible(f)
        compatible=answer[0]==answer[1] and answer[2]==answer[3]
        choices=[p for p in product((-1,0,1),repeat=2)
                 if all(p[key(x)]==answer[x] for x in range(4))]
        assert len(choices)==int(compatible)
        if compatible:laws.append((f,choices[0]))
    assert len(laws)==81
    def apply(f,t):return -1 if t==-1 else f[t]
    for (f,p),(g,r) in product(laws,repeat=2):
        for x in range(4):
            assert key(apply(g,f[x]))==apply(r,p[key(x)])
    print('PASS 625 partial actions on four comparison records. Exactly 81 descend to the two B classes. All 6,561 ordered pairs of these actions respect the same class comparison and definedness.')

