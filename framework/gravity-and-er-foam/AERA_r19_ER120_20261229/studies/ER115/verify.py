"""ER115. Re-run from the extracted directory. Python 3.9+, no third-party imports."""
from pathlib import Path
import csv
from hashlib import sha256
from contextlib import redirect_stdout
import json, io, runpy

import turns115, history115, profiles115, witness115, compatible115
ROOT=Path(__file__).resolve().parent

def check_inputs():
    with (ROOT/'ER115_sources.tsv').open(encoding='utf-8') as inf:
        refs=list(csv.DictReader(inf,delimiter='\t'))
    assert set(int(r['ER115_page']) for r in refs)==set(range(1,15)) and len(refs)==93
    for file in ('contact.json','R10_verifier.py.txt',*[f'records/R{n}.md' for n in ('01','05','10','32','33','34')]):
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
    # These are tests of retained text. They do not re-execute the old experiment.
    from ast import literal_eval
    r32=(ROOT/'records/R32.md').read_text(encoding='utf-8').splitlines()
    r33=(ROOT/'records/R33.md').read_text(encoding='utf-8')
    r34=(ROOT/'records/R34.md').read_text(encoding='utf-8')
    assert literal_eval(r32[40].split(chr(96))[1])=={2:2880}
    assert literal_eval(r32[44])==[] and 'can discriminate' in r32[48]
    assert 'shared-boundary gradient failed' in r33
    assert 'could not distinguish any' in r34 and '20/20' in r34
    print("PASS source consistency audit. R32 reports 2 classes in all 2,880 cases. R34 reports 20/20 network distinctions. No historical run reproduced.")
    return r10


def main():
    if not __debug__:raise RuntimeError('Enable Python assertions.')
    r10=check_inputs()
    witness115.verify(r10)
    compatible115.verify()
    turns115.verify()
    profiles115.verify(r10)
    history115.verify()
    print('All finite ER115 checks passed. No T0 generator, activated ER link or transfer was assigned.')


if __name__=='__main__':main()
