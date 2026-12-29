"""ER114. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from hashlib import sha256
from contextlib import redirect_stdout
import json, io, runpy

import activation114, registered114, gradient114, overlay114, hcontrol114, faces114, source114, rest114
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER114_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER114_page']) for r in refs)==set(range(1,17)) and len(refs)==103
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
    print('PASS R01 witness and R10 inputs match the source index. R10 assertions passed. 103 source entries.')
    return r10


def main():
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    r10=check_inputs()
    with (ROOT/'tensor_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert len(refs)==10 and len(set(item['repository_path'] for item in refs))==10
    for item in refs:
        name=Path(item['repository_path']).name
        if item['role']=='H2 control':
            name={'hchi.npy':'hydrogen_v2_chirality_field.npy','h4.npy':'hydrogen_v2_source_projection_4d.npy'}.get(name,name)
            source=ROOT/'H2'/name
        else:
            source=ROOT/name
        assert source.stat().st_size==int(item['bytes'])
        assert sha256(source.read_bytes()).hexdigest()==item['file_SHA256']
    print('PASS 10 source entries for the tensor, placeholder and archived control files.')
    registered114.verify(r10)
    overlay114.verify()
    faces114.verify()
    rest114.verify()
    gradient114.verify()
    source114.verify()
    activation114.same_threshold()
    hcontrol114.verify()
    print('All ER114 finite checks passed. No Genesis field response or physical activation was assigned.')


if __name__=='__main__':main()
