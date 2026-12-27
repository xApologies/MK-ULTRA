"""Verify the r19 editable files and optionally recover the sealed preprint tree."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
PDF_SHA256 = '2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34'
MAP_SHA256 = '8d16ed1ee6316adfb05a78444d2a9bd14e0b62030f9cb6d6c2b2b97aa7027926'
PDF = ROOT.parent / 'reader' / 'aera_r19_Private_Review.pdf'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def evidence(pdf):
    import pypdf
    import pypdf.filters

    require(digest(pdf) == PDF_SHA256, 'Need exact r19 reader content. Check Git LFS.')
    # The sealed archive has one 96,382,643-byte stream.
    pypdf.filters.MAX_DECLARED_STREAM_LENGTH = 128 * 1024 ** 2
    manifest = json.loads((ROOT / 'edition/publication/reconstruction/ATTACHMENT_MANIFEST.json').read_bytes())
    reader = pypdf.PdfReader(pdf)
    blobs = {part.name: part.content for part in reader.attachment_list}
    require(len(blobs) == len(manifest['attachments']) == 3, 'Attachment count')
    for item in manifest['attachments']:
        content = blobs[item['name']]
        require(len(content) == item['bytes'] and
                hashlib.sha256(content).hexdigest() == item['sha256'], item['name'])
    # The original absolute prefix is only provenance data. Never open it.
    binding = json.loads(blobs['edition_binding_authorproof_r04.json'])
    prefix = next(v['source'].split('\\MK-ULTRA\\', 1)[0] for v in binding['front_matter_locations'].values()
                  if '\\MK-ULTRA\\' in v.get('source', ''))
    return blobs, prefix.encode('utf-8')


def check_chapters(tree):
    ed = tree / 'edition'
    chapters = json.loads((ed / 'chapter_manifest.json').read_bytes())
    require(len(chapters) == 37, 'Chapter count')
    tags = []
    slots = 0
    for ch in chapters:
        doc = ed / ch['path']
        prepared = ed / ch['prepared']
        require(digest(doc) == ch['reader_sha256'], ch['path'])
        require(digest(prepared) == ch['prepared_sha256'], ch['prepared'])
        data = json.loads(prepared.read_bytes())
        tokens = [int(t) for t in re.findall(r'<span data-math-token="(\d+)"></span>', data['html'])]
        require(sorted(tokens) == list(range(len(data['math']))), ch['id'])
        fragments = re.finditer(r'(?<!\\)(\$\$?)(.*?)(?<!\\)\1', doc.read_text('utf-8-sig'), re.S)
        for i, match in zip(tokens, fragments, strict=True):
            expr = data['math'][i]
            require(match[2].strip() == expr['source'].strip() and
                    (match[1] == '$$') == expr['display'], (ch['id'], i))
            slots += 1
            tags.extend(re.findall(r'\\tag\{([^}]+)\}', expr['source']))
    require(slots == 20660 and len(tags) == len(set(tags)) == 6597, (slots, len(tags), len(set(tags))))
    figures = json.loads((ed / 'records/placements.json').read_bytes())
    require(len(figures) == len({row['figure_id'] for row in figures}) == 2250, 'Figure IDs')
    for row in figures:
        require(digest(ed / row['source_asset']) == row['asset_sha256'], row['figure_id'])
        require(digest(ed / row['caption_path']) == row['caption_sha256'], row['figure_id'])
    return dict(chapters=len(chapters), math_slots=slots, tags=len(tags),
                illustrated_placements=len(figures), captions=len(figures))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--restore', type=Path, help='New empty destination outside this directory')
    cli.add_argument('--reader', type=Path, default=PDF)
    args = cli.parse_args()
    index = ROOT / 'SOURCES.csv'
    require(digest(index) == MAP_SHA256, 'SOURCES.csv digest. Check line endings.')
    with index.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == len({r['relative_path'] for r in rows}) == 7598, 'Inventory')
    result = dict(input_paths=len(rows), modes=Counter(r['mode'] for r in rows))
    target = None
    if args.restore:
        target = args.restore.resolve()
        require(not target.exists() and not target.is_relative_to(ROOT), 'Choose a new destination outside the source tree.')
        blobs, prefix = evidence(args.reader)
        target.mkdir(parents=True, exist_ok=False)
    checked_dirs = set()
    for row in rows:
        key, mode = row['relative_path'], row['mode']
        path = ROOT / key
        require(not Path(key).is_absolute() and '..' not in Path(key).parts and not path.is_symlink(), key)
        if path.parent not in checked_dirs:
            require(path.parent.resolve().is_relative_to(ROOT), key)
            checked_dirs.add(path.parent)
        if mode == 'reader-attachment':
            if not target:
                continue
            data = blobs[path.name]
        else:
            require(mode in ('exact', 'portable-path'), key)
            data = path.read_bytes()
            require(len(data) == int(row['export_bytes']) and
                    hashlib.sha256(data).hexdigest() == row['export_sha256'], key)
            if not target:
                continue
            if mode == 'portable-path':
                source = prefix.replace(b'\\', b'\\\\') if path.suffix == '.json' else prefix
                data = data.replace(b'@PROFILE_ROOT@', source)
        require(len(data) == int(row['sealed_bytes']) and
                hashlib.sha256(data).hexdigest() == row['sealed_sha256'], key)
        output = target / key
        require(output.is_relative_to(target), key)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open('xb') as stream:
            stream.write(data)
        require(digest(output) == row['sealed_sha256'], key)
    result.update(check_chapters(target or ROOT))
    result['source_files_checked'] = len(rows) if target else len(rows) - 4
    result['restored_from_reader'] = target is not None
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
