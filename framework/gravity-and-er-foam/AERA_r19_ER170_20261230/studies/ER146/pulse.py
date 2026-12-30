"""ER146. Symbolic support audit of Test 1 under one localized difference at A.

The initial contrast delta and common coupling kappa are both nonzero. Assume a
closed square with symmetric incidence, fixed mismatches, simultaneous evaluation,
and preservation of the requisite data through closure. No physical parameter
or schedule is inferred from the contact. All loops range over types and order
relations, not selected physical inputs.
"""
from itertools import product
from collections import Counter
from pathlib import Path

types=('zero','interior','unit')
def opposite(t):
    return {'unit':'zero','zero':'unit','interior':'interior'}[t]

def inlet_orders(a1,a3):
    """Order of P1 and P3 affinity, including equality."""
    if a1==a3=='interior':
        return ['<','=','>']
    if a1==a3:
        return ['=']
    return ['<'] if types.index(a1)<types.index(a3) else ['>']

def levels(a1,a3,order):
    """All ties and strict inequalities of S_A=X+Y,S_B=X,S_C=0,S_D=Y."""
    if a1==a3=='zero':
        return ['ABCD']
    if a1=='zero':
        return ['BC','AD']
    if a3=='zero':
        return ['CD','AB']
    return {'<':['C','B','D','A'],'=':['C','BD','A'],'>':['C','D','B','A']}[order]

def test():
    counts=Counter()
    table=['a1\ta2\ta3\ta4\ta1_vs_a3\tstress_low_to_high\tflippers\todd_seams\tsecond_flux_via']
    for a1,a2,a3,a4 in product(types,repeat=4):
        for order in inlet_orders(a1,a3):
            ranks=levels(a1,a3,order)
            assert sorted(''.join(ranks))==sorted('ABCD')
            # Each cut groups all stresses <= threshold, then all strictly higher.
            for split in range(len(ranks)+1):
                high=set(''.join(ranks[split:]))
                odd=[str(k+1) for k,(i,j) in enumerate(('AB','DC','AD','BC'))
                     if (i in high)!=(j in high)]
                assert not ('1' in odd and '4' in odd)
                assert not (('B' in high) and ('A' not in high))
                assert not (('B' not in high) and ('C' in high))
                exit_B=opposite(a4) if '4' in odd else a4
                exit_D=opposite(a2) if '2' in odd else a2
                via_B='zero' not in (a1,exit_B)
                via_D='zero' not in (a3,exit_D)
                route=('B' if via_B else '')+('D' if via_D else '')
                if a2==a4=='zero':
                    counts['two zero exits']+=1
                    assert via_B==('B' in high and 'C' not in high)
                    assert via_D==('D' in high and 'C' not in high)
                    assert (route=='B')==(order=='>' and 'D' not in high and 'B' in high)
                    if route=='B':
                        counts['two zero exits, B only']+=1
                        assert set(odd)=={'3','4'} and high==set('AB')
                        assert order!='='
                if order=='=' and a2==a4:
                    # Equal endpoint types suffice for support, including independently
                    # unequal values within the interior.
                    counts['matched inlet, matched exit type']+=1
                    assert via_B==via_D and (('B' in high)==('D' in high))
                if a1==a2==a3==a4=='interior':
                    assert via_B and via_D
                counts['all cuts']+=1
                table.append('\t'.join((a1,a2,a3,a4,order,'<'.join(ranks),
                                        ''.join(sorted(high)) or '-',','.join(odd) or '-',route or '-')))
    print('Test 1 conditional pulse checks across ordinal cases:',dict(counts))
    return '\n'.join(table)+'\n'

if __name__=='__main__':
    report=test()
    output=Path(__file__).with_name('pulse.tsv')
    if output.exists():
        assert output.read_text()==report
