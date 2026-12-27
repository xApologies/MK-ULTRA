"""Reconcile browser layout, unit positions and final PDF evidence."""
from checks import *
from wrap import scientific
def verify():
    rec=read(A/'PRESERVATION.json')
    assert rec['status']=='PASS'
    status=read(A/'PAGE_SCAN.json')
    assert status['status']=='PASS' and status['unresolved']==0 and status['pages']==rec['pages']
    seal=read(A/'SEAL.json')
    assert rec['pdf_sha256']==status['pdf_sha256']==seal['sha256']==sha(OUT)
    m=read(A/'math_locations.json');k=read(A/'key_locations.json')
    occ=read(A/'occ_locations.json')
    flags=read(A/'LOCATORS_CONFIRMED.json')['flags']
    placed=read(A/'LOCATORS.json')
    assert not flags and not placed['flags'] and not placed['partial']
    assert placed['totals']['math']==rec['total']['expressions']
    assert placed['totals']['figure']==rec['total']['figures']
    assert placed['totals']['key']==sum(map(len,k.values()))
    assert placed['totals']['occ']==sum(map(len,occ.values()))
    for ch in read(E/'chapter_manifest.json'):
        cid=ch['id']
        h=read(E/ch['prepared'])['html']
        assert set(occ[cid])==set(re.findall(r'data-occ="([^"]+)"',h)),cid
        assert set(k[cid])==set(re.findall(r'data-key="([^"]+)"',h)),cid
        for group in (occ[cid],k[cid]):
            for target,point in group.items():
                assert point['pages'] and point['boxes'],(cid,target)
                assert set(point['pages'])=={q[0]for q in point['boxes']},(cid,target)
                assert all(1<=p<=rec['pages'] and 0<=x0<x1<=613 and 0<=y0<y1<=793 for p,x0,y0,x1,y1 in point['boxes']),(cid,target,point)
    # Follow every legacy and every newly assigned prose anchor into its exact inline body.
    row=next(r for r in read(E/'chapter_manifest.json')if r['id']=='C19')
    prior=read(B/'edition'/row['prepared'])['html']
    current=read(E/row['prepared'])
    inherited={x['occurrence']:x for x in read(B/'assembly/C19_PROSE_TO_MATH.json')}
    links=[]
    routes=read(F/'corridor_bindings.json')
    assert set(inherited)==set(routes)
    with pdfium.PdfDocument(OUT) as doc:
        for key,(token,name,nth)in routes.items():
            source=current['math'][token]['source']
            prior_match=re.search(r'<span data-occ="'+key+'">([^<>]*)</span>',prior)
            assert prior_match,(key,token)
            old=inherited[key]['identifier'] if key in inherited else prior_match[1]
            indices=[x.start()for x in re.finditer(re.escape(r'\mathrm{'+name+'}'),source)]
            idx=indices[nth]
            mark=occ['C19'][key]
            assert set(mark['pages'])<=set(m['C19'][str(token)]['pages'])
            (n,x,y,x2,y2),=mark['boxes']
            page=doc[n-1]
            text=page.get_textpage()
            value=text.get_text_bounded(x-.7,792-y2-.7,x2+.7,792-y+.7)
            text.close();page.close()
            assert name in ''.join(value.split()),(key,name,n,value)
            links.append(dict(occurrence=key,chapter='C19',token=token,offset=idx,prior=old,identifier=name,pdf_page=n,pdf_text=value,box=[x,y,x2,y2]))
    segments=read(F/'display_segments.json')
    assert set(segments)=={'769','818'}
    proof={}
    for n,record in segments.items():
        assert record['source']==current['math'][int(n)]['source']
        mark=m['C19'][n]
        assert len(mark['boxes'])==len(record['parts']),(n,mark)
        proof[n]=dict(record,pages=mark['pages'],boxes=mark['boxes'])
    dump(A/'DISPLAY_FLOW.json',proof)
    dump(A/'C19_PROSE_TO_MATH.json',links)
    assert len(read(A/'LOCATORS_CONFIRMED.json')['tags'])==rec['total']['numbered']
    checks=read(A/'measured_blocks.json')
    assert sum(x['panels']for x in checks)==rec['total']['displays']
    assert sum(x['tags']for x in checks)==rec['total']['numbered']
    assert all(not x['spills'] and not x['crowded_numbers'] for x in checks)
    prose_check=dict(checked=sum(x['prose']['checked']for x in checks),review=[dict(chapter=x['chapter'],**flag)for x in checks for flag in x['prose']['flags']])
    keys=read(A/'KEYS.json')
    apart=[x['key']for x in keys if x['together'] is False]
    reflows=[]
    deformat=scientific
    for x in read(F/'layout_overrides.json'):
        assert deformat(x['original'])==deformat(x['replacement']),x['tag']
        chapter=x['chapter'];token=x['token']
        anchor=m[chapter][str(token)]
        assert anchor['tag']==x['tag']
        row=next(r for r in read(E/'chapter_manifest.json') if r['id']==chapter)
        assert read(E/row['prepared'])['math'][token]['source']==x['original']
        reflows.append(dict(chapter=chapter,token=token,tag=x['tag'],physical_pages=anchor['pages'],linebreaks=x['replacement'].count(r'\\[.35em]')))
    fonts=read(A/'FONT_COVERAGE.json')
    assert fonts['reader']==seal['sha256']
    glyphs=read(A/'GLYPH_INDEX_CHECK.json')
    assert glyphs['reader']==seal['sha256'] and glyphs['counts']['pages']==rec['pages']
    assert glyphs['counts']['two_byte_codes']>0 and not glyphs['zero_glyphs'],glyphs['zero_glyphs'][:5]
    receipt=dict(sha256=seal['sha256'],pages=rec['pages'],reference_pages=rec['baseline_pages'],expressions=placed['totals']['math'],figures=placed['totals']['figure'],verified_tag_pages=rec['total']['numbered'],
        keys=len(keys),prose_occurrences=placed['totals']['occ'],prose_only_keys=sum(x['together'] is None for x in keys),apart=apart,spills=0,crowded_tags=0,fragments_without_page=0,
        controls='KaTeX browser layout and temporary paper-local URI positions in unit PDFs. Only validated manuscript links retained in final reader. All XObject positions and equation boxes referenced to actual unit pages. Every final body content stream hash compared with the corresponding unit in its original group. No claim of an analytical proof of every possible overlap.',
        reflowed=reflows,prose_layout=prose_check,minor_width_adjustments={x['chapter']:x['scaled'] for x in checks if x['scaled']},
        font_count=len(fonts['font_resources']),unicode_mapping_warning_pages=len(fonts['unicode_errors']),
        unembedded_or_missing_tounicode=len(fonts['unembedded_or_missing_tounicode']),
        records={f:sha(A/f) for f in ['SEAL.json','CHECKPOINT.json','PRESERVATION.json','FONT_COVERAGE.json','PAGE_SCAN.json','LOCATORS.json','LOCATORS_CONFIRMED.json','KEYS.json','measured_blocks.json','math_locations.json','key_locations.json','occ_locations.json','figure_locations.json','effective_figure_inputs.json','BUILD_INPUTS.json','C19_PROSE_TO_MATH.json']})
    receipt['identity_glyph_codes_checked']=glyphs['counts']['two_byte_codes']
    receipt['missing_identity_glyph_indices']=len(glyphs['zero_glyphs'])
    receipt['records']['GLYPH_INDEX_CHECK.json']=sha(A/'GLYPH_INDEX_CHECK.json')
    dump(A/'FINAL_CHECKS.json',receipt)
    print(json.dumps({k:v for k,v in receipt.items() if k not in ('records','controls','reflowed','minor_width_adjustments')},indent=2))
if __name__=='__main__':verify()
