"""Reproduce ER109 with Python 3.9+ and no external libraries.

All tests are finite implications under the assumptions in the note.
No physical generator family, coefficient, or event is chosen here.
"""
import csv
import hashlib
import io
import json
import itertools
from pathlib import Path
from collections import Counter
from contextlib import redirect_stdout
import runpy
import sys
import seam, incidence, incidence_inverse, joint_checks, pushout

ROOT = Path(__file__).resolve().parent

def register():
    with (ROOT/'ER109_sources.tsv').open(encoding='utf-8') as f:
        refs = list(csv.DictReader(f, delimiter='\t'))
    assert {int(r['ER109_page']) for r in refs} == set(range(1,13))
    for filename in ('contact.json','R10_verifier.py.txt'):
        h = hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()
        assert any(r['file_SHA256'] == h for r in refs)
    record = json.loads((ROOT/'contact.json').read_text())
    assert record['construction']['fusion_relation_nonempty']
    assert record['construction']['shared_state_label']=='N'
    assert record['construction']['identifications']==['l_12 ~ r_11']
    for host in 'AB':
        matrix=record['input_'+host]['matrix']
        labels = {str(i)+str(j): c for i,row in enumerate(matrix) for j,c in enumerate(row)}
        assert set(labels)==set(seam.SITES)
        assert all(v==('N' if k in seam.NULL[host] else 'E') for k,v in labels.items())
    # Execute only the included R10 script, checked against the cited digest.
    # Chart convention A,B,C,D is NW,NE,SE,SW. R10 numbers ports by incidence.
    with redirect_stdout(io.StringIO()):
        r10=runpy.run_path(str(ROOT/'R10_verifier.py.txt'))
    rename={'q11':'A','q12':'B','q22':'C','q21':'D'}
    assert {rename[s.name]:s.chirality for s in r10['s2'].values()} == dict(A='L',B='R',C='L',D='R')
    reg=[]
    for i,(p,a,ia,b,ib) in enumerate(r10['ep'],1):
        assert p=='p'+str(i) and ia==ib
        reg.append((rename[a],rename[b],ia))
    assert tuple(reg)==seam.EDGES
    assert len(r10['cp'])==12
    print('PASS R01 labels, contact and nonempty record. R10 assertions and four registered pairs match.')
    print('PASS',len(refs),'source index entries. R01 and R10 file digests match the index.')

def midpoint():
    # Component order (q,u,v,r). Each row gives the formal coefficients of
    # unknown transfers d,e. Compute twice the midpoint to keep exact integers.
    edges=((0,1),(0,2),(1,3),(2,3))
    twice=tuple(tuple(int(i in edge) for i in range(4)) for edge in edges)
    changes=((-1,-1),(1,0),(0,1),(0,0))
    def mul(M,vector):
        return tuple(sum(a*b for a,b in zip(row,vector)) for row in M)
    signals = tuple(mul(twice,coeff) for coeff in zip(*changes))
    assert signals == ((0,-1,1,0),(-1,0,0,1))
    assert tuple(zip(*signals))[2:]==((1,0),(0,1))
    assert incidence.rank(twice)==3
    alt=(1,-1,-1,1)
    assert mul(twice,alt)==(0,0,0,0) and sum(alt)==0
    print('PASS White model only. Twice the changes in (qu,qv,ur,vr) for formal d and e:',signals)
    print('PASS inverse on the restricted two-transfer family. Full midpoint matrix rank 3 with alternating kernel.')

def phase_subsets(write=False):
    signs=('u+','u-','v+','v-')
    rows=[]
    totals=Counter()
    for mask in itertools.product((0,1),repeat=4):
        family=[s for bit,s in zip(mask,signs) if bit]
        support=sorted(set(d[0] for d in family))
        tiles=','.join(support) or 'none'
        rows.append((*mask,tiles,int(len(support)==1),int(len(family)==1)))
        totals[tiles]+=1
    assert totals=={'none':1,'u':3,'v':3,'u,v':9}
    assert sum(row[-2] for row in rows)==6 and sum(row[-1] for row in rows)==4
    buf=io.StringIO()
    t=csv.writer(buf,delimiter='\t',lineterminator='\n')
    t.writerow((*signs,'support','one_tile','one_signed_move'))
    t.writerows(rows)
    path=ROOT/'phase_subsets.tsv'
    if write:path.write_bytes(buf.getvalue().encode())
    assert path.read_text()==buf.getvalue()
    print('PASS phase_subsets.tsv',sorted(totals.items()))

def main():
    if not __debug__:raise RuntimeError('Run without optimization.')
    register()
    pushout.test()
    seam.verify()
    incidence.check()
    incidence_inverse.verify()
    midpoint()
    phase_subsets('--table' in sys.argv)
    joint_checks.verify()
    print('ER109 finite checks complete. The physical occurrence-to-generator assignment remains open.')

if __name__=='__main__':main()

