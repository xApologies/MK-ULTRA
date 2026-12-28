"""aera cumulative ER82 verification. Use trusted snapshots and Python 3.10+.
--new-only checks the seven new reports, code, controls and four saved ER82 cases.
Default replay visits ER75 and earlier snapshots. --full adds the ER45 basis,
ER78 exhaustive scan and 18 generated case replays. --reader forwards the path
for the historical reader comparison. Install PyMuPDF to verify the PDF guides.
Cumulative replay also needs the earlier snapshots' Python dependencies.
"""
import argparse, csv, hashlib, json, os, subprocess, sys, tempfile
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent
prev = root.parent / 'AERA_r19_ER75_20261228'
pin = 'd4051a218309f13fa13ea4d1b2b54cc655cdfcb8c2903e85a2bfebc4e3409a5b'
prefixes = {'INDEX.tsv': (14781, 'e9a637313bd64363936cdf35fa293b6e6232a0515c5034914c558d7a20d8545f'), 'sources/pages.tsv': (65108, 'b6de5d95331bbb998d87a5d6e3dddb7b758c1d60c2ecc4b99b4122545facb752'), 'sources/repository_links.tsv': (301107, '647ddc243ba63534a0773332256f135b1c29d1c21c601ef2c6e3bc8017fa5a7c')}
source_commit = 'c8d9f67c7ecef9608128e6e4e87f4bb55ddb543d'
cumulative_links = 1844
markers = [
    'PASS. ER76 five cases and seven input rejections.',
    'PASS. ER77 algebra only.',
    'PASS. Finite conditional mathematics only.',
    'PASS. Conditional graph and tensor results only.',
    'PASS. Exact finite checks, conditional mathematics.',
    'PASS. Exact finite identities only.',
    'PASS. ER82 finite controls only.',
]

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
        check(inventory(prev) == pin, 'ER75 snapshot mismatch')
    for name,(n,h) in prefixes.items():
        prefix = (root/name).read_bytes()[:n]
        check(hashlib.sha256(prefix).hexdigest() == h, 'Inherited bytes ' + name)
        if not isolated:
            check(prefix == (prev/name).read_bytes(), 'Prior index changed ' + name)
    index = table('INDEX.tsv')
    ids = [f'FO{i:02}' for i in range(1,5)] + [f'ER{i:02}' for i in range(1,83)]
    check([x['id'] for x in index] == ids, 'Series order')
    guide = table('sources/pages.tsv')
    expected = [(x['snapshot'], x['id'], x['document'], str(i)) for x in index for i in range(1,int(x['pages'])+1)]
    check(len(guide) == 708 and all(x['heading'].strip() for x in guide) and
          expected == [(x['snapshot'], x['record'], x['document'], x['page']) for x in guide], 'Page guide')
    metadata = json.loads((root/'records.json').read_bytes())
    records = metadata['records']
    check(metadata['base'] == prev.name and len(records) == 7, 'ER82 records')
    fields = set('id title document pages register sha256 script script_sha256 amends_r19 finding limit'.split())
    for i,r in enumerate(records, 79):
        x, key = index[i], ids[i]
        check(set(r) == fields and r['amends_r19'] is False and r['finding'] and r['limit'], 'Scope ' + key)
        check(x['snapshot'] == root.name and r['register'] == 'ER76-82.md' and
              all(str(r[k]) == x[k] for k in x if k != 'snapshot'), 'Index ' + key)
        check(r['script'] == f'checks/aera_{key}_verify.py' and sha(root/r['script']) == r['script_sha256'],
              'Script binding ' + key)
        check(Path(r['document']).parent == Path('notes') and r['document'].startswith(f'notes/aera_{key}_')
              and r['document'].endswith('.pdf'), 'Note path ' + key)
    for x in index[79:] if isolated else index:
        d = root.parent/x['snapshot']
        check(sha(d/x['document']) == x['sha256'] and (d/x['register']).is_file(), 'Report ' + x['id'])
    all_links = table('sources/repository_links.tsv')
    new_rows = table('sources/ER82_sources.tsv')
    links = refs(all_links[1648:])
    check(len(all_links) == cumulative_links and links == refs(new_rows), 'Source occurrence count or order')
    pages = {(x['record'], x['page']) for x in guide[624:]}
    check(all((k,p) in pages for k,p,u in links), 'Source page')
    from urllib.parse import unquote
    for row in new_rows:
        path = 'https://github.com/xApologies/MK-ULTRA/blob/' + source_commit + '/' + row['path'] + '#' + row['span']
        check(path == unquote(row['original_uri']) and row['commit'] == source_commit, 'Source binding')
    inspect_pdfs(records, guide[624:], links)
    return manifest, len(links)

