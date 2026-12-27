"""Compare the variable update against verified Conventional Notation r15."""
from pathlib import Path
import sys,json,hashlib,re,collections
import pypdf
import pypdf.filters as limits
limits.MAX_DECLARED_STREAM_LENGTH=128*1024**2
import pypdfium2 as pdfium
A=Path(__file__).resolve().parent
W=A.parent
E=W/'edition'
F=E/'build'
OUT=W/'output/aera_r19_Private_Review.pdf'
B=W.with_name('r15-final')
REF=B/'output/aera_Theory_Paper_Conventional_Notation_r15_Publication_Candidate.pdf'
import os,csv
H=Path(os.environ.get('AERA_OLD_KIT',W.with_name('r13-check-u2x7pnx3')/'kit/aera_r13_Publication_Completion'))
AUTH=W/'r15_baseline.json'
J=W/'jobs15'
TRANSFER={} # r16 preserves all prose anchor IDs
def read(p):return json.loads(Path(p).read_bytes())
def dump(p,d):
    p=Path(p)
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_bytes((json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode('utf8'))
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def fingerprint(data):
    return hashlib.sha256(json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode('utf8')).hexdigest()
def unchanged_fields(rows,*keys):
    return [[r[k] for k in keys] for r in rows]
def refs(edition):
    x=read(edition/'records/cross_volume_link_verification.json')['references']
    return unchanged_fields(x,'chapter','label','target_anchor')
def fig_ids(edition):
    rows=read(edition/'records/placements.json')
    return unchanged_fields(rows,'figure_id','figure_number','chapter','target_section')
def sections(edition):
    return [{k:v for k,v in x.items() if k!='page'} for name in ['section_navigation','unnumbered_heading_navigation'] for x in read(edition/f'records/{name}.json')]
HEADING_CHANGES={}
def heading_deltas():
    changes=[]
    old=sections(B/'edition')
    for prior, current in zip(old,sections(E),strict=True):
        if prior['title']==current['title']:continue
        key=prior['anchor']
        assert key==current['anchor'] and key not in HEADING_CHANGES
        HEADING_CHANGES[key]=prior['title'],current['title']
        changes.append(dict(anchor=key,original=prior['title'],revised=current['title']))
        prior['title']=current['title']
    assert old==sections(E)
    dump(A/'HEADING_CHANGES.json',changes)
    return changes
def prep_checks(edition):
    chapters={}
    for row in read(edition/'chapter_manifest.json'):
        obj=read(edition/row['prepared'])
        math=obj['math']
        tags=[tag for m in math if m['display'] for tag in re.findall(r'\\tag\*?\{([^}]+)\}',m['source'])]
        graph=re.findall(r'<figure class="atlas-figure"[^>]*data-atlas-id="([^"]+)"',obj['html'])
        chapters[row['id']]=dict(title=row['displayTitle'],number=row['number'],group=row['group'],expressions=len(math),displays=sum(bool(m['display']) for m in math),numbered=len(tags),tags_sha256=fingerprint(tags),figures=len(graph),figure_order_sha256=fingerprint(graph),source_math_sha256=fingerprint([[m['source'],m['display']] for m in math]),markdown_sha256=sha(edition/row['path']),prepared_sha256=sha(edition/row['prepared']))
    return chapters
def walk_outline(outline,depth=0):
    for item in outline:
        if isinstance(item,list):yield from walk_outline(item,depth+1)
        else:yield item,depth
def front_pixels(path):
    pages=[]
    doc=pdfium.PdfDocument(path)
    for n in range(4):
        p=doc[n];bmp=p.render(scale=1.25)
        px=bmp.to_pil().convert('RGB')
        pages.append(dict(page=n+1,sha256=hashlib.sha256(px.tobytes()).hexdigest(),dimensions=list(px.size)))
        bmp.close();p.close()
    doc.close()
    return pages
def link_targets(p):
    dest=p.named_destinations
    loc={name:p.get_destination_page_number(d) for name,d in dest.items()}
    assert all(i is not None and 0<=i<len(p.pages) for i in loc.values())
    outline=[(o.title,depth,p.get_destination_page_number(o)) for o,depth in walk_outline(p.outline)]
    assert all(i is not None and 0<=i<len(p.pages) for _,_,i in outline)
    return {k:v+1 for k,v in loc.items()},[(title,depth,i+1) for title,depth,i in outline]
def locator_phrases(nav):
    return sorted(re.sub(r'\s+','',m['phrase']) for m in nav['caption_or_section_mentions_without_known_target'])
def front_sources(edition):
    return {x.name:sha(x) for x in sorted((edition/'front_matter').iterdir()) if x.is_file()}
def identities(edition,path):
    nav=read(edition/'records/final_navigation_verification.json')
    with pypdf.PdfReader(path) as src:
        dest,out=link_targets(src)
        att=read(edition/'publication/reconstruction/ATTACHMENT_MANIFEST.json')
        assert sorted(src.attachments)==sorted(x['name'] for x in att['attachments'])
        for x in att['attachments']:
            docs=src.attachments[x['name']]
            assert len(docs)==1 and hashlib.sha256(docs[0]).hexdigest()==x['sha256']
        record=dict(name_count=len(dest),name_set_sha256=fingerprint(sorted(dest)),
             outlines=len(out),titles_and_levels_sha256=fingerprint([(t,d) for t,d,i in out]),
             title=src.metadata.title,author=src.metadata.author,subtitle=src.metadata.subject,
             attachment_manifest=att,preserved_front_matter_sources=front_sources(edition),
             protected_front_pages_90dpi_RGB=front_pixels(path),chapters=prep_checks(edition),
             section_count=len(sections(edition)),source_section_identity_sha256=fingerprint(sections(edition)),
             cross_chapter_links=refs(edition),figure_bindings_sha256=fingerprint(fig_ids(edition)),
             inherited_plain_section_references=locator_phrases(nav),
             links=nav['local_link_annotations'],pages=len(src.pages),chapter_starts=read(edition/'records/master_assembly.json')['chapter_start_pages'])
    return record
def baseline():
    key=sha(REF)
    witness=read(AUTH)[REF.name]
    assert key==witness['sha256']==read(B/'assembly/FINAL_CHECKS.json')['sha256']
    assert witness['pages']==3482 and witness['bytes']==REF.stat().st_size
    assert len(list(csv.DictReader((H/'review/approved44.csv').open(encoding='utf-8-sig'))))==44
    assert REF.stat().st_size==read(B/'assembly/SEAL.json')['bytes']
    assert sha(B/'edition/chapter_manifest.json')==read(B/'edition/CURRENT_EDITION.json')['chapter_manifest_sha256']
    print('Confirming Conventional Notation r15',key,flush=True)
    files={r["name"]:r["sha256"] for r in csv.DictReader((H/"reference/attachments.csv").open(encoding="utf-8-sig"))}
    assert files=={r['name']:r['sha256']for r in read(B/'assembly/SEAL.json')['attachments']}
    assert len(files)==3
    old=B/'edition'
    info=identities(old,REF)
    assert info['pages']==read(B/'edition/CURRENT_EDITION.json')['counts']['pages']
    assert info['attachment_manifest']['attachments']==read(B/'assembly/SEAL.json')['attachments']
    assert info['chapters']==read(B/'assembly/final_identity.json')['chapters']
    texts=read(old/'records/final_page_text.json')
    mentions=collections.Counter(re.findall(r'Figure\s+((?:\d+|N)\.\d+)(?!\d)','\n'.join(texts)))
    assert len(texts)==info['pages']
    dump(A/'reference_counts.json',mentions)
    info.update(release_sha256=key,edition='Conventional Notation r15',
          volume_pdfs={p.stem:sha(p) for p in sorted((old/'output/volumes').glob('*.pdf'))},
          source_receipts={n:sha(B/'assembly'/n) for n in ('BUILD_INPUTS.json','FINAL_CHECKS.json','PRESERVATION.json')})
    dump(A/'old_figure_pages.json',[dict(figure_id=r['figure_id'],figure_number=r['figure_number'],physical_page=r['final_pdf_page'],section=r['target_section'],asset=r['source_asset']) for r in read(old/'records/placements.json')])
    print(len(info['chapters']),info['name_count'],info['outlines'],info['section_count'])
    dump(A/'baseline.json',info)
    from sync_figures import capture
    capture(old)
if __name__=='__main__':baseline()
