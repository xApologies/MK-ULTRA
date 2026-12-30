"""ER137. Offline replay with the standard library and assertions enabled."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
import io,json,csv,runpy
import contact127,portal137
ROOT=Path(__file__).resolve().parent
PIN='075e32a6f5307dc493aa98c09cd217384c6545f4'

def verify_index():
    with (ROOT/'ER137_sources.tsv').open(encoding='utf-8') as f:
        refs=list(csv.DictReader(f,delimiter='\t'))
    assert len(refs)==106
    assert {int(r['ER137_page']) for r in refs}==set(range(1,13))
    for r in refs:
        assert r['link'].startswith('https://github.com/xApologies/MK-ULTRA/blob/'+PIN+'/')
        assert int(r['last_line'])>=int(r['first_line'])>0
        assert r['link'].endswith('#L'+r['first_line']+'-L'+r['last_line'])
    originals=sorted((ROOT/'records').glob('*'))
    assert len(originals)==8
    for p in originals:
        buf=p.read_bytes()
        matches=[r for r in refs if r['file_SHA256']==sha256(buf).hexdigest()]
        assert matches and all(int(r['last_line'])<=len(buf.splitlines()) for r in matches),p
    full={sha256(p.read_bytes()).hexdigest() for p in originals}
    wanted={}
    for r in refs:
        if r['file_SHA256'] not in full:
            wanted.setdefault(r['repository_path'],set()).update(range(int(r['first_line']),int(r['last_line'])+1))
    spans={}
    for line in (ROOT/'ER137_passages.txt').read_text(encoding='utf-8').split(chr(10))[2:]:
        if not line:continue
        if line.startswith('SOURCE  '):
            path=line[8:]
            spans[path]=set()
        else:
            number,source_text=line.split('\t',1)
            assert int(number) not in spans[path]
            spans[path].add(int(number))
    assert spans==wanted and len(spans)==35 and sum(map(len,spans.values()))==1931
    print('PASS The excerpt index covers the 1931 cited lines from the other 35 sources.')
    print(f'PASS {len(refs)} references on 12 pages. All 8 bundled source documents match the indexed digests.')
    hashes={r['repository_path']:r['file_SHA256'] for r in refs}
    blobs=json.loads((ROOT/'github_blobs.json').read_text(encoding='utf8'))
    assert set(hashes)==set(blobs) and len(blobs)==43

def checks():
    with redirect_stdout(io.StringIO()):
        r7,r10=[runpy.run_path(str(ROOT/'records'/('R%02d_verifier.py.txt'%n))) for n in (7,10)]
    print('PASS Original R07 and R10 verifiers.')
    data=json.loads((ROOT/'records'/'contact.json').read_text(encoding='utf-8'))
    charts=list(contact127.build(data,r7,r10))
    assert [t.hosts for t in charts]==['AB','ABCD']
    portal137.check(charts[-1],r7,r10)
    print('All ER137 comparisons passed. No physical generator, admission decision or coefficient selected.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    verify_index()
    checks()
