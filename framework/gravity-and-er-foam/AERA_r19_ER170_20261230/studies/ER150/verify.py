"""ER150 offline replay. Use python -I -B -X utf8 verify.py. Python standard library."""
import csv,json,runpy,sys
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
    rows=list(csv.DictReader((base/'ER150_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER150_page']) for r in rows)==set(range(1,13))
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
    for s in (base/'ER150_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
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
                section=(base/'ER150_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')





def native():
    def qmo(glob):
        f,=(base/'qmo').glob(glob)
        return f.read_text(encoding='utf-8')
    c=load('records/contact.json')
    assert set(c['operative_layer'])=={'bandwidth_condition','resolution_role'}
    assert c['construction']['shared_state_label']=='N'
    assert c['construction']['identifications']==['l_12 ~ r_11']
    assert c['formal_result']['physical_realization']=='NOT_CLAIMED'
    assert json.loads(qmo('R08_READOUT*'))['maps']['R3_full']['retains']==['ordered_source_images','chirality_profile','seam','witness','provenance']
    assert 'R_ij = (basin_i, basin_j, H_ij, provenance_ij)' in qmo('*NETWORK_R34*')
    assert 'a,b,R[a,b],R[b,a]' in qmo('08_CHROMATIC*')
    assert '144 oriented local adjacency edges' in qmo('R37_T2*')
    assert 'p=(id_p,x,ell,y,h_p)' in qmo('R47_TORUS*')
    assert '(O,G) -> (Y,G) -> (G,G) -> (B,G)' in qmo('R61_MULTI*')
    print('PASS Registered null and contact scope, R08 ordered fields, R34 edge, ordered lift, R37 adjacency, R47 portal and R61 route.')
    from byte150 import act
    path=[('O','G'),('Y','G')]
    assert [act((True,False),s) for s in path]==[('G','O'),('G','Y')]
    assert [act((False,True),s) for s in path]==[('B','Y'),('G','Y')]
    print('PASS R61 example. Same final pair under reversal and complement, different starting pairs.')
if __name__=='__main__':
    if len(sys.argv)>2:raise SystemExit('usage: verify.py [materialized source root]')
    index()
    native()
    for name in ('mirror150','relations150','byte150','closure150'):
        old=sys.argv[:]
        try:
            sys.argv=[name]
            runpy.run_path(str(base/(name+'.py')),run_name='__main__')
        finally:sys.argv=old
    print('PASS ER150. These checks do not assert the existence of a P1 event.')

