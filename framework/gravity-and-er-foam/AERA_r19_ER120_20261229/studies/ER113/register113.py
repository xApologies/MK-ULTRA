"""ER113. Exact square prefix vs separate chain and reconnection typing.
Call verify(r10) with the retained R10 script namespace from runpy.
No call below tests physical execution.
"""
from itertools import permutations


def verify(r10):
    if not __debug__:raise RuntimeError('Enable assertions.')
    square,order,normalize=r10['ep'],r10['po'],r10['normalized']
    seeds=list(r10['s2'].values())
    chain=r10['edges3']
    names={'q11':'A','q12':'B','q22':'C','q21':'D'}
    edges=[(names[a],i,names[b],j) for t,a,i,b,j in square]
    assert edges==[('A',0,'B',0),('D',0,'C',0),('A',1,'D',1),('B',1,'C',1)]
    assert chain[0][1:]==edges[0]
    assert chain[1][1:]==('B',1,'C',0)!=edges[3]
    assert chain[1][3:]==square_tip(edges[1])
    assert all(seq[:2]!=[0,3] for seq in order.values())

    baseline=normalize(r10['cp'])
    combinations=0
    for seq in permutations(range(4)):
        _,parts,_=r10['quotient'](seeds,square,seq)
        assert normalize(parts)==baseline
        if seq[:2]==(0,3):
            combinations+=1
            for end in range(1,5):
                _,prefix,_=r10['quotient'](seeds,square,seq[:end])
                assert len(prefix)==16-end
                if end==1:
                    assert all({(s,1)} in prefix for s in ('q12','q22'))
                if end==2:
                    assert {('q12',1),('q22',1)} in prefix
    assert combinations==2
    # Same first coordinate is necessary for a single primitive R_ijk.
    p1=(edges[0][0],edges[0][2])
    p4=(edges[3][0],edges[3][2])
    common=[]
    for old in (p1,p1[::-1]):
        for new in (p4,p4[::-1]):
            if old[0]==new[0]:common.append((old,new))
    assert common==[(('B','A'),('B','C'))]
    print('PASS all 24 static register words. Two begin P1,P4. None of the three archived square words does.')
    print('PASS separate three-host chain ends at C0. Only BA to BC retains the first host for reconnection.')
    print('Scope: static quotient and ordered pair types, no incidence field or transport authorization.')


def square_tip(edge):return edge[2:]
