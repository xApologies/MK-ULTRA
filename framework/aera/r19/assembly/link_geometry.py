"""Validate visible labels, page geometry and explicit clickable section targets after final serialization."""
from checks import *
sys.path.insert(0,str(B.parent/'r05-working/deps05'))
import pymupdf as fitz
def run():
    pts=read(A/'figure_locations.json')
    tails={x['figure']:x for x in read(A/'caption_continuations.json')}
    captions=read(E/'records/placements.json')
    sections={v['section']:v['page'] for v in read(E/'records/section_navigation.json')}
    for a in read(E/'records/retired_administrative_alias_verification.json')['aliases']:
        sections[a['old_anchor'].removeprefix('section-').replace('-','.')]=a['page']
    rows=[];miss=[];used=set()
    annotations=collections.defaultdict(list)
    with pypdf.PdfReader(OUT)as reader:
        pageids={p.indirect_reference.idnum:i for i,p in enumerate(reader.pages)}
        for i,page in enumerate(reader.pages):
            for ref in page.get('/Annots',[]):
                obj=ref.get_object();dest=obj.get('/Dest')
                if not isinstance(dest,list):continue
                x,l,r,u=map(float,obj['/Rect'])
                annotations[i+1].append(dict(page=pageids[dest[0].idnum],xref=ref.idnum,**{'from':fitz.Rect(x,792-u,r,792-l)}))
    
    def tidy(s):return re.sub(r'\s+','',s)
    with fitz.open(OUT)as doc:
        for x in captions:
            id=x['figure_id'];loc=pts[id]
            n=x['final_pdf_page']
            assert [n]==loc['pages'] and 1<=n<=len(doc)
            (_,x0,y0,x1,y1),=loc['boxes']
            assert 45<x0<x1<567 and 46<y0<y1<747,(id,n,loc)
            p=doc[n-1]
            label='Figure'+x['figure_number']+'.'
            assert label in tidy(p.get_text()),(id,n)
            alias={'34.955':'34.954','34.1016':'34.1015'}.get(x['target_section'],x['target_section'])
            assert sections[alias]==sections[x['target_section']]
            cite='§'+alias
            destination=sections[x['target_section']]
            cp=tails.get(id,{}).get('section_reference_page',n)
            page=doc[cp-1]
            target=[]
            for link in annotations[cp]:
                if link['page']+1!=destination or (cp,link['xref'])in used:continue
                box=link['from']
                if cp==n and box.y1<y1-1:continue
                txt=page.get_textbox(box+(-2,-3,2,3))
                if cite in tidy(txt):target.append((link,txt))
            if not target:
                miss.append(dict(figure=id,page=n,section_page=cp,section=cite,destination=destination));continue
            link,txt=target[0];used.add((cp,link['xref']))
            rows.append(dict(id=id,image_page=n,section_page=cp,citation=cite,destination=destination,link=list(link['from']),page_text=txt))
            if len(rows)%150==0:fitz.TOOLS.store_shrink(100)
        edges=[]
        for row in read(A/'INLINE_LOCATOR_EDGES.json'):
            check=min(min(doc[z[0]-1].get_pixmap(matrix=fitz.Matrix(5,5),clip=fitz.Rect(z[1:]),colorspace=fitz.csGRAY,alpha=False).samples)for z in row['removed'])
            assert check>=240
            edges.append(dict(chapter=row['chapter'],token=row['token'],removed=row['removed'],darkest_sealed_360dpi=check))
        for row in read(A/'C19_LOCATOR_EDGES.json'):
            p,x,y,x2,y2=row['removed_link_edge']
            clip=fitz.Rect(x,y,x2,y2)
            im=doc[p-1].get_pixmap(matrix=fitz.Matrix(3,3),clip=clip,colorspace=fitz.csGRAY,alpha=False)
            edges.append(dict(id=row['occurrence'],darkest_pixel=min(im.samples),page=p))
            assert min(im.samples)>=240
    report=dict(input_sha256=sha(OUT),figure_labels_and_plot_positions=len(captions),section_link_count=len(rows),continuations=len(tails),issues=miss,footer_fragments=edges,verified=rows)
    print(len(rows),len(miss),miss[:4],edges)
    dump(A/'FINAL_FIGURE_LINKS.json',report)
    assert not miss
if __name__=='__main__':run()

