"""Recover the exact historical figure helper inputs in memory. No source execution or file writes."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(data, crlf=False):
    value = json.dumps(data, ensure_ascii=False, indent=1)
    return (value.replace('\n', '\r\n') if crlf else value).encode('utf-8')


def check(ok, item):
    if not ok:
        raise ValueError(item)


def read(root, path):
    obj = (root / path).resolve()
    check(obj.is_relative_to(root), path)
    return obj.read_bytes()


def recover(root):
    raw = Path(__file__).with_name("inputs.json").read_bytes()
    check(digest(raw) == '34e90faa8e92d9bc83f332fae1e22113ceb7d0e2bdc223a20b2b8c19b479e658', "inputs")
    source = json.loads(raw)
    rows = read(root, 'edition/records/placements.json')
    check(digest(rows) == 'a863c0e1f59702b411cd753b59a93898add823cc93e3db50fd267bc7493b39de', "placements")
    pos = {v['figure_id']: v for v in json.loads(rows)}
    book, labels, examples = source['book'], source['labels'], source['examples']
    check(len(book) == len(labels) == len(pos) == 2250 and len(examples) == 5, "inventories")
    check(set(pos) == {v['id'] for v in labels} == {v['id'] for v in book.values()}, "IDs")
    for row in labels:
        item = book[row['number']]
        check(item['labels'] == row['selected'] and item['id'] == row['id'], row['number'])
    for number, example in examples.items():
        row = pos[example['id']]
        # The signed placement supplies a relative provenance string. Never dereference it.
        relative = row['source_archive'].split('MK-ULTRA\\', 1)[1]
        check(relative.split('\\')[-1] == example['archive'], number)
        example['archive'] = relative
        check(digest(example['code'].encode()) == example['reproducer_sha256'], number)
        asset = read(root, 'edition/' + example['current_asset'])
        check(digest(asset) == example['current_asset_sha256'] == row['asset_sha256'], number)
    qr = json.loads(read(root, 'art12/qr/renders.json'))
    check(len(qr) == 28 and qr[-1]['figure_id'] == 'AERA-V06-0042', "supplemental QR record")
    restored = {
        'book.json': encoded(book), 'labels.json': encoded(labels),
        'supplement.json': encoded(examples), 'shell.html': source['template'].encode(),
        'viewer.js': source['viewer'].encode(), 'qr/renders.json': encoded(qr[:-1], True)
    }
    for name in ('DejaVuSans.ttf', 'DejaVuSans-Bold.ttf', 'LICENSE_DEJAVU'):
        restored['fonts/' + name] = read(root, 'art12/fonts/' + name)
    for row in qr[:-1]:
        key = 'qr/' + row['rendered']
        restored[key] = read(root, 'art12/' + key)
        check(digest(restored[key]) == row['rendered_sha256'], key)
        check(digest(read(root, 'edition/' + row['asset'])) == row['sha256'], row['asset'])
    actual = {k: dict(bytes=len(v), sha256=digest(v)) for k, v in restored.items()}
    check(len(actual) == 36 and actual == source['controls'], "historical input bytes")
    return restored


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('r19', type=Path, help='Existing framework/aera/r19 export')
    files = recover(p.parse_args().r19.resolve())
    print(json.dumps(dict(exact_inputs=len(files), bytes=sum(map(len, files.values())),
                          figure_ids=2250, examples=5, inherited_qr_vectors=27)))
