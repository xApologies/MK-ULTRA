"""Synchronize explicitly edited illustrated Markdown sections without renumbering.



Unchanged prepared HTML is retained verbatim except for math-token ordinals.

Unchanged mathematical records, labels and section IDs are retained. Documented

caption prose edits are permitted while figure assets and destinations stay fixed.

Only changed source sections pass through the original Pandoc dialect.

"""

from pathlib import Path

import argparse, collections, copy, hashlib, json, os, re, subprocess



ROOT = Path(__file__).resolve().parents[1]

BASELINE = Path(os.environ.get('TOME_BASELINE', str(ROOT/'checkpoints/r01_prepared_baseline')))

PANDOC = Path(os.environ.get('TOME_PANDOC', str(ROOT.parent / 'aera_publication/manuscript/vendor/pandoc/pandoc-3.14/pandoc.exe')))

MD_HEAD = re.compile(r'^(?:#{1,6}\s+[^\n]*?\{#|<span id=")([^"}]+)(?:\}\s*|">\s*</span>\s*)$', re.M)

HTML_HEAD = re.compile(r'<(?:h[1-6]|span(?= id="section-[A-Za-z0-9-]+")) id="((?:chapter|section)-[^"]+)">')

TOKEN = re.compile(r'<span data-math-token="(\d+)"></span>')

FIGURE = re.compile(r'<!-- ATLAS-BEGIN ([^ ]+) -->[\s\S]*?<!-- ATLAS-END \1 -->')

DIALECT = 'markdown-yaml_metadata_block-multiline_tables-simple_tables-grid_tables+tex_math_dollars-tex_math_single_backslash+raw_tex+raw_html'



def sha(value):

    return hashlib.sha256(value).hexdigest()



def dump(path, value):

    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf8')



def partition(text, pattern):

    matches = list(pattern.finditer(text))

    keys = [m[1] for m in matches]

    assert len(keys) == len(set(keys)), 'Duplicate section/chapter anchor'

    out = {'__preamble__': text[:matches[0].start()] if matches else text}

    for i, m in enumerate(matches):

        out[m[1]] = text[m.start(): matches[i+1].start() if i+1 < len(matches) else len(text)]

    assert ''.join(out.values()) == text

    return out



def pandoc(text, source, target):

    proc = subprocess.run([str(PANDOC), '-f', source, '-t', target, '--wrap=none'], input=text,

                          text=True, encoding='utf8', capture_output=True)

    if proc.returncode:

        raise RuntimeError(proc.stderr)

    return proc.stdout



def normalize_delimiters(text):

    compact = lambda s: '\n'.join(line for line in s.strip().splitlines() if line.strip())

    return re.sub(r'(?<!\\)\$\$([\s\S]*?)(?<!\\)\$\$',

                  lambda m: '\n\n$$\n' + compact(m[1]) + '\n$$\n\n', text)



