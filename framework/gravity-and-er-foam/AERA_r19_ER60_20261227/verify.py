"""aera cumulative ER60 verification. Run trusted snapshots with Python 3.10+.
--new-only checks the seven new records independently. Full replay uses ER53
and its predecessors. --full and --reader are forwarded to the ER53 verifier.
PyMuPDF adds direct comparison with the new PDF outlines and link annotations.
"""
import argparse, csv, hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
prev = root.parent / 'AERA_r19_ER53_20261227'
pin = '31cade6643f4012faf3b4608f60a94e07d6ff1e460835e62b7d8897e3dc9a1a4'
prefixes = {
    'INDEX.tsv': (10828, 'aba6166fdabee96f2341356b680e054a30cfc9e9ab9e6501f1a884238c30953e'),
    'sources/pages.tsv': (40401, '9e916a15045c0514892cf84b0d9b5a1a2da2fce701faf1e272ce8774a914ff52'),
    'sources/repository_links.tsv': (166366, '6165581d6662e78f000b76a96a2383f0e859cf9c3c1b61ecb3761fdb58b9aa4d')}
markers = ['PASS. Exact algebra controls.', 'PASS. Exact finite controls.', 'Exact checks passed.',
           'Exact checks passed.', 'All 34 edge inputs passed.', 'All ER59 controls passed.',
           'Alias, ambiguity, zero and equal-counterflow controls passed.']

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
        print('SKIP. PyMuPDF unavailable. Direct PDF outline and URI inspection omitted.')
        return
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
        check(inventory(prev) == pin, 'ER53 snapshot mismatch')
    for name,(n,h) in prefixes.items():
        prefix = (root/name).read_bytes()[:n]
        check(hashlib.sha256(prefix).hexdigest() == h, 'Inherited bytes ' + name)
        if not isolated:
            check(prefix == (prev/name).read_bytes(), 'Prior index changed ' + name)
    index = table('INDEX.tsv')
    ids = [f'FO{i:02}' for i in range(1,5)] + [f'ER{i:02}' for i in range(1,61)]
    check([x['id'] for x in index] == ids, 'Series order')
    guide = table('sources/pages.tsv')
    expected = [(x['snapshot'], x['id'], x['document'], str(i)) for x in index for i in range(1,int(x['pages'])+1)]
    check(len(guide) == 454 and all(x['heading'].strip() for x in guide) and
          expected == [(x['snapshot'], x['record'], x['document'], x['page']) for x in guide], 'Page guide')
    metadata = json.loads((root/'records.json').read_bytes())
    records = metadata['records']
    check(metadata['base'] == prev.name and len(records) == 7, 'ER60 records')
    fields = set('id title document pages register sha256 script script_sha256 amends_r19 finding limit'.split())
    for i,r in enumerate(records, 57):
        x, key = index[i], ids[i]
        check(set(r) == fields and r['amends_r19'] is False and r['finding'] and r['limit'], 'Scope ' + key)
        check(x['snapshot'] == root.name and r['register'] == 'ER54-60.md' and
              all(str(r[k]) == x[k] for k in x if k != 'snapshot'), 'Index ' + key)
        check(r['script'] == f'checks/aera_{key}_verify.py' and sha(root/r['script']) == r['script_sha256'],
              'Script binding ' + key)
        check(Path(r['document']).parent == Path('notes') and r['document'].startswith(f'notes/aera_{key}_')
              and r['document'].endswith('.pdf'), 'Note path ' + key)
    for x in index[57:] if isolated else index:
        d = root.parent/x['snapshot']
        check(sha(d/x['document']) == x['sha256'] and (d/x['register']).is_file(), 'Report ' + x['id'])
    links = refs(table('sources/repository_links.tsv')[879:])
    check(links == refs(table('sources/ER60_sources.tsv')), 'New source occurrences')
    pages = {(x['record'], x['page']) for x in guide[383:]}
    check(all((k,p) in pages and u.startswith('https://') for k,p,u in links) and
          [u for _,_,u in links if not u.startswith('https://github.com/xApologies/MK-ULTRA/blob/')]
          == ['https://arxiv.org/abs/math/0401153'], 'Source page or URL')
    inspect_pdfs(records, guide[383:], links)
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
        for n, marker in enumerate(markers, 54):
            out = run(root/f'checks/aera_ER{n}_verify.py')
            check(marker in out, f'ER{n} replay')
            print(out.rstrip())
        linked = json.loads(run(root/'checks/aera_ER59_verify.py', '--ledger', root/'examples/linked.json'))
        check(linked['status'] == 'unique' and [(v['min'],v['max']) for v in linked['ranges']]
              == [(s,s) for s in '825032'], 'ER59 linked reconstruction')
        beads = json.loads(run(root/'checks/aera_ER60_verify.py', '--inventory', root/'examples/two_beads.json'))
        shares = dict(zip(('a1','a2','a3','b1','b2','b3'), ('1/3','1/6','1/6','1/6','1/12','1/12')))
        check(beads['status'] == 'unique shares' and beads['total'] is None and
              beads['shares'] == {k:[s,s] for k,s in shares.items()} and beads['group_shares'] ==
              {'bead A':['2/3','2/3'], 'bead B':['1/3','1/3']}, 'ER60 portion shares')
    check(before == inventory(root) and (a.new_only or inventory(prev) == pin), 'Snapshot changed during replay')
    scope = '7 new reports, 71 pages' if a.new_only else '64 reports, 454 pages'
    print(f'PASS. {scope}, {count} new reference occurrences, two example replays. Finite controls only.')

if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(str(e) + '\n' + e.stdout[-1200:] + '\n' + e.stderr[-1200:])
