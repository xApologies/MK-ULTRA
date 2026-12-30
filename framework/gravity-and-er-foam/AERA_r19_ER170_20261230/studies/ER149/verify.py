"""ER149 offline replay. Use python -I -B -X utf8 verify.py. Python standard library."""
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
    rows=list(csv.DictReader((base/'ER149_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER149_page']) for r in rows)==set(range(1,13))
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
    for s in (base/'ER149_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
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
                section=(base/'ER149_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')




def native():
    from urllib.parse import unquote
    import sqlite3
    rows=list(csv.DictReader((base/'sql_sources.tsv').open(encoding='utf8'),delimiter='\t'))
    assert [r['series'] for r in rows]==['R43','R47']
    for r in rows:
        p=base/r['file']
        data=p.read_bytes()
        assert sha(data)==r['sha256'] and sha1(b'blob %d\0'%len(data)+data).hexdigest()==r['git_blob']
        prefix='https://github.com/xApologies/MK-ULTRA/blob/'+pin+'/'
        assert r['link'].startswith(prefix)
        if len(sys.argv)==2:
            assert (Path(sys.argv[1])/unquote(r['link'][len(prefix):])).read_bytes()==data
        db=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
        try:
            db.execute('pragma trusted_schema=off')
            assert db.execute('pragma quick_check').fetchone()==('ok',)
            if r['series']=='R43':
                gates=list(db.execute('select * from watcher_criteria order by 1'))
                assert [g[1] for g in gates]==['ancestry','chirality','invariant','typing','operative_admissibility','minimal_extra_structure']
            else:
                stages=list(db.execute('select * from bridge_steps order by 1'))
                assert [s[3].split('/')[-1] for s in stages]==['chart_lift_realization','bandwidth_pullback','portal_generator','portal_admissibility','path_category']
                assert 'choose/identify operative lift' in stages[2][2]
                assert all(i[3]==j[1] for i,j in zip(stages,stages[1:]))
        finally:db.close()
    print('PASS SQL. R43 six Watcher criteria. R47 five bridge steps require an operative lift at step 3.')
    def qmo(glob):
        f,=(base/'qmo').glob(glob)
        return f
    c=load('records/contact.json')
    assert set(c['operative_layer'])=={'bandwidth_condition','resolution_role'}
    assert c['construction']['shared_state_label']=='N'
    assert c['construction']['identifications']==['l_12 ~ r_11']
    r7file=base/'records'/'R07_verifier.py.txt'
    with redirect_stdout(io.StringIO()):r=runpy.run_path(str(r7file))
    fiber={x for x in r['A']+r['B'] if r['qrep'](x)==r['q']}
    assert fiber=={r['a_star'],r['b_star']}
    assert r['M_Q'](r['q'])==r['q'] and all(r['M_raw'](x) in fiber-{x} for x in fiber)
    assert sum(r['M_raw'](x)==x for x in fiber)==0
    assert json.loads(qmo('R08_READOUT*').read_text())['maps']['R3_full']['retains']==['ordered_source_images','chirality_profile','seam','witness','provenance']
    print('PASS Contact. Two registered null tags. Neither is a mirror-fixed representative.')
    data=json.loads(qmo('COUNTEREXAMPLE*').read_text(encoding='utf8'))
    a,b=data['fine_lineages'].values()
    assert {k for k in a if a[k]!=b[k]}=={'history','history_token'}
    print('PASS CE-RW-001. Equal core fields and endpoints. Different History words and tokens.')
    rows=list(csv.DictReader(qmo('PORTAL_TRANSACTION*').open(encoding='utf8')))
    assert len(rows)==len({r['state_id'] for r in rows})==296
    assert all(r['full_portal_transaction_success']=='BLOCKED_BY_UNRESOLVED_REQUIRED_FIELDS' for r in rows)
    assert all(all(r[x].startswith('UNRESOLVED') for x in ['basin_distribution','invariant_residue']) and
               all(r[x].startswith('PARTIAL') for x in ['bandwidth_required','closure_target']) for r in rows)
    print('PASS E012. All 296 separate fixture records report unresolved required fields.')
if __name__=='__main__':
    if len(sys.argv)>2:raise SystemExit('usage: verify.py [materialized source root]')
    index()
    native()
    for name in ('roles149','gate149','order149'):
        old=sys.argv[:]
        try:
            sys.argv=[name]
            runpy.run_path(str(base/(name+'.py')),run_name='__main__')
        finally:sys.argv=old
    print('PASS ER149. These checks do not assert the existence of a P1 event.')

