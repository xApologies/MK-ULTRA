"""ER105 conditional symmetry and mode checks. No dynamical law assigned."""
from itertools import permutations, product

# A,B,C,D clockwise starting at upper left, ports numbered 0 or 1 in R10.
ports = ('A0','B0','B1','C1','C0','D0','D1','A1')
seeds = 'ABCD'
seams = {frozenset(edge) for edge in (('A0','B0'),('C0','D0'),('A1','D1'),('B1','C1'))}
assert seams == {frozenset(ports[i:i+2]) for i in range(0,8,2)}
assert all(ports[(i+1)%8][0]==ports[i][0] for i in range(1,8,2))
assert [p[0] for p in ports[::2]]==list(seeds)

def symmetries():
    # Preserve the partition into seeds and the undirected seam matching.
    lifts = {}
    for labels in permutations(seeds):
        for flip in product(range(2), repeat=4):
            def image(p):
                k = seeds.index(p[0])
                return labels[k]+str(int(p[1])^flip[k])
            if {frozenset(map(image, e)) for e in seams} != seams:
                continue
            indices = tuple(ports.index(image(x)) for x in ports)
            hand = all((seeds.index(x)-j)%2 == 0 for j,x in enumerate(labels))
            forward = all((indices[(k+1)%8]-indices[k])%8 == 1 for k in range(8))
            name = ''.join(labels)
            assert name not in lifts
            lifts[name] = (flip, hand, forward, indices)
    assert len(lifts)==8
    assert sum(v[1] for v in lifts.values())==4
    assert sum(v[2] for v in lifts.values())==4
    assert [k for k,v in lifts.items() if v[1] and v[2]]==['ABCD','CDAB']
    assert lifts['CDAB']==((0,)*4,True,True, (4,5,6,7,0,1,2,3))
    assert not any(all(v[0]) and v[1] and v[2] for v in lifts.values())
    assert lifts['ABCD'][0] == (0,)*4
    print('PASS all 384 seed/port relabelings. Eight preserve seam matching and internal pairs.')
    print('PASS exactly identity and half-lap preserve both hand labels and traversal direction.')
    print('PASS half-lap retains port numbers. No all-port swap preserves all these conditions.')

def phases():
    # Exponents measured modulo 8 in units of pi/4. No arc interpolation assumed.
    matches=[]
    for m in range(8):
        f=[j*m%8 for j in range(8)]
        if f[::2] == [0,4,0,4]:
            matches.append(m)
            assert f[:4]==f[4:]
    assert matches == [2,6]
    print('PASS exact eighth-root shift eigenmodes with alternating departures have ratios +i and -i.')

def rows():
    # Letters encode supports, not numerical probabilities.
    F,B,M = frozenset([1]), frozenset([-1]), frozenset([-1,1])
    good=[]
    for rows in product((F,B,M),repeat=8):
        # A positive two-step return at even j reduces the magnitude of the sign flip.
        if all(-d not in rows[(j+d)%8] for j in range(0,8,2) for d in rows[j]):
            good.append(rows)
    assert good==[(F,)*8,(B,)*8]
    print('PASS all 6561 nearest-neighbor support patterns. Only the two shifts flip every departure sign after two steps.')

if __name__=='__main__':
    symmetries()
    phases()
    rows()
