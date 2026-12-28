"""aera cumulative ER75 verification. Run trusted snapshots with Python 3.10+.
--new-only checks the five new records independently. Full replay uses ER70
and its predecessors. --full and --reader are forwarded to the ER70 verifier.
Full replay also requires SciPy. PyMuPDF is required for direct comparison with the new PDF outlines and link annotations.
"""
import argparse, csv, hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
prev = root.parent / 'AERA_r19_ER70_20261228'
pin = 'af381d6b302660b75e53c8768ca1d88e947311431fa994161b9fec595a377de1'
prefixes = {'INDEX.tsv': (13867, '42a965fb3822fb39f7468835a77ddc36989f414faeb413c74f822aaf8f5cc61e'), 'sources/pages.tsv': (58881, '9261952200cb96969992081297449ba71147457ec0247c190ed0a98efa30b1a7'), 'sources/repository_links.tsv': (263452, '008b1e4db297cc19cdf8d75d776d89e7c6e48861f1e062361cd412bcd4f1dd33')}
markers = ['PASS. Five ER71 examples', 'PASS. ER72 checks finite premises', 'PASS. Finite interface checks only', 'PASS. Conditional finite checks only', 'PASS. ER75 five histories']

def check(ok, why):
    if not ok:
        raise ValueError(why)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory(folder):
    manifest = folder / 'SHA256SUMS.txt'
    files = {}
    for path in [folder, *folder.rglob('*')]:
        check(not path.is_symlink() and not getattr(path.lstat(), 'st_file_attributes', 0) & 1024,
              'Unexpected link in snapshot ' + str(path))
        if path.is_file() and path != manifest:
            files[path.relative_to(folder).as_posix()] = sha(path)
    rows = [s.split('  ', 1) for s in manifest.read_text(encoding='utf8').splitlines()]
    check(len(files) == len(rows) and files == {p:h for h,p in rows}, 'Inventory ' + folder.name)
    return sha(manifest)

def table(name):
    with (root/name).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def refs(rows):
    return [(r['record'], r['note_page'], r['original_uri']) for r in rows]

def inspect_pdfs(records, guide, links):
    try:
        import fitz
    except ImportError:
        raise RuntimeError('PyMuPDF required for direct PDF inspection')
    actual, headings = [], []
    for r in records:
        with fitz.open(root/r['document']) as doc:
            check(len(doc) == r['pages'], 'PDF pages ' + r['id'])
            headings.extend((r['id'], str(num), title) for _,title,num in doc.get_toc())
            for i, page in enumerate(doc, 1):
                actual.extend((r['id'], str(i), a['uri']) for a in page.get_links() if 'uri' in a)
    check(headings == [(x['record'], x['page'], x['heading']) for x in guide], 'PDF outline')
    check(actual == links, 'PDF link occurrence or order')
    print('PASS. New PDF outlines and link occurrences match the guides.')

