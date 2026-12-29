"""ER126. Offline replay with the standard library and assertions enabled."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
import io,json,csv,runpy
import restrict126,boundary126,history126,descent126
ROOT=Path(__file__).resolve().parent
PIN='97b4b6cc9476ea427347312d66c4a4512e3d8772'

def verify_index():
    with (ROOT/'ER126_sources.tsv').open(encoding='utf-8') as f:
        refs=list(csv.DictReader(f,delimiter='\t'))
    assert len(refs)==85
    assert {int(r['ER126_page']) for r in refs}==set(range(1,13))
    for r in refs:
        assert r['link'].startswith('https://github.com/xApologies/MK-ULTRA/blob/'+PIN+'/')
        assert int(r['last_line'])>=int(r['first_line'])>0
        assert r['link'].endswith('#L'+r['first_line']+'-L'+r['last_line'])
    originals=sorted((ROOT/'records').glob('*'))
    assert len(originals)==16
    for p in originals:
        buf=p.read_bytes()
        matches=[r for r in refs if r['file_SHA256']==sha256(buf).hexdigest()]
        assert matches and all(int(r['last_line'])<=len(buf.splitlines()) for r in matches),p
    print(f'PASS {len(refs)} references on 12 pages. All 16 bundled source documents match the indexed digests.')
def checks():
    with redirect_stdout(io.StringIO()):
        d=[runpy.run_path(str(ROOT/'records'/('R%02d_verifier.py.txt'%i))) for i in (5,6,7,10)]
    print('PASS Original R05, R06, R07 and R10 verifiers.')
    data=json.loads((ROOT/'records'/'contact.json').read_text(encoding='utf-8'))
    charts=list(restrict126.check(data,*d))
    assert [t[0] for t in charts]==['AB','ABCD']
    for chart in charts:dist=boundary126.check(*chart)
    history126.check(d[-1],dist)
    descent126.check()
    print('All ER126 comparisons passed. No physical update, mark assignment or coefficient inferred.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions.")
    verify_index()
    checks()