def outcomes(n, name, result):
    check(type(result) is dict, f'ER{n} JSON record')
    if n == 76:
        difference = result['first_difference']
        expect = {'delayed':3,'hidden':0,'moving':1,'unchanged':0,'blocked':0}
        actual = difference['update'] if difference else 0
        check(actual == expect[name] and result['equal_port_response'] == (actual == 0), 'ER76 ' + name)
    if n == 77:
        recovered = list(map(Fraction, result['first_coefficients']))
        expect = [Fraction(0) if i % 7 == 0 else Fraction(1 + (i + 1) % 31, 207) for i in range(34)]
        check(result['classification']=='separates' and recovered == expect, 'ER77 observation')
    if n == 78:
        check(list(map(Fraction, result['StepWeight'])) == [Fraction(i,200) for i in range(1,35)],
              'ER78 step weights')
    if n in (79,80):
        rank = (result['intrinsic_rank_or_lower_bound'] if n == 79 else result['rank_or_lower_bound'])
        expected = {'dipole':0 if n==79 else 3, 'mixed':2, 'quadratic':3, 'constant':0}
        check(rank == expected[name], f'ER{n} {name} rank')
    if n == 81:
        status = {'dipole':'unique','quadratic':'unique','antipodal':'nonunique','outside':'outside_span'}
        check(result['status']==status[name], 'ER81 ' + name)
        if status[name]=='unique':
            check(list(map(Fraction,result['coordinates'])) == [Fraction(1,3),Fraction(-2,5),Fraction(1,7)],
                  'ER81 signed recovery')
    if n == 82:
        # Joint rank, isolatable dimensions, factorization, summed rank.
        expected = {'independent':(3,[1,1,1],True,1), 'shared':(3,[0,0,0],True,3),
                    'coupled':(2,[0,0,0],True,0), 'partial':(3,[1,0,1],False,2)}
        fields = ['stack_rank','isolated_dimensions','factors_through_predecessor','summed_rank']
        check(tuple(result[k] for k in fields)==expected[name], 'ER82 ' + name)
        check(result['all_blocks_nonzero_and_fully_independent'] is (name=='independent'),
              'ER82 independence ' + name)

def replay(run, work, full):
    def script(n):
        return root / f'checks/aera_ER{n}_verify.py'
    for n, marker in enumerate(markers,76):
        out = run(script(n))
        check(marker in out, f'ER{n} replay')
        print(out.rstrip())
    for name in ('independent','shared','coupled','partial'):
        ex = root / 'examples' / (name+'.json')
        check(json.loads(run(script(82),'--example',name)) == json.loads(ex.read_bytes()),
              'ER82 saved control ' + name)
        outcomes(82, name, json.loads(run(script(82),'--case',ex)))
    print('PASS. Four stored ER82 examples and their generated counterparts agree.')
    if not full:
        return
    basis = Path(work) / 'er45.json'
    basis.write_text(run(prev.parent/'AERA_r19_ER52_20261227/checks/aera_ER45_verify.py',
                         '--basis'), encoding='utf8')
    for n,marker in [(76,'Matched ER45, all 34 edges'), (77,'ER45 topology and order matched.'),
                     (78,'Exact ER45 edge order matched.'), (82,'Exact ER45 edge order matched.')]:
        msg = run(script(n),'--basis',basis)
        check(marker in msg, f'ER{n} basis')
        print(f'ER{n}',msg.strip())
    out = run(script(78),'--exhaustive')
    check('Eight-star subsets: 735471 connected: 152' in out and markers[2] in out, 'ER78 exhaustive')
    print(out.rstrip())
    count = 0
    for n, names in [(76,'delayed hidden moving unchanged blocked'.split()),
                     (77,['']), (78,['']), (79,'dipole quadratic mixed'.split()),
                     (80,'dipole quadratic mixed constant'.split()),
                     (81,'dipole quadratic antipodal outside'.split())]:
        generate, read = ('--demo','--readings') if n==78 else ('--example','--case')
        for name in names:
            ex = Path(work) / 'input.json'
            ex.write_text(run(script(n),generate,*name.split()),encoding='utf8')
            result = json.loads(run(script(n),read,ex))
            outcomes(n,name,result)
            count += 1
    check(count==18,'ER76 to ER81 example count')
    print('PASS. 18 additional generated examples, four ER45 comparisons and ER78 exhaustive replay.')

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
        replay(run, work, a.full)
    check(before == inventory(root) and (a.new_only or inventory(prev) == pin), 'Snapshot changed during replay')
    scope = '7 new reports, 84 pages' if a.new_only else '86 reports, 708 pages'
    print(f'PASS. {scope}, {count} new reference occurrences, four stored examples. Finite controls only.')

if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(str(e) + '\n' + e.stdout[-1200:] + '\n' + e.stderr[-1200:])
