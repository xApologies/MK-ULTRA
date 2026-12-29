"""ER119. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from hashlib import sha256
from contextlib import redirect_stdout
import json, io, runpy

import support119, boundary119, root119, controls119, identity119, array119
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER119_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER119_page']) for r in refs)==set(range(1,14)) and len(refs)>=12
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
    print('PASS R01 witness and R10 inputs match the source index. R10 assertions passed. All report pages referenced.')
    assert record['interface']['boundary_eligible'] and record['interface']['label_compatible']
    assert record['construction']['fusion_relation_nonempty'] and not record['construction']['empty_set_mutated']
    assert record['formal_result']['physical_realization']=='NOT_CLAIMED'
    assert r10['ep']==[('p1','q11',0,'q12',0),('p2','q21',0,'q22',0),('p3','q11',1,'q21',1),('p4','q12',1,'q22',1)]
    return r10

def main():
    if not __debug__:raise RuntimeError('Enable assertions.')
    r10=check_inputs()
    identity119.verify(r10)
    support119.verify()
    root119.verify()
    boundary119.verify()
    controls119.verify()
    array119.verify()
    print('All ER119 checks passed. No T4 choice, physical attachment or new coefficient was assigned.')
if __name__=='__main__':main()
