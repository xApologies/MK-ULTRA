"""ER113. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from hashlib import sha256
from contextlib import redirect_stdout
import json, io, runpy

import register113, tile113, activation113, recovery113, passage113, contrast113
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER113_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER113_page']) for r in refs)==set(range(1,15)) and len(refs)==103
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
    assert len(refs)==2 and len(set(item['repository_path'] for item in refs))==2
    for item in refs:
        source=ROOT/Path(item['repository_path']).name
        assert source.stat().st_size==int(item['bytes'])
        assert sha256(source.read_bytes()).hexdigest()==item['file_SHA256']
    register113.verify(r10)
    tile113.verify()
    activation113.verify()
    recovery113.verify(r10['ep'])
    passage113.verify()
    contrast113.verify()
    print('All ER113 checks passed. The physical activity and authorization of these transfers remain unresolved.')


if __name__=='__main__':main()
