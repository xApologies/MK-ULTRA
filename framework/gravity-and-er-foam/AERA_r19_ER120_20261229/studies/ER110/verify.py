"""ER110. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from itertools import permutations, product
from hashlib import sha256
from contextlib import redirect_stdout
from collections import Counter
import json, io, runpy, sys

import prime, frame, register110
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER110_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER110_page']) for r in refs)==set(range(1,13)) and len(refs)==74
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
    print('PASS R01 witness and R10 inputs match the source index. R10 assertions passed. 74 source entries.')
    return r10['ep']

def words(write=False):
    """List every no-repeat structural word. The endpoint register forgets order."""
    E=(1,2,3,4)
    rows=[]
    def show(w):return ' '.join('P'+str(i) for i in w) or 'empty'
    def partition(w):return frozenset(w)
    W=[w for n in range(5) for w in permutations(E,n)]
    assert Counter(map(len,W))=={0:1,1:4,2:12,3:24,4:24}
    faces=set()
    for w in W:
        S=partition(w)
        todo=sorted(set(E)-S)
        rows.append((show(w),show(sorted(S)),16-len(S),show(todo),show(e for e in todo if e in (1,4))))
        for a,b in permutations(todo,2):
            left,right=w+(a,b),w+(b,a)
            assert left in W and right in W and left!=right
            assert partition(left)==partition(right)
            faces.add((S,partition(left)))
    assert len(faces)==24
    buf=io.StringIO()
    writer=csv.writer(buf,delimiter='\t',lineterminator='\n')
    writer.writerow(('exact_word','installed_set','point_count','remaining_contacts','remaining_B_contacts'))
    writer.writerows(rows)
    path=ROOT/'register_words.tsv'
    if write:path.write_bytes(buf.getvalue().encode())
    assert path.read_text()==buf.getvalue()
    print('PASS all 24 register faces have two distinct order words over the same endpoint.')
    print('PASS register_words.tsv reproduces all 65 structural words. No event probabilities assigned.')

def first_site():
    """Conditional descent criterion, all assignments on four example records.
    u and v are visit marks. No physical transition is declared.
    """
    marks=('u','v','u','v')
    count=0
    for p in product(range(4),repeat=4):
        constant=all(p[i]!=p[j] or marks[i]==marks[j] for i in range(4) for j in range(4))
        recovered=any(all(g[p[i]]==marks[i] for i in range(4)) for g in product('uv',repeat=4))
        assert constant==recovered
        count+=1
    assert count==256
    # Distinguish no admitted execution, no visit, simultaneous, and alternatives.
    records=(frozenset(),frozenset('u'),frozenset('v'),frozenset('uv'))
    options=[frozenset(x for bit,x in zip(bits,records) if bit)
             for bits in product((0,1),repeat=4) if any(bits)]
    assert len(options)==15
    count=0
    for family in ((),)+tuple(product(options,repeat=2)):
        for site in 'uv':
            predicted=bool(family) and all(L=={frozenset([site])} for L in family)
            observed=bool(family) and all(set(outcomes)=={frozenset([site])}
                                          for outcomes in product(*family))
            assert predicted==observed
        count+=1
    print('PASS readout factorization for 256 four-record maps and first-site test for',count,'families, including the empty family.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python without optimization.')
    ep=check_inputs()
    prime.verify()
    register110.verify(ep)
    words('--table' in sys.argv)
    frame.verify()
    first_site()
    print('ER110 complete. Conditional structural results only. No physical event at the contact was assumed.')

