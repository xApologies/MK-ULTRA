"""ER111. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from itertools import permutations, product
from hashlib import sha256
from contextlib import redirect_stdout
from collections import Counter
import json, io, runpy, sys

import response, partition111, incidence111, descent
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER111_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER111_page']) for r in refs)==set(range(1,13)) and len(refs)==70
    for file in ('contact.json','R10_verifier.py.txt'):
        digest=sha256((ROOT/file).read_bytes()).hexdigest()
        assert any(r['file_SHA256']==digest for r in refs)
    record=json.loads((ROOT/'contact.json').read_text())
    assert record['construction']['identifications']==['l_12 ~ r_11']
    assert record['construction']['shared_state_label']=='N'
    assert record['interface']['contact_satisfied'] and record['relative_orientation']['mirror_related']
    assert record['input_A']['matrix']==[['E','N'],['N','E']]
    assert record['input_B']['matrix']==[['N','E'],['E','N']]
    with redirect_stdout(io.StringIO()):
        r10=runpy.run_path(str(ROOT/'R10_verifier.py.txt'))
    assert len(r10['cp'])==12
    assert {s.name:s.chirality for s in r10['s2'].values()}==dict(q11='L',q12='R',q22='L',q21='R')
    print('PASS R01 witness and R10 inputs match the source index. R10 assertions passed. 70 source entries.')
    return r10['ep']


def return_table(write=False):
    """Independent constructive check of the 16 support partitions on p.6.
    Match each of a host's two nulls to its two occupied partners in either order.
    Keep the original tagged chart. This neither assigns weights nor activates a path.
    """
    hosts=tuple(descent.PORTS)
    assert hosts==tuple('ABCD')
    occ={h:tuple(s for s in descent.SITES if s not in descent.PORTS[h]) for h in hosts}
    rows=[]
    seen=set()
    for bits in product((0,1),repeat=4):
        x=dict(zip(hosts,bits))
        classes=[]
        successor={}
        for i,(a,b,j) in enumerate(descent.SEAMS,1):
            pair=[]
            for h in (a,b):
                p=(h,descent.PORTS[h][j])
                s=(h,occ[h][j^x[h]])
                assert sum(m!=n for m,n in zip(p[1],s[1]))==1
                assert p not in successor and s not in successor
                successor[p]=s
                successor[s]=p
                pair.append(''.join(s))
            classes.append('+'.join(pair))
        assert len(successor)==16
        assert all(successor[successor[p]]==p for p in successor)
        b0=('B','00')
        corner=successor[b0]
        seen.add(tuple(classes))
        rows.append((*classes,''.join(corner),''.join(successor[corner])))
    assert len(seen)==16
    assert Counter(r[4] for r in rows)=={'B01':8,'B10':8}
    buf=io.StringIO()
    output=csv.writer(buf,delimiter='\t',lineterminator='\n')
    output.writerow(('P1_occupied_class','P2_occupied_class','P3_occupied_class','P4_occupied_class',
                     'first_from_B00','second_from_B00'))
    output.writerows(rows)
    path=ROOT/'local_returns.tsv'
    if write:path.write_bytes(buf.getvalue().encode())
    assert path.read_text()==buf.getvalue()
    print('PASS independent construction of all 16 return partitions. local_returns.tsv reproduced.')

def one_step():
    # N.7a comparison on the four seed pairs. Sets describe WHERE an argument
    # could differ. They do not assign any actual states/effects at P1.
    H=tuple('ABCD')
    E=tuple((a,b) for a,b,_ in descent.SEAMS)
    count=0
    for changed in (set(),{'A'},{'B'},{'A','B'}):
        for points in product((False,True),repeat=4):
            gate_args_differ={i for i,(a,b) in enumerate(E) if a in changed or b in changed}
            # Permit an independent difference in P1's relative orientation.
            for extra in (set(),{0}):
                can_change=gate_args_differ|extra
                diff={i for i,b in enumerate(points) if b}
                if diff<=can_change:
                    assert 1 not in diff # index 1 is P2
                    if not changed and not extra:assert not diff
                    count+=1
    print('PASS one-step locality. P2 stays fixed under the stated input restriction.')
    # Direct P1 test. Keep two formal input symbols. Pair (coefficient,constant)
    # denotes an affine map of one symbol, derived from the exact complement.
    for p,q in product((0,1),repeat=2):
        def expr(bit):return (1,0) if not bit else (-1,1)
        a,c=expr(p)
        b,d=expr(q)
        # Solve a*x+c=b*y+d directly for y.
        assert (a*b,(c-d)*b)==expr(p^q)
    print('PASS P1 post-affinity equality exactly requires identical inputs at equal parity and complementary inputs otherwise.')
    # Pure restrictions must be unions of classes to be reconstructed
    # by a boolean answer on the observed input.
    targets=('u','v')
    for merged in (True,False):
        info=dict(zip(targets,(0,0) if merged else (0,1)))
        outcomes={tuple(z for z in targets if test[info[z]]) for test in product((0,1),repeat=2)}
        assert outcomes==({(),('u','v')} if merged else {(),('u',),('v',),('u','v')})
    print('PASS a common Boolean test on identical inputs cannot isolate one corner.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    ep=check_inputs()
    incidence111.verify(ep)
    descent.verify(ep)
    partition111.verify()
    return_table('--table' in sys.argv)
    one_step()
    response.verify()
    print('ER111 finite and symbolic checks complete. No physical generator, coefficient or first visit was assigned.')

