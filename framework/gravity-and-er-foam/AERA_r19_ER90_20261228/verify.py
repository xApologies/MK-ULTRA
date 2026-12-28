"""Replay the cumulative aera ER90 series from a trusted installation.

Run python -I -B -X utf8 verify.py --new-only to check ER83–90 in isolation
including the four saved ER90 examples. Default replay also visits the ER82
snapshot and its predecessors. Use --full for the earlier extended replay,
19 additional generated cases, three ER45 comparisons and three numerical
diagnostics. Supply --reader PATH to check the historical reader reference.
PDF inspection uses PyMuPDF. The full series needs NumPy and SciPy as well.
"""
import argparse
from collections import Counter
import csv
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

root = Path(__file__).resolve().parent
prev = root.parent / 'AERA_r19_ER82_20261228'
pin = 'ae6d85e32c373e2baa07a548a9520821d66cc8585ad5c1015af80d2ab35c5bc2'
prefixes = {
    'INDEX.tsv': (16136, 'f875214f8857520081e497ce62a90d059c0c18c551720fd1a5bb21462ee0e78b'),
    'sources/pages.tsv': (74536, '889d7caf228e67cedafb16a430050b406afcce4bad6fb95d2ad7c3634c472d8b'),
    'sources/repository_links.tsv': (332324, '9b1bde0cc4b005c2ccdf7e728f4416e87acb5ba305c503a60c7b547a318e5d81'),
}
first_commit = 'c8d9f67c7ecef9608128e6e4e87f4bb55ddb543d'
second_commit = '9219edff2aa98d4fb658e915fc941d20e7ddc287'
new_links = 258
page_counts = [12, 12, 12, 12, 12, 6, 9, 9]
link_counts = [34, 30, 36, 38, 40, 26, 28, new_links - 232]
markers = {
    83: 'PASS. ER83 finite comparisons only.',
    84: 'PASS. ER84 finite controls only.',
    85: 'All exact controls passed.',
    86: 'Screen examples of ranks 0, 1 and 2 and tilted check passed.',
    87: 'ER87 controls passed.',
    88: 'ER88 exact checks passed.',
    89: 'ER89 checks passed.',
    90: 'PASS. ER90',
}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(folder):
    manifest = folder / 'SHA256SUMS.txt'
    files = {}
    stack = [folder]
    while stack:
        path = stack.pop()
        check(not path.is_symlink() and not getattr(path.lstat(), 'st_file_attributes', 0) & 1024,
              'Unexpected link in snapshot ' + str(path))
        if path.is_dir():
            stack.extend(path.iterdir())
        else:
            check(path.is_file(), 'Special file in snapshot ' + str(path))
            if path != manifest:
                files[path.relative_to(folder).as_posix()] = sha(path)
    rows = [s.split('  ', 1) for s in manifest.read_text(encoding='utf8').splitlines()]
    check(len(files) == len(rows) and files == {p: h for h, p in rows}, 'Inventory ' + folder.name)
    return sha(manifest)


