"""ER146 offline replay. Use python -B -X utf8 verify.py. Standard library only."""
import csv,io,json,runpy,sys
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256,sha1
from pathlib import Path
from urllib.parse import quote
base=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(base))
if not __debug__:raise ValueError("Run without -O")
pin='075e32a6f5307dc493aa98c09cd217384c6545f4'
def load(s):return json.loads((base/s).read_text(encoding='utf-8'))
def sha(b):return sha256(b).hexdigest()
def index():
    rows=list(csv.DictReader((base/'ER146_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER146_page']) for r in rows)==set(range(1,13))
    bundled=load('bundled.json')
    full={v:(base/k).read_bytes() for k,v in bundled.items()}
    blobs=load('github_blobs.json')
    wanted={}
    for r in rows:
        p=r['repository_path']
        lo,hi=map(int,[r['first_line'],r['last_line']])
        assert 0<lo<=hi
        assert r['link']=='https://github.com/xApologies/MK-ULTRA/blob/'+pin+'/'+quote(p,safe='/')+f'#L{lo}-L{hi}'
        if p in full:
            b=full[p]
            assert sha(b)==r['file_SHA256'] and hi<=len(b.splitlines())
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
        else:wanted.setdefault(p,set()).update(range(lo,hi+1))
    included={r['repository_path'] for r in rows}
    assert included==set(blobs) and set(full)<=included
    spans={}
    for s in (base/'ER146_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
        if not s:continue
        if s.startswith('SOURCE  '):p=s[8:];spans[p]=set()
        else:
            number,content=s.split('\t',1)
            assert int(number) not in spans[p]
            spans[p].add(int(number))
    assert spans==wanted
    print('PASS',len(rows),'references across 12 pages,',len(full),'complete originals,',sum(map(len,spans.values())),'indexed lines from',len(spans),'excerpt sources.')
    if len(sys.argv)==2:
        checkout=Path(sys.argv[1])
        for p in sorted(included):
            b=(checkout/p).read_bytes()
            assert all(r['file_SHA256']==sha(b) for r in rows if r['repository_path']==p)
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
            if p in spans:
                lines=b.decode('utf-8').replace('\r\n','\n').split('\n')
                section=(base/'ER146_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')


def records():
    import subprocess
    from itertools import permutations
    from collections import defaultdict
    with redirect_stdout(io.StringIO()):
        a,b=[runpy.run_path(str(base/'records'/f'R{i}_verifier.py.txt')) for i in ['07','10']]
    import contact127
    r=load('records/contact.json')
    assert r['operative_layer']['bandwidth_condition']=='fusion generator/operator word must be available in active A_B'
    assert r['relative_orientation']['symbol']=='rho_star' and r['relative_orientation']['mirror_related']
    assert load('qmo/R01_MACHINE_STATE.json')['operator']['operative_depends_on_bandwidth']
    for t in contact127.build(r,a,b):
        assert t.q==frozenset({('A',0,1,0),('B',0,0,0)})
        assert t.q not in t.F and {t.u,t.v}<=t.F and t.u!=t.v
    card=load('qmo/CRD_STATE_SCHEMA_v1_0.json')
    assert 'bandwidth' in card['state_fields'] and 'witnessed' in card['event_rule']
    assert sha((base/'qmo/Test_1.txt').read_bytes())==load('qmo/PHASE_IV_TEST1_RECEIPT.json')['text_sha256']
    data=load('tensor.json')
    bs=next(base.glob('*.npy')).read_bytes()
    assert sha(bs)==data['SHA256'] and sha1(b'blob %d\0'%len(bs)+bs).hexdigest()==data['blob']
    if len(sys.argv)==2:assert (Path(sys.argv[1])/data['repository_path']).read_bytes()==bs
    sig=defaultdict(list)
    for w in permutations('1234'):
        s=''.join(str(int(w.index(i)<w.index(j))) for i,j in ['13','14','24','23'])
        sig[s].append(''.join(w))
    assert len(sig)==14
    assert {k:sorted(v) for k,v in sig.items() if any(h.startswith('14') for h in v)}=={'1101':['1423'],'1100':['1342','1432']}
    assert sig['1101'][0].startswith('14') and '1101'[1]=='1101'[3]
    print('PASS Fixed P1 roles, Test 1 source receipt, tensor, CRD schema and local registration orders.')
    for script in ['compare146.py','stress_modes.py','pulse.py','threshold.py','tile117.py','qmo/CRD_Q3_VERIFIER.py','closure146.py']:
        args=[str(base/'records')] if script=='compare146.py' else []
        if script=='pulse.py':assert (base/'pulse.tsv').is_file()
        proc=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(base/script),*args],check=True,capture_output=True,encoding='utf-8')
        print(script,proc.stdout.strip())
if __name__=='__main__':
    index()
    records()
    print('ER146 PASS. Structural and conditional checks only. No physical mask or movement inferred.')