def prepare_fragment(source):

    # Source files retain their original line endings. Prepared HTML uses LF,

    # as in the sealed Pandoc representation; normalize only at this boundary.

    source = source.replace('\r\n', '\n')

    # Preserve authored atlas HTML exactly: Pandoc otherwise inserts whitespace

    # inside figcaption, causing avoidable changes to unchanged figure blocks.

    protected_figures = []

    def protect(match):

        index = len(protected_figures)

        protected_figures.append(match[0])

        return f'<!-- AERA-PRESERVED-FIGURE-{index} -->'

    # Authored interpretation paragraphs after </figure> remain ordinary

    # Markdown and may contain mathematics. Parse them, then restore the

    # established caption wrapper used by the original integration pipeline.

    masked_source = re.sub(r'<figure class="atlas-figure"[\s\S]*?</figure>', protect, source)

    doc = json.loads(pandoc(normalize_delimiters(masked_source), DIALECT, 'json'))

    maths = []

    def walk(node):

        if isinstance(node, list):

            return [walk(x) for x in node]

        if not isinstance(node, dict):

            return node

        if node.get('t') == 'Math':

            kind, expression = node['c']

            ordinal = len(maths)

            maths.append({'display': kind['t'] == 'DisplayMath', 'source': expression})

            return {'t': 'RawInline', 'c': ['html', f'<span data-math-token="{ordinal}"></span>']}

        return {k: walk(v) for k, v in node.items()}

    rendered = pandoc(json.dumps(walk(doc), ensure_ascii=False), 'json', 'html5')

    for i, block in enumerate(protected_figures):

        marker = f'<!-- AERA-PRESERVED-FIGURE-{i} -->'

        assert rendered.count(marker) == 1, 'Figure placeholder not preserved'

        rendered = rendered.replace(marker, block)

    def retain_interpretation(match):

        block=match[0]

        after=re.search(r'</figure>([\s\S]*?)(<!-- ATLAS-END [^>]+-->)',block)

        if after and after[1].strip():

            explanation=after[1].strip()

            block=block.replace('</figcaption>', '<div class="retained-interpretation">'+explanation+'</div></figcaption>')

            block=block.replace(after[0], '</figure>\n'+after[2])

        return block

    rendered=FIGURE.sub(retain_interpretation,rendered)

    # Same portable render-boundary convention used by original illustrated integration.

    rendered = re.sub(r'(\bsrc=["\'])\.\./(assets/|figures/)', r'\1aera-asset:/\2', rendered)

    return {'html': rendered, 'math': maths}



def select_math(html, maths):

    return [copy.deepcopy(maths[int(m[1])]) for m in TOKEN.finditer(html)]



def canonical_tokens(html):

    return TOKEN.sub('<span data-math-token="ORDINAL"></span>', html)



def reindex(html, maths, combined):

    def repl(match):

        record = copy.deepcopy(maths[int(match[1])])

        index = len(combined)

        combined.append(record)

        return f'<span data-math-token="{index}"></span>'

    return TOKEN.sub(repl, html)



def figure_blocks(source):

    return [(m[1], canonical_tokens(m[0])) for m in FIGURE.finditer(source.replace('\r\n','\n'))]



def verify_figure_contract(before, after):

    """Permit caption prose clarification, never an undisclosed asset/anchor change."""

    old, new = figure_blocks(before), figure_blocks(after)

    assert [x[0] for x in old] == [x[0] for x in new], 'Figure identity/order changed'

    changes = []

    for (key, original), (_, revised) in zip(old, new):

        def structure(block):

            return re.sub(r'<figcaption>[\s\S]*?</figcaption>', '<figcaption>CAPTION</figcaption>', block)

        if structure(original) != structure(revised):

            # Only reviewed, exactly applied r02 proposals may replace a figure asset.

            ledger = [json.loads(x) for x in (ROOT/'repair/APPLIED_CHANGE_LEDGER.jsonl').read_text(encoding='utf8').splitlines()]

            portable=lambda s:s.replace('aera-asset:/assets/','../assets/').replace('aera-asset:/figures/','../figures/')

            reviewed = [x for x in ledger if (key in x['exact_before'] and key in x['exact_after']) or (portable(x['exact_before']) in portable(original) and portable(x['exact_after']) in portable(revised))]

            assert reviewed, ('Unregistered figure structure change', key)

            assert re.findall(r'id="[^"]+"', original) == re.findall(r'id="[^"]+"', revised)

        links = lambda s: re.findall(r'<a class="figure-section" href="#[^"]+">[^<]+</a>', s)

        approved_relocation = False
        if links(original) != links(revised):
            approved = json.loads((ROOT/'records/APPROVED_FIGURE_RELOCATIONS.json').read_text(encoding='utf8'))['relocations']
            approved_relocation = any(x['figure_id']==key and links(original)==links(x['original_block']) and links(revised)==links(x['proposed_block']) for x in approved)
            assert approved_relocation, ('Unregistered figure section relocation', key)

        if original != revised:

            changes.append({'figure_id': key, 'old_sha256': sha(original.encode('utf8')),

                            'new_sha256': sha(revised.encode('utf8')),

                            'old_caption': re.search(r'<figcaption>([\s\S]*?)</figcaption>', original)[1],

                            'new_caption': re.search(r'<figcaption>([\s\S]*?)</figcaption>', revised)[1],

                            'asset_identity_preserved': re.findall(r'src="[^"]+"', original)==re.findall(r'src="[^"]+"', revised),

                            'section_link_preserved': links(original)==links(revised),
                            'approved_section_relocation': approved_relocation})

    return changes



