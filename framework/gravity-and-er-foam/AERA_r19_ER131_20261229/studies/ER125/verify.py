"""Offline ER125 replay. Python 3.10+, UTF-8, assertions enabled, no dependencies."""
from pathlib import Path
import csv,io,runpy,json
from contextlib import redirect_stdout
from hashlib import sha256
import receiver125, square125, admission125

ROOT=Path(__file__).resolve().parent
PIN='97b4b6cc9476ea427347312d66c4a4512e3d8772'
def main():
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    with (ROOT/'ER125_sources.tsv').open(encoding='utf-8') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    assert len(rows)==84
    assert {int(r['ER125_page']) for r in rows}==set(range(1,13))
    for r in rows:
        assert r['link'].startswith('https://github.com/xApologies/MK-ULTRA/blob/'+PIN+'/')
        assert int(r['last_line'])>=int(r['first_line'])>0
        assert r['link'].endswith('#L'+r['first_line']+'-L'+r['last_line'])
    originals=ROOT/'records'
    inputs=list(originals.glob('*'))
    assert len(inputs)==9
    for p in inputs:
        raw=p.read_bytes()
        matching=[r for r in rows if r['file_SHA256']==sha256(raw).hexdigest()]
        assert matching and all(int(r['last_line'])<=len(raw.splitlines()) for r in matching)
    print(f'PASS {len(rows)} references across 12 report pages. All nine embedded source files match indexed whole-file digests.')
    with redirect_stdout(io.StringIO()):
        d=[runpy.run_path(str(originals/('R%02d_verifier.py.txt'%i))) for i in range(7,11)]
    print('PASS Original R07, R08, R09 and R10 verifiers.')
    def read(name):return json.loads((originals/name).read_text(encoding='utf-8'))
    receiver125.check(read('contact.json'),*d[:3],read('R08_READOUT_CONTRACT.json'))
    square125.check(d[-1])
    admission125.check()
    print('All ER125 checks passed. No P1 occupation event, receipt authority or physical coefficient is supplied by the comparisons.')
if __name__=='__main__':main()

