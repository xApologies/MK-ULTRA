"""ER143 offline replay. Use python -B -X utf8 verify.py. Standard library only."""
import csv,io,json,runpy,sys
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256,sha1
from pathlib import Path
from urllib.parse import quote
base=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(base))
import contact127,crossings
pin='075e32a6f5307dc493aa98c09cd217384c6545f4'
def load(s):return json.loads((base/s).read_text(encoding='utf-8'))
def sha(b):return sha256(b).hexdigest()
def index():
    rows=list(csv.DictReader((base/'ER143_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER143_page']) for r in rows)==set(range(1,13))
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
    for s in (base/'ER143_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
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
                section=(base/'ER143_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')
def native():
    with redirect_stdout(io.StringIO()):
        r7,r10,r9=[runpy.run_path(str(base/'records'/file)) for file in ('R07_verifier.py.txt','R10_verifier.py.txt','R09_ROUTE_HOLONOMY_VERIFIER.py')]
    R=load('records/contact.json')
    for t in contact127.build(R,r7,r10):
        s,z=t.pi['A',0,0,0],t.pi['A',1,1,0]
        assert {s,z,t.u,t.v}<=t.F and t.q not in t.F
        assert s!=z and t.u!=t.v and t.q==frozenset({('A',0,1,0),('B',0,0,0)})
        assert len(t.u)==len(t.v)==1 and not any(t.G[x]&t.F for x in t.F)
    examples=[r9[k] for k in ['x','y1','y2','yloop','dm','x_ab','x_ba']]
    counts=[len({r9['read_R'+j](x) for x in examples}) for j in '0123H']
    assert counts==[1,1,1,2,7]
    print('PASS Original R07, R10 and R09 verifiers. Seven R09 records yield',counts,'distinct readings at R0, R1, R2, R3, RH.')
    for f in ['test_s37.py','test_ancestry.py']:
        runpy.run_path(str(base/f),run_name='__main__')
def controls():
    # A fixed ledger, two compatible output tokens, distinct causes and same observation.
    log=(('carry','e1'),('form','e2'))
    origins={e:(i,op) for i,(op,e) in enumerate(log,1)}
    find=lambda H,e:[(i,op) for i,(op,t) in enumerate(H,1) if e is None or t==e]
    assert len(find(log,None))==2
    for e in origins:
        assert find(log,e)==find(log+(('later','e3'),),e)==[origins[e]]
    # A stratum move also appears in the orbit-move list. Merge only matching IDs.
    def decode(rows):
        d={}
        for i,event in rows:
            if i in d and d[i]!=event:raise ValueError('conflicting copies')
            d[i]=event
        if set(d)!=set(range(1,len(d)+1)):raise ValueError('position gap')
        return tuple(d[i] for i in sorted(d))
    from itertools import product
    count=0
    for n in range(7):
        for seq in product('FOS',repeat=n):
            records=list(enumerate(seq,1))
            layers=[[r for r in records if r[1] in subset] for subset in ('F','OS','S')]
            assert decode(sum(layers,[]))==seq
            for g in 'FOS':
                assert (seq+(g,))[:-1]==seq and (seq+(g,))[-1]==g
                projection=lambda h:tuple(x for x in h if x=='O')
                assert projection(seq+(g,))==projection(seq)+((g,) if g=='O' else ())
            count+=1
    assert count==1093
    for bad in [[(1,'O'),(1,'S')],[(2,'F')]]:
        try:decode(bad)
        except ValueError:pass
        else:raise AssertionError('invalid layer log')
    print('PASS Two-output ledger, position lookup, exact one-event split and',count,'layered words through six events. Gaps and contradictory duplicate entries rejected.')
    assert crossings.run().encode()==(base/'mask_tests.tsv').read_bytes()
    print('PASS 7,776 paired starts. Conditional tests only. No coefficient, mask or event adopted at P1.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    index()
    native()
    controls()
