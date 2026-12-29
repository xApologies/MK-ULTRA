"""ER112. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from itertools import product
from hashlib import sha256
from contextlib import redirect_stdout
import json, io, runpy, sys

import response112, schedule112, boundary112, inverse112
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER112_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER112_page']) for r in refs)==set(range(1,14)) and len(refs)==81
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
    print('PASS R01 witness and R10 inputs match the source index. R10 assertions passed. 81 source entries.')
    return r10['ep']


def closure():
    # Sign product around the cycle and conditional identification of a
    # single edge sign from its three companions.
    seen={}
    for a,b,c,d in product((-1,1),repeat=4):
        p1,p2,p3,p4=(a*b,d*c,a*d,b*c)
        assert p1==p2*p3*p4
        assert seen.setdefault((p2,p3,p4),p1)==p1
    assert len(seen)==8
    # Clipping at 0,1 and testing at theta. Weak order labels only.
    n=0
    for zero,one,z,theta in inverse112.weak_orders(4):
        if zero<theta<=one:
            assert (max(zero,min(one,z))>=theta)==(z>=theta)
            n+=1
    print('PASS sign products for 16 site configurations and threshold clipping for',n,'admissible weak orders.')
    # Seam graph with one turn per host. The second B turn is a
    # parallel edge from P1 to P4. Arbitrary integer signed traversals
    # have at most the displayed ranks, even before admissibility.
    E=('14','42','23','31')
    def nullity(vertices,edges):
        return len(edges)-boundary112.rank(boundary112.incidence(vertices,edges))
    assert nullity('ABC',('AB','BC'))==0
    assert nullity('1234',E)==1
    assert nullity('1234',E+('14',))==2
    for keep in product((False,True),repeat=4):
        graph=E+tuple(e for e,flag in zip(E,keep) if flag)
        assert nullity('1234',graph)==1+sum(keep)
    print('PASS signed cycle bounds. Path 0, square 1, square retaining both B turns 2.')


def main():
    if not __debug__:raise RuntimeError('Use normal Python with assertions enabled.')
    boundary112.verify(check_inputs())
    inverse112.verify()
    response112.verify()
    schedule112.verify()
    closure()
    print('All ER112 checks passed. No physical activation, occupancy sequence, calibration or witness assumed.')


if __name__=='__main__':main()