def table(name):
    with (root/name).open(encoding='utf8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def refs(rows):
    return [(r['record'], r['note_page'], r['original_uri']) for r in rows]


def inspect_pdfs(records, guide, links):
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError('Install PyMuPDF to inspect the report files') from exc
    actual, headings = [], []
    for r in records:
        with fitz.open(root/r['document']) as doc:
            check(len(doc) == r['pages'], 'PDF pages ' + r['id'])
            headings.extend((r['id'], str(num), title) for _, title, num in doc.get_toc())
            for i, page in enumerate(doc, 1):
                actual.extend((r['id'], str(i), a['uri']) for a in page.get_links() if 'uri' in a)
    check(headings == [(x['record'], x['page'], x['heading']) for x in guide], 'PDF outline')
    check(actual == links, 'PDF link occurrence or order')
    print('PASS. Eight PDF outlines and their links match the guides.')


def verify(isolated):
    manifest = inventory(root)
    if not isolated:
        check(inventory(prev) == pin, 'ER82 snapshot mismatch')
    for name, (n, h) in prefixes.items():
        prefix = (root/name).read_bytes()[:n]
        check(hashlib.sha256(prefix).hexdigest() == h, 'Inherited bytes ' + name)
        if not isolated:
            check(prefix == (prev/name).read_bytes(), 'Prior index changed ' + name)
    index = table('INDEX.tsv')
    ids = [f'FO{i:02}' for i in range(1, 5)] + [f'ER{i:02}' for i in range(1, 91)]
    check([x['id'] for x in index] == ids, 'Series order')
    check([int(x['pages']) for x in index[86:]] == page_counts, 'New page counts')
    guide = table('sources/pages.tsv')
    expected = [(x['snapshot'], x['id'], x['document'], str(i)) for x in index
                for i in range(1, int(x['pages']) + 1)]
    check(len(guide) == 792 and all(x['heading'].strip() for x in guide) and
          expected == [(x['snapshot'], x['record'], x['document'], x['page']) for x in guide], 'Page guide')
    metadata = json.loads((root/'records.json').read_bytes())
    records = metadata['records']
    check(metadata['base'] == prev.name and len(records) == 8, 'ER90 records')
    fields = set('id title document pages register sha256 script script_sha256 amends_r19 finding limit'.split())
    for i, r in enumerate(records, 86):
        x, key = index[i], ids[i]
        check(set(r) == fields and r['amends_r19'] is False and r['finding'] and r['limit'], 'Scope ' + key)
        check(x['snapshot'] == root.name and r['register'] == 'ER83-90.md' and r['id'] == key and
              all(str(r[k]) == x[k] for k in x if k != 'snapshot'), 'Index ' + key)
        check(r['script'] == f'checks/aera_{key}_verify.py' and sha(root/r['script']) == r['script_sha256'],
              'Script binding ' + key)
        check(Path(r['document']).parent == Path('notes') and r['document'].startswith(f'notes/aera_{key}_')
              and r['document'].endswith('.pdf'), 'Note path ' + key)
    for x in index[86:] if isolated else index:
        d = root.parent/x['snapshot']
        check(sha(d/x['document']) == x['sha256'] and (d/x['register']).is_file(), 'Report ' + x['id'])
    all_links = table('sources/repository_links.tsv')
    rows = table('sources/ER90_sources.tsv')
    links = refs(all_links[1844:])
    check(len(rows) == new_links and links == refs(rows), 'Source occurrence count or order')
    counts = Counter(r['record'] for r in rows)
    check(set(counts) == set(ids[86:]) and [counts[k] for k in ids[86:]] == link_counts, 'Report link counts')
    pages = {(x['record'], x['page']) for x in guide[708:]}
    check(all((k, p) in pages for k, p, u in links), 'Source page')
    payloads = {}
    for row in rows:
        commit = first_commit if row['record'] == 'ER83' else second_commit
        path, span = row['path'], row['span']
        url = f'https://github.com/xApologies/MK-ULTRA/blob/{commit}/{path}#{span}'
        match = re.fullmatch(r'L([0-9]+)-L([0-9]+)', span)
        check(match and 0 < int(match[1]) <= int(match[2]), 'Bad source span')
        check(url == unquote(row['original_uri']) and row['commit'] == commit, 'Source binding')
        digest = row['payload_sha256_at_base']
        check(re.fullmatch('[0-9a-f]{64}', digest) and payloads.setdefault((commit, path), digest) == digest,
              'Source digest binding ' + path)
    inspect_pdfs(records, guide[708:], links)
    print('Source rows use two pinned commits. Compare Git blobs separately for source byte verification.')
    return manifest


def outcomes(n, name, result):
    check(type(result) is dict, f'ER{n} JSON record')
    if n == 83:
        count = {'carry': 1, 'gap': 2, 'conflict': 0, 'reverse': 1}[name]
        check(result['solutions'] == count, 'ER83 solution count ' + name)
        if count:
            signs = result['absolute_in_declared_representatives']
            expected = {'carry': 1, 'gap': None, 'reverse': -1}[name]
            check(signs['new.A'] == expected == signs['new.B'], 'ER83 signs ' + name)
    elif n == 84:
        rank = {'repeat': 0, 'reconnect': 2, 'weight': 1, 'order': 1}[name]
        check(result['rank_of_difference'] == rank and result['same_leading_form'] is (rank == 0),
              'ER84 leading forms ' + name)
    elif n == 85:
        rank = {'scale': 0, 'contact': 1, 'close': 1, 'move': 2, 'tour': 3, 'series': 1}[name]
        check(result['incompatible_rank'] == rank and result['common_dimension'] == 3 - rank and
              result['static_forms_identical'] is (name == 'series'), 'ER85 common dimension ' + name)
        if name != 'tour':
            check(result['correction_rank'] == rank and result['two_bounds_pass'], 'ER85 correction ' + name)
    elif n == 86:
        check(result['readable_rank'] == 2 and Fraction(result['determinant']) == 4, 'ER86 screen')
    elif n == 87:
        x, y = {'switch': (['Y'], ['X']), 'repeat': (['X'], ['Y']), 'tie': (['X', 'Y'], ['X', 'Y'])}[name]
        check(result['admitted']['OX'] == x and result['admitted']['OY'] == y and
              result['forced_on_admitted_arrows'] is (name == 'switch'), 'ER87 gate ' + name)
    elif n == 89:
        check(Fraction(result['screen']['norm_squared_per_gain_squared']) == 2 and
              Fraction(result['samples']['cosine']) == Fraction(2, 3), 'ER89 screen and samples')
    elif n == 90:
        expected = 'neither' if name == 'mixed' else name
        check(result['leading_match'] == expected, 'ER90 leading match ' + name)
    else:
        raise ValueError('No case expectations for ER' + str(n))


def script(n):
    return root / f'checks/aera_ER{n}_verify.py'


def replay(run, work, full):
    for n, marker in markers.items():
        out = run(script(n))
        check(marker in out, f'ER{n} replay')
        print(out.rstrip())
    for name in ('repeat', 'alternate', 'neither', 'mixed'):
        ex = root/'examples'/(name + '.json')
        check(json.loads(run(script(90), '--example', name)) == json.loads(ex.read_bytes()),
              'ER90 saved control ' + name)
        outcomes(90, name, json.loads(run(script(90), '--case', ex)))
    print('PASS. Four ER90 saved inputs match their generators and expected classifications.')
    if not full:
        return
    basis = work/'er45.json'
    basis.write_text(run(root.parent/'AERA_r19_ER52_20261227/checks/aera_ER45_verify.py',
                         '--basis'), encoding='utf8')
    for n, marker in [(84, 'Matched all 34 directed edge labels from ER45.'),
                      (85, 'ER45 order and all 34 oriented labels verified.'),
                      (86, 'All 34 ER45 edge orientations match.')]:
        msg = run(script(n), '--basis', basis)
        check(marker in msg, f'ER{n} basis')
        print(f'ER{n}', msg.strip())
    count = 0
    for n, names in [(83, 'carry gap conflict reverse'.split()),
                     (84, 'repeat reconnect weight order'.split()),
                     (85, 'scale contact close move tour series'.split()),
                     (86, ['']), (87, 'switch repeat tie'.split()), (89, [''])]:
        for name in names:
            ex = work/'input.json'
            ex.write_text(run(script(n), '--example', *name.split()), encoding='utf8')
            flag = '--screen' if n == 86 else '--case'
            outcomes(n, name, json.loads(run(script(n), flag, ex)))
            count += 1
    check(count == 19, 'ER83–89 case count')
    print('PASS. 19 generated cases and three ER45 edge comparisons.')
    print('Separate floating-point diagnostics follow. These test examples at finite resolution.')
    for n, flag in [(84, '--numeric'), (86, '--waves'), (87, '--waves')]:
        output = run(script(n), flag)
        if n == 84:
            check(sum(line.startswith(('order ', 'repeat ')) for line in output.splitlines()) == 12,
                  'ER84 refinement probes')
        elif n == 86:
            check('Two-slice current and branch signs passed.' in output, 'ER86 wave diagnostics')
        else:
            check(output.count('blind q1') == 3 and markers[87] in output, 'ER87 wave diagnostics')
        print(output.rstrip())
    print('PASS. Three numerical checks. No physical mode selection follows from these diagnostics.')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--new-only', action='store_true')
    p.add_argument('--full', action='store_true')
    p.add_argument('--reader', type=Path)
    a = p.parse_args()
    if a.new_only and (a.full or a.reader):
        p.error('--new-only cannot run legacy --full or --reader checks')
    check(sys.version_info >= (3, 10) and __debug__, 'Use Python 3.10+ with assertions enabled')
    before = verify(a.new_only)
    env = {k: v for k, v in os.environ.items() if k.upper() not in ('PYTHONPATH', 'PYTHONHOME', 'PYTHONOPTIMIZE')}
    env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1', OPENBLAS_NUM_THREADS='1',
               OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
    with tempfile.TemporaryDirectory() as work:
        def run(path, *args):
            return subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(path), *map(str, args)],
                                  cwd=work, env=env, check=True, capture_output=True, encoding='utf8').stdout
        if not a.new_only:
            extra = ['--full'] if a.full else []
            if a.reader:
                extra += ['--reader', a.reader.resolve(strict=True)]
            print(run(prev/'verify.py', *extra))
        replay(run, Path(work), a.full)
    check(before == inventory(root) and (a.new_only or inventory(prev) == pin), 'Snapshot changed during replay')
    scope = '8 new reports, 84 pages' if a.new_only else '94 reports, 792 pages'
    print(f'PASS. {scope}, {new_links} new reference occurrences, four stored examples. Finite controls only.')


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(str(exc) + '\n' + exc.stdout[-1200:] + '\n' + exc.stderr[-1200:])
