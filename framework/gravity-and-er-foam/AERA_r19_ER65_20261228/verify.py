"""aera cumulative ER65 verification. Run trusted snapshots with Python 3.10+.
--new-only checks the five new records independently. Full replay uses ER60
and its predecessors. --full and --reader are forwarded to the ER60 verifier.
PyMuPDF is required for direct comparison with the new PDF outlines and link annotations.
"""
import argparse, csv, hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
prev = root.parent / 'AERA_r19_ER60_20261227'
pin = '2f82d30957e8f2b31659a46574bc32256ca5e5a3e0886e3adf37e58b03624251'
prefixes = {'INDEX.tsv': (12069, '5e2c651b8d663d5abad2f96194b04c2b8686e81641c97bd7c82b6524559db9f1'), 'sources/pages.tsv': (47509, '4a2d0ea2d5a861c94271a73fb414e947d770bfa8c7d9ed63c2c2c4f561b5d971'), 'sources/repository_links.tsv': (202204, 'da28d7b4e5013e3c5dd1e092012ac1f9679c8207386ebedf17ce448a37fdc936')}
markers = ['ER61 checks passed.', 'Both contact ranges, invalid inputs, weighted exchange and balance controls passed.',
           'Two-bead recovery, nonnegative bounds, common shift and rejection checks passed.',
           'Paired, independent, flat, zero and inconsistency cases passed.',
           'PASS. Witness, shared supply, exact rational and input checks.']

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
        check(inventory(prev) == pin, 'ER60 snapshot mismatch')
    for name,(n,h) in prefixes.items():
        prefix = (root/name).read_bytes()[:n]
        check(hashlib.sha256(prefix).hexdigest() == h, 'Inherited bytes ' + name)
        if not isolated:
            check(prefix == (prev/name).read_bytes(), 'Prior index changed ' + name)
    index = table('INDEX.tsv')
    ids = [f'FO{i:02}' for i in range(1,5)] + [f'ER{i:02}' for i in range(1,66)]
    check([x['id'] for x in index] == ids, 'Series order')
    guide = table('sources/pages.tsv')
    expected = [(x['snapshot'], x['id'], x['document'], str(i)) for x in index for i in range(1,int(x['pages'])+1)]
    check(len(guide) == 504 and all(x['heading'].strip() for x in guide) and
          expected == [(x['snapshot'], x['record'], x['document'], x['page']) for x in guide], 'Page guide')
    metadata = json.loads((root/'records.json').read_bytes())
    records = metadata['records']
    check(metadata['base'] == prev.name and len(records) == 5, 'ER65 records')
    fields = set('id title document pages register sha256 script script_sha256 amends_r19 finding limit'.split())
    for i,r in enumerate(records, 64):
        x, key = index[i], ids[i]
        check(set(r) == fields and r['amends_r19'] is False and r['finding'] and r['limit'], 'Scope ' + key)
        check(x['snapshot'] == root.name and r['register'] == 'ER61-65.md' and
              all(str(r[k]) == x[k] for k in x if k != 'snapshot'), 'Index ' + key)
        check(r['script'] == f'checks/aera_{key}_verify.py' and sha(root/r['script']) == r['script_sha256'],
              'Script binding ' + key)
        check(Path(r['document']).parent == Path('notes') and r['document'].startswith(f'notes/aera_{key}_')
              and r['document'].endswith('.pdf'), 'Note path ' + key)
    for x in index[64:] if isolated else index:
        d = root.parent/x['snapshot']
        check(sha(d/x['document']) == x['sha256'] and (d/x['register']).is_file(), 'Report ' + x['id'])
    links = refs(table('sources/repository_links.tsv')[1088:])
    check(len(links) == 168 and links == refs(table('sources/ER65_sources.tsv')), 'New source occurrences')
    pages = {(x['record'], x['page']) for x in guide[454:]}
    check(all((k,p) in pages and u.startswith('https://') for k,p,u in links) and
          [u for _,_,u in links if not u.startswith('https://github.com/xApologies/MK-ULTRA/blob/')]
          == [], 'Source page or URL')
    inspect_pdfs(records, guide[454:], links)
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
        for n, marker in enumerate(markers, 61):
            out = run(root/f'checks/aera_ER{n}_verify.py')
            check(marker in out, f'ER{n} replay')
            print(out.rstrip())
        for name in ('separate', 'witnessed', 'shared'):
            ex = root/'examples'/(name+'.json')
            script = root/'checks/aera_ER65_verify.py'
            check(json.loads(run(script,'--example',name)) == json.loads(ex.read_bytes()), 'Input '+name)
            data = json.loads(run(script,'--case',ex))
            sa,sb = (data['shells'][b] for b in 'AB')
            check(sa['total'] == sb['total'] == '1', 'Shell totals '+name)
            if name=='shared':
                check(data['joint_core_feasible'] is False and
                      all(t['both_cores']['min']=='0' and t['both_cores']['max']=='1'
                          and not t['own_core_and_Genesis_only'] for t in (sa,sb)), 'Joint quota')
            else:
                check(sb['Genesis']['min']=='1' and sb['core_B']['max']=='0', 'Separate B')
                check(sa['core_A']['min']=='0' and sa['core_A']['max']==str(int(name=='separate'))
                      and sa['core_A']['ambiguous_nodes']==(['Redistribute5/Apool'] if name=='separate' else []),
                      'Origin witness A '+name)
    check(before == inventory(root) and (a.new_only or inventory(prev) == pin), 'Snapshot changed during replay')
    scope = '5 new reports, 50 pages' if a.new_only else '69 reports, 504 pages'
    print(f'PASS. {scope}, {count} new reference occurrences, three example replays. Finite controls only.')

if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(str(e) + '\n' + e.stdout[-1200:] + '\n' + e.stderr[-1200:])