def main():

    parser = argparse.ArgumentParser()

    parser.add_argument('--only', nargs='+', default=None)

    parser.add_argument('--check-only', action='store_true')

    args = parser.parse_args()

    baseline_rows = json.loads((BASELINE/'chapter_manifest.json').read_text(encoding='utf8'))

    current_rows = json.loads((ROOT/'chapter_manifest.json').read_text(encoding='utf8'))

    # Author-approved chapter relocation; no chapter identity is added/lost.
    expected_rows = [x for x in baseline_rows if str(x['number']) == 'N'] + [x for x in baseline_rows if str(x['number']) != 'N']
    assert [x['id'] for x in current_rows] == [x['id'] for x in expected_rows]

    old_by = {x['id']: x for x in baseline_rows}

    reports, pending = [], []

    for current in current_rows:

        old = old_by[current['id']]

        previous_md = (BASELINE/old['path']).read_bytes()

        revised_md = (ROOT/current['path']).read_bytes()

        assert sha(previous_md) == old['reader_sha256'], 'Baseline source identity failed'

        if previous_md == revised_md:

            assert (ROOT/current['prepared']).read_bytes() == (BASELINE/old['prepared']).read_bytes(), 'Unedited prepared content differs'

            continue

        assert args.only is None or current['id'] in args.only, ('Unexpected edited chapter', current['id'])

        previous = json.loads((BASELINE/old['prepared']).read_text(encoding='utf8'))

        # Compare source content at a normalized line-ending boundary; file hashes

        # above retain the byte identity of the immutable CRLF baseline.

        previous_text=previous_md.decode('utf8').replace('\r\n','\n')

        revised_text=revised_md.decode('utf8').replace('\r\n','\n')

        before = partition(previous_text, MD_HEAD)

        after = partition(revised_text, MD_HEAD)

        html_sections = partition(previous['html'], HTML_HEAD)

        assert list(before) == list(after) == list(html_sections), ('Header identity/order changed', current['id'])

        caption_changes = verify_figure_contract(previous_text, revised_text)

        output_html, output_math, sections = [], [], []

        for anchor in before:

            old_html = html_sections[anchor]

            if before[anchor] == after[anchor]:

                new_html = reindex(old_html, previous['math'], output_math)

                assert canonical_tokens(new_html) == canonical_tokens(old_html)

                output_html.append(new_html)

                sections.append({'anchor': anchor, 'disposition': 'unchanged', 'html_preserved_except_token_ordinals': True,

                                 'mathematical_records': len(TOKEN.findall(old_html)), 'source_sha256': sha(before[anchor].encode('utf8'))})

                continue

            # Check the original parser still interprets source mathematics identically.

            parsed_old = prepare_fragment(before[anchor])

            old_math = select_math(old_html, previous['math'])

            assert parsed_old['math'] == old_math, ('Baseline parser interpretation differs', current['id'], anchor)

            parsed_new = prepare_fragment(after[anchor])

            assert list(partition(parsed_new['html'], HTML_HEAD))[1:] == ([] if anchor == '__preamble__' else [anchor]), (current['id'], anchor, list(partition(parsed_new['html'], HTML_HEAD)), parsed_new['html'][:500])

            new_html = reindex(parsed_new['html'], parsed_new['math'], output_math)

            output_html.append(new_html)

            old_tags = [tag for m in old_math for tag in re.findall(r'\\tag\*?\{([^}]+)\}', m['source'])]

            new_tags = [tag for m in parsed_new['math'] for tag in re.findall(r'\\tag\*?\{([^}]+)\}', m['source'])]

            sections.append({'anchor': anchor, 'disposition': 'revised', 'old_source_sha256': sha(before[anchor].encode('utf8')),

                             'new_source_sha256': sha(after[anchor].encode('utf8')), 'old_math': old_math, 'new_math': parsed_new['math'],

                             'old_equation_tags': old_tags, 'new_equation_tags': new_tags,

                             'baseline_parser_math_identity': True, 'new_math_count': len(parsed_new['math'])})

        result = {'html': ''.join(output_html), 'math': output_math}

        assert [int(i) for i in TOKEN.findall(result['html'])] == list(range(len(output_math)))

        assert [m[1] for m in HTML_HEAD.finditer(result['html'])] == list(after)[1:]

        # Explicit caption prose corrections may change; assets and targets may not.

        prepared_caption_changes = verify_figure_contract(previous['html'], result['html'])

        assert [x['figure_id'] for x in caption_changes] == [x['figure_id'] for x in prepared_caption_changes], (current['id'], [x['figure_id'] for x in caption_changes], [x['figure_id'] for x in prepared_caption_changes])

        record = {'chapter': current['id'], 'baseline_source_sha256': sha(previous_md), 'revised_source_sha256': sha(revised_md),

                  'baseline_prepared_sha256': sha((BASELINE/old['prepared']).read_bytes()),

                  'original_math_count': len(previous['math']), 'revised_math_count': len(output_math),

                  'unchanged_sections': sum(x['disposition']=='unchanged' for x in sections),

                  'revised_sections': [x['anchor'] for x in sections if x['disposition']=='revised'],

                  'figure_ids_and_count_unchanged': True,
                  'figure_targets_unchanged': not any(x['approved_section_relocation'] for x in caption_changes),

                  'asset_substitutions': [x for x in caption_changes if not x['asset_identity_preserved']],

                  'caption_changes': caption_changes, 'prepared_caption_changes': prepared_caption_changes,

                  'sections': sections}

        updated = {**current, 'reader_sha256': sha(revised_md), 'reader_bytes': len(revised_md),

                   'math_expressions': len(output_math), 'display_equations': sum(x['display'] for x in output_math),

                   'revision_baseline_reader_sha256': sha(previous_md),

                   'equation_body_preservation': 'All unchanged sections exact; revised-section mathematics recorded in time_space_prepared_sync.json'}

        reports.append(record)

        pending.append((current['id'], result, updated))

    # No equation tag may become ambiguous; labels are preserved, never auto-renumbered.

    prepared_by = {key: prepared for key, prepared, _ in pending}

    tags = []

    for row in current_rows:

        prepared = prepared_by.get(row['id']) or json.loads((ROOT/row['prepared']).read_text(encoding='utf8'))

        tags.extend((tag, row['id']) for m in prepared['math'] for tag in re.findall(r'\\tag\*?\{([^}]+)\}', m['source']))

    duplicate_tags = [tag for tag, count in collections.Counter(t for t, _ in tags).items() if count>1]

    assert not duplicate_tags, ('Duplicate equation tags', duplicate_tags)

    receipt = {'status': 'CHECK_ONLY_PASS' if args.check_only else 'PASS', 'strategy': 'changed-section Pandoc parse; untouched HTML/math retention',

               'baseline': str(BASELINE), 'revision': str(ROOT), 'renderer_changed': sha((ROOT/'build/render_engine.js').read_bytes())!=sha((BASELINE/'build/render_engine.js').read_bytes()),

               'chapters': reports, 'duplicate_equation_tags': duplicate_tags, 'total_display_tags': len(tags),

               'lettered_equation_tags': [t for t, _ in tags if re.fullmatch(r'\d+\.\d+[a-z]+', t)]}

    if not args.check_only:

        updates = {key: updated for key, _, updated in pending}

        for key, prepared, updated in pending:

            dump(ROOT/updated['prepared'], prepared)

        dump(ROOT/'chapter_manifest.json', [updates.get(row['id'], row) for row in current_rows])

        dump(ROOT/'records/time_space_prepared_sync.json', receipt)

    print(json.dumps({'status': receipt['status'], 'changed_chapters': [x['chapter'] for x in reports],

                      'changed_sections': sum(len(x['revised_sections']) for x in reports), 'duplicate_equation_tags': duplicate_tags,

                      'total_display_tags': len(tags)}))



if __name__ == '__main__':

    main()