def verify(isolated):
    manifest = inventory(root)
    if not isolated:
        check(inventory(prev) == pin, 'ER70 snapshot mismatch')
    for name,(n,h) in prefixes.items():
        prefix = (root/name).read_bytes()[:n]
        check(hashlib.sha256(prefix).hexdigest() == h, 'Inherited bytes ' + name)
        if not isolated:
            check(prefix == (prev/name).read_bytes(), 'Prior index changed ' + name)
    index = table('INDEX.tsv')
    ids = [f'FO{i:02}' for i in range(1,5)] + [f'ER{i:02}' for i in range(1,76)]
    check([x['id'] for x in index] == ids, 'Series order')
    guide = table('sources/pages.tsv')
    expected = [(x['snapshot'], x['id'], x['document'], str(i)) for x in index for i in range(1,int(x['pages'])+1)]
    check(len(guide) == 624 and all(x['heading'].strip() for x in guide) and
          expected == [(x['snapshot'], x['record'], x['document'], x['page']) for x in guide], 'Page guide')
    metadata = json.loads((root/'records.json').read_bytes())
    records = metadata['records']
    check(metadata['base'] == prev.name and len(records) == 5, 'ER75 records')
    fields = set('id title document pages register sha256 script script_sha256 amends_r19 finding limit'.split())
    for i,r in enumerate(records, 74):
        x, key = index[i], ids[i]
        check(set(r) == fields and r['amends_r19'] is False and r['finding'] and r['limit'], 'Scope ' + key)
        check(x['snapshot'] == root.name and r['register'] == 'ER71-75.md' and
              all(str(r[k]) == x[k] for k in x if k != 'snapshot'), 'Index ' + key)
        check(r['script'] == f'checks/aera_{key}_verify.py' and sha(root/r['script']) == r['script_sha256'],
              'Script binding ' + key)
        check(Path(r['document']).parent == Path('notes') and r['document'].startswith(f'notes/aera_{key}_')
              and r['document'].endswith('.pdf'), 'Note path ' + key)
    for x in index[74:] if isolated else index:
        d = root.parent/x['snapshot']
        check(sha(d/x['document']) == x['sha256'] and (d/x['register']).is_file(), 'Report ' + x['id'])
    links = refs(table('sources/repository_links.tsv')[1428:])
    check(len(links) == 220 and links == refs(table('sources/ER75_sources.tsv')), 'New source occurrences')
    pages = {(x['record'], x['page']) for x in guide[564:]}
    check(all((k,p) in pages and u.startswith('https://') for k,p,u in links) and
          [u for _,_,u in links if not u.startswith('https://github.com/xApologies/MK-ULTRA/blob/')]
          == [], 'Source page or URL')
    from urllib.parse import unquote
    for row in table('sources/ER75_sources.tsv'):
        path = 'https://github.com/xApologies/MK-ULTRA/blob/' + row['commit'] + '/' + row['path'] + '#' + row['span']
        check(path == unquote(row['original_uri']) and row['commit'] == ('8826b077f0eed91e2238322916ed31e74cc9416b' if row['record']=='ER71' else 'd6d60fbdef8ff8096808f76525ab6847cf4b0a54'), 'Source binding')
    inspect_pdfs(records, guide[564:], links)
    return manifest, len(links)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--new-only', action='store_true')
    p.add_argument('--full', action='store_true')
    p.add_argument('--reader', type=Path)
    a = p.parse_args()
    if a.new_only and (a.full or a.reader):
        p.error('--new-only cannot run legacy --full or --reader checks')
    check(sys.version_info >= (3,10) and __debug__, 'Use Python 3.10+ with assertions enabled')
    before, count = verify(a.new_only)
    env = {k:v for k,v in os.environ.items() if k.upper() not in ('PYTHONPATH','PYTHONHOME','PYTHONOPTIMIZE')}
    env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
    with tempfile.TemporaryDirectory() as work:
        def run(script, *args):
            return subprocess.run([sys.executable,'-I','-B','-X','utf8',str(script),*map(str,args)],
                cwd=work, env=env, check=True, capture_output=True, encoding='utf8').stdout
        if not a.new_only:
            extra = ['--full'] if a.full else []
            if a.reader:
                extra += ['--reader', a.reader.resolve(strict=True)]
            print(run(prev/'verify.py', *extra))
        for n, marker in enumerate(markers, 71):
            out = run(root/f'checks/aera_ER{n}_verify.py')
            check(marker in out, f'ER{n} replay')
            print(out.rstrip())
        if a.full:
            basis = Path(work)/'er45.json'
            basis.write_text(run(prev.parent/'AERA_r19_ER52_20261227/checks/aera_ER45_verify.py','--basis'), encoding='utf8')
            for n,marker in [(72,'11 based loops'),(74,'Matched all 34'),(75,'66 path checks passed')]:
                msg=run(root/f'checks/aera_ER{n}_verify.py','--basis',basis)
                check(marker in msg,'Basis '+str(n))
                print(msg.strip())
            for n,names in [(71,'partial ambiguous negative triad flat'.split()),
                            (72,'parent pair complete different views'.split()),
                            (73,['unchanged','changed']),(74,[''])]:
                script=root/f'checks/aera_ER{n}_verify.py'
                for name in names:
                    ex=Path(work)/'input.json'
                    ex.write_text(run(script,'--example',*name.split()), encoding='utf8')
                    check(type(json.loads(run(script,'--case',ex))) is dict,'Generated case '+name)
            print('PASS. 13 additional ER71–74 generated case round trips.')
        script=root/'checks/aera_ER75_verify.py'
        expected={'interior':(1,1,1,0,2),'paired':(1,0,0,0,2),'anchored_return':(1,1,1,1,4),
                  'twist':(0,0,0,0,2),'conjugated':(1,0,0,0,2)}
        for name,want in expected.items():
            ex=root/'examples'/(name+'.json')
            check(json.loads(run(script,'--example',name))==json.loads(ex.read_bytes()), 'Control '+name)
            result=json.loads(run(script,'--case',ex))
            fields='raw_final raw_every_step anchored_every_step endpoint_pair_restored history_added'.split()
            check(tuple(result[k] for k in fields)==want and result['relative_unchanged'] and
                  len(result['history'])==want[-1], 'Outcome '+name)
    check(before == inventory(root) and (a.new_only or inventory(prev) == pin), 'Snapshot changed during replay')
    scope = '5 new reports, 60 pages' if a.new_only else '79 reports, 624 pages'
    print(f'PASS. {scope}, {count} new reference occurrences, five example replays. Finite controls only.')

if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(str(e) + '\n' + e.stdout[-1200:] + '\n' + e.stderr[-1200:])
