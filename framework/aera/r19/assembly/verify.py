"""Verify the conventional edition against the editorial baseline and rendered units."""
from checks import *
import csv
from assemble_master import content_hashes

def verify_sealed():
    base=read(A/'baseline.json')
    meta=read(E/'records/master_assembly.json')
    cx=read(E/'records/assembly_context.json')
    nav=read(E/'records/final_navigation_verification.json')
    pdf=read(A/'SEAL.json')
    actual=identities(E,OUT)
    dump(A/'final_identity.json',actual)
    changed_titles=heading_deltas()
    equal=['title','author','subtitle','attachment_manifest','section_count','cross_chapter_links','figure_bindings_sha256','inherited_plain_section_references']
    dump(A/'reference_delta.json',dict(baseline=base['cross_chapter_links'],current=actual['cross_chapter_links']))
    # Validate both historical citation changes independently of printed counts.
    attr='inherited_plain_section_references'
    prior=collections.Counter(base[attr])
    expected=prior.copy()
    assert sum(expected.values())==67
    assert not expected['§94.16']
    dm=next(x for x in read(E/'chapter_manifest.json')if x['id']=='DarkMatter')
    locator='The historical formulation (source §94.16) asked for the following stronger package'
    assert (E/dm['path']).read_text(encoding='utf8').count(locator)==1
    assert read(E/dm['prepared'])['html'].count(locator)==1
    cited=[r for r in nav['caption_or_section_mentions_without_known_target'] if r['phrase']=='§94.16']
    assert len(cited)==1 and not cited[0]['inherited_from_baseline']
    from pymupdf import open as openpdf
    with openpdf(OUT) as check:
        printed=' '.join(check[cited[0]['page']-1].get_text().split())
        assert locator in printed and '(4.86)' in printed,printed
    expected['§94.16']+=1
    src={v['id']:read(E/v['prepared'])['html'] for v in read(E/'chapter_manifest.json')}
    assert src['Quantum'].count('source §§84.5–84.11')==1
    assert src['DarkMatter'].count('source §99.1)')==1
    assert expected['§84.11']>=0 and expected['§99.1']==1
    dump(A/'plain_locator_delta.json',dict(previous=base[attr],expected=sorted(expected.elements()),observed=actual[attr],reason='CIT14-04 incorporates the endpoint into a range. CIT14-05 identifies the source of the protected tuple.'))
    base={**base,attr:sorted(expected.elements())}
    relink=[['C17','The remaining historical normalization question is isolated below','section-32-391'],['C17','The distinct historical spectral conventions are compared below','section-32-391']]
    assert base['cross_chapter_links'].count(relink[0])==actual['cross_chapter_links'].count(relink[1])==1
    base={**base,'cross_chapter_links':[relink[1] if row==relink[0] else row for row in base['cross_chapter_links']]}
    # Preserve link order, chapter, destination and multiplicity. Only the visible return criterion changed.
    old19=['C19','conditional two-traversal return appear in §34.924','section-34-924']
    now19=['C19','conditions for return after two traversals appear in §34.924','section-34-924']
    assert base['cross_chapter_links'].count(old19)==actual['cross_chapter_links'].count(now19)==1
    assert old19 not in actual['cross_chapter_links'] and now19 not in base['cross_chapter_links']
    base={**base,'cross_chapter_links':[now19 if row==old19 else row for row in base['cross_chapter_links']]}
    mismatch=[k for k in equal if base[k]!=actual[k]]
    assert not mismatch,mismatch
    front=actual['protected_front_pages_90dpi_RGB']
    old=base['protected_front_pages_90dpi_RGB']
    assert old[:3]==front[:3] and len(old)==len(front)==4
    assert (old[3]==front[3])==(base['preserved_front_matter_sources']['AERA_Abstract.md']==actual['preserved_front_matter_sources']['AERA_Abstract.md'])
    dump(A/'front_changes.json',dict(r15=old,r19=front,changes=read(W/'r19_delta.json')['abstract']))

    assert actual['name_count']==base['name_count'] and actual['outlines']==base['outlines']
    assert actual['preserved_front_matter_sources']=={**base['preserved_front_matter_sources'],'AERA_Abstract.md':read(W/'r19_delta.json')['abstract']}
    assert actual['preserved_front_matter_sources']==read(A/'BUILD_INPUTS.json')['front']
    assert pdf['sha256']==sha(OUT) and pdf['unbound_sha256']==nav['output_sha256']
    assert b'locator.invalid' not in (F/'AERA_Illustrated_final_unbound.pdf').read_bytes()
    assert pdf['pages']==meta['actual_pages']==nav['pages']==actual['pages']
    assert cx['nature_before_graviton'] and cx['chapter_order'][-1]=='QMO-FINAL'
    assert set(actual['chapters'])==set(base['chapters'])
    assert list(base['chapter_starts'])==cx['chapter_order']==list(actual['chapter_starts'])
    rows=read(E/'chapter_manifest.json')
    chapters=[];metrics=[];groups=[];sums=collections.Counter()
    page_map=meta['chapter_start_pages'];prev=base['chapter_starts']
    assert page_map==read(A/'expected_offsets.json')['chapters']
    rendered={};tags=[]
    for g in meta['volumes']:
        key=g['group'];path=F/'volumes'/key
        receipt=read(path/'receipt.json')
        assert receipt['no_blank_pages'] and receipt['math_render_count_verified']
        assert not receipt['math_layout']['remainingOverflow']
        assert not any(f['horizontalOverflow'] or f['exceedsPageHeight'] for f in receipt['figure_layout'])
        assert receipt['volume_front_pages']==receipt['artificial_intra_chapter_boundaries']==0
        assert g['pages']==receipt['pages'] and sha(E/'output/volumes'/(key+'.pdf'))==receipt['pdf_sha256']
        groups.append(dict(group=key,pages=g['pages'],start=meta['volume_start_pages'][key],sha256=receipt['pdf_sha256'],equal_baseline=receipt['pdf_sha256']==base['volume_pdfs'].get(key)))
        for i,chapter in enumerate(receipt['chapter_render_receipts']):
            cid=chapter['chapter']
            assert cid not in rendered
            rendered[cid]=chapter
            mfile=path/f'unit-{i:03d}/metrics.json'
            if mfile.is_file():
                met=read(mfile)
                assert not met['errors'] and not met['mathLayout']['remainingOverflow']
                assert all(x['loaded'] and x['width'] and x['height'] for x in met['images']),cid
                assert met['displayEquations']==met['mathLayout']['checked']
                assert met['displayEquations']+met['inlineEquations']==chapter['math_expressions']
                assert not any(f['horizontalOverflow'] or f['exceedsPageHeight'] for f in met['figureLayout'])
                metrics.append(dict(group=key,chapter=cid,math_blocks=met['displayEquations'],images=len(met['images']),scaled_blocks=len(met['mathLayout']['scaled']),sha256=sha(mfile)))
    assert set(rendered)==set(page_map)
    offsets={};texts=read(E/'records/final_page_text.json')
    mentioned=collections.Counter(re.findall(r'Figure\s+((?:\d+|N)\.\d+)(?!\d)','\n'.join(texts)))
    initial=collections.Counter(read(A/'reference_counts.json'))
    delta={'previous':sum(initial.values()),'current':sum(mentioned.values()),'increases':dict(mentioned-initial),'decreases':dict(initial-mentioned)}
    def mentions(edition):
        import html
        template=r'Figure\s+((?:\d+|N)\.\d+)(?!\d)'
        return collections.Counter(re.findall(template,html.unescape(re.sub(r'<[^>]+>','','\n'.join(read(edition/x['prepared'])['html']for x in read(edition/'chapter_manifest.json'))))))
    old_refs=mentions(B/'edition');new_refs=mentions(E)
    # Compare inscriptions on every revised diagram. These are live SVG text
    # with their own link boxes, independent of the corresponding captions.
    import xml.etree.ElementTree as ET
    previous=read(A/'figure_baseline.json')
    inscriptions=[]
    for fig in read(A/'effective_figure_inputs.json'):
        if not fig['changed_asset']:continue
        fid=fig['figure_id']
        for root,path,counter in [(E,fig['included_asset'],new_refs),(B/'edition',previous[fid]['asset'],old_refs)]:
            if not path.endswith('.svg'):continue
            tree=ET.parse(root/path)
            for text in tree.iter('{http://www.w3.org/2000/svg}text'):
                phrase=''.join(text.itertext())
                for ref in re.findall(r'Figure\s+((?:\d+|N)\.\d+)(?!\d)',phrase):
                    counter[ref]+=1
                    inscriptions.append(dict(edition='r19' if root==E else 'r15',figure=fig['number'],target=ref,visible_text=phrase,asset_sha256=sha(root/path)))
    assert dict(new_refs-old_refs)==delta['increases'] and dict(old_refs-new_refs)==delta['decreases'],delta
    delta['check']='Change compared with prepared HTML and live text in the replaced vectors'
    delta['vector_references']=inscriptions
    for i,row in enumerate(rows):
        key=row['id']; now=actual['chapters'][key];old=base['chapters'][key];ch=rendered[key]
        ix=rows[i+1]['id'] if i<len(rows)-1 else None
        count=(page_map[ix] if ix else actual['pages']+1)-page_map[key]
        nprev=(prev[ix] if ix else base['pages']+1)-prev[key]
        assert count==ch['pages']
        assert now['expressions']==ch['math_expressions'] and now['figures']==ch['figures']
        identity_fields=['title','number','group','displays','numbered','tags_sha256','figures','figure_order_sha256']
        assert all(old[k]==now[k] for k in identity_fields),(key,[(k,old[k],now[k]) for k in identity_fields if old[k]!=now[k]])
        for k in ['expressions','displays','numbered','figures']:sums[k]+=now[k]
        tags_here=[tag for m in read(E/row['prepared'])['math'] if m['display'] for tag in re.findall(r'\\tag\*?\{([^}]+)\}',m['source'])]
        shown={}
        for pi in range(page_map[key],page_map[key]+count):
            for t in re.findall(r'\(((?:\d+|N)\.\d+[a-z]*)\)',re.sub(r'\s+','',texts[pi-1])):
                if t in tags_here:shown.setdefault(t,[]).append(pi)
        assert set(shown)==set(tags_here),(key,set(tags_here)-set(shown))
        tags.extend(dict(chapter=key,tag=tag,matching_pages=sorted(set(shown[tag]))) for tag in tags_here)
        offsets[key]=dict(group=row['group'],start=page_map[key],end=page_map[key]+count-1,pages=count,baseline_start=prev[key],baseline_count=nprev,page_delta=count-nprev,volume_start=meta['volume_start_pages'][row['group']])
        chapters.append(dict(chapter=key,**offsets[key],math_expressions=now['expressions'],baseline_math=old['expressions'],math_sources_identical=now['source_math_sha256']==old['source_math_sha256'],numbered=now['numbered'],ordered_tags_equal=True,figures=now['figures'],ordered_figure_ids_equal=True))
    dump(A/'chapter_pages.json',offsets);dump(A/'equation_labels.json',tags)
    assert sums['expressions']==sum(x['math_expressions']for x in rows) and sums['displays']==6656 and sums['numbered']==6597 and sums['figures']==2250,sums
    assert sums['numbered']==nav['printed_original_equation_labels']
    assert nav['status']=='PASS' and nav['named_destinations']==actual['name_count']
    assert not any(nav[k] for k in ['missing_equation_labels','invalid_destinations','assembly_text_discrepancies','replacement_characters'])
    assert nav['rendered_volume_page_text_preserved']==len(texts)-meta['front_matter_pages']
    assert nav['contents_chapter_links']==len(rows) and nav['explicit_atlas_section_links']==sums['figures']
    assert len(actual['cross_chapter_links'])==meta['source_links_restored']
    locations={'foreword':2,'abstract':4,'notation-guide':5,'contents':6}
    locations.update({'chapter-'+str(r['number']):page_map[r['id']] for r in rows})
    locations.update({s['anchor']:s['page'] for s in cx['sections']})
    locations.update({a['old_anchor']:a['page'] for a in cx['administrative_anchor_aliases']})
    placements=read(E/'records/placements.json')
    locations.update({n['figure_id']:n['final_pdf_page'] for n in placements})
    locations.update({a['old_id']:a['page'] for a in nav['figure_replacement_alias_verification']})
    front=meta['front_matter_pages']
    assert front==6
    expected=read(A/'rendered_streams.json')
    with pypdf.PdfReader(OUT,strict=True) as f:
        xref=dict(strict=True,trailer_size=int(f.trailer['/Size']),max_xref=max(k for g,r in f.xref.items() if g!=65535 for k in r))
        assert xref['trailer_size']>xref['max_xref'],xref
        targets,outline=link_targets(f)
        assert targets==locations,[(x,targets.get(x),locations.get(x)) for x in set(targets)|set(locations) if targets.get(x)!=locations.get(x)][:10]
        assert [n for t,d,n in outline if d==0]==[2,4,5,6]+list(page_map.values())
        assert [n for t,d,n in outline if d>0]==sorted([x['page'] for x in cx['sections']+cx['unnumbered_headings']])
        assert fingerprint(sorted(k for k in targets ))==base['name_set_sha256']
        restored=[]
        for t,d,p in outline:
            key='section-'+t.split(' ',1)[0].replace('.','-')
            if key in HEADING_CHANGES:
                old,new=HEADING_CHANGES[key]
                assert new in t
                t=t.replace(new,old,1)
            restored.append((t,d))
        assert fingerprint(restored)==base['titles_and_levels_sha256']
        verified=[]
        body_xobjects=[]
        for i,p in enumerate(f.pages):
            sig=content_hashes(p)
            assert sig[1:-1]==expected[i],(i+1,'rendered body stream changed')
            verified.append(sig[1:-1])
            if p['/Resources'].get('/XObject'):
                body_xobjects.append(i+1)
        assert len(verified)==len(expected)==len(texts)
        nlinks=sum(len(p.get('/Annots',[])) for p in f.pages)
        assert nlinks==nav['local_link_annotations']
    dump(A/'figure_pages.json',[dict(figure_id=r['figure_id'],figure_number=r['figure_number'],physical_page=r['final_pdf_page'],section=r['target_section'],asset=r['source_asset']) for r in placements])
    report=dict(status='PASS',pdf=OUT.name,pdf_sha256=pdf['sha256'],baseline_pdf_sha256=base['release_sha256'],pages=len(texts),baseline_pages=base['pages'],difference=len(texts)-base['pages'],xref=xref,
       reason='The natural-flow reader follows the chapter builds. Physical offsets include title, Foreword, Abstract, notation guide and regenerated contents. The chapter table records each change.',
       baseline_fields_equal=[field for field in equal if field!=attr], historical_locators=read(A/"plain_locator_delta.json"),total=sums,body_streams_unchanged_pages=len(verified),rendered_input_streams_sha256=fingerprint(expected),
       references=dict(valid_named_targets=len(targets),outline_entries=len(outline),links=nlinks,links_before=base['links'],explicit_cross_references=len(actual['cross_chapter_links']),temporary_annotation_urls=0,figure_mentions=delta,
            chapter_contents_links=nav['contents_chapter_links'],figure_section_links=nav['explicit_atlas_section_links'],
            preserved_plain_locators=len(actual['inherited_plain_section_references']),invalid_destinations=[],
            scope='Bounds checked for every link and outline. Every named destination resolves to its current section, chapter, figure, front page or verified alias. Historical plain locators match the source-bound changes recorded in plain_locator_delta.json. Multiple parenthesized references to an equation can occur on different pages.'),
       qmo=actual['attachment_manifest'],unchanged_final_qmo_chapter=actual['chapters']['QMO-FINAL']==base['chapters']['QMO-FINAL'],
       verification='All underlying body PDF streams hash-identical from rendered groups into the sealed output. Title and Foreword compared pixel-for-pixel. Approved abstract change bound to its source and separate page verification. Historical recovery files verified from the sealed reader without executing them. The native QMO is separate.',
       chapters=chapters,volume_groups=groups,unit_metrics=metrics)
    assert report['unchanged_final_qmo_chapter']
    def body_pixels(path,n):
        with pdfium.PdfDocument(path) as doc:
            pg=doc[n-1]
            bmp=pg.render(scale=2,crop=(0,32,0,0))
            px=bmp.to_pil().convert('RGB')
            digest=hashlib.sha256(px.tobytes()).hexdigest()
            bmp.close();pg.close()
            return digest
    qmo_pixels=[]
    for i in range(offsets['QMO-FINAL']['pages']):
        old_no=prev['QMO-FINAL']+i
        new_no=page_map['QMO-FINAL']+i
        old_hash=body_pixels(REF,old_no)
        new_hash=body_pixels(OUT,new_no)
        assert old_hash==new_hash,('QMO body pixels',old_no,new_no)
        qmo_pixels.append(dict(r15=old_no,r19=new_no,RGB_144dpi_sha256=new_hash))
    report['qmo_pixels_excluding_32pt_folio_strip']=qmo_pixels
    report['unchanged_chapter_fields']=identity_fields
    report['intentional_heading_and_bookmark_readings']=changed_titles
    report['pages_with_xobject_resources']=body_xobjects
    report['unchanged_prepared_count']=sum(actual['chapters'][k]['prepared_sha256']==v['prepared_sha256'] for k,v in base['chapters'].items())
    assert sha(REF)==base['release_sha256']
    before=read(A/'old_figure_pages.json')
    after=read(A/'figure_pages.json')
    assert [x['figure_id'] for x in before]==[x['figure_id'] for x in after]
    moved=[dict(figure_id=x['figure_id'],figure_number=x['figure_number'],previous=x['physical_page'],current=y['physical_page']) for x,y in zip(before,after,strict=True) if x['physical_page']!=y['physical_page']]
    dump(A/'figure_reflow.json',moved)
    report['figures_on_different_pages']=len(moved)
    with pdfium.PdfDocument(OUT) as d:
        for no in [1,5,6,len(d)]:
            page=d[no-1];bmp=page.render(scale=1)
            bmp.to_pil().save(A/f'page_{no}.png')
            bmp.close();page.close()
    dump(A/'PRESERVATION.json',report)
    print(json.dumps({k:report[k] for k in ['status','pages','difference','total','references']}),flush=True)

if __name__=='__main__':verify_sealed()
