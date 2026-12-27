"""Seal a rebuilt reader with the separately versioned, byte-preserved QMO attachments.

This restores sealed historical attachments; it does not rebuild or alter the native
registry, rebind old mathematics to Nature, or execute any recovered research code.
"""
from pathlib import Path
import argparse,hashlib,json
import pypdf.filters as limits
limits.MAX_DECLARED_STREAM_LENGTH=512*1024**2
from pypdf import PdfReader,PdfWriter
E=Path(__file__).resolve().parents[1]
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(8*1024**2),b''):h.update(b)
    return h.hexdigest()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
    nav=json.loads((E/'records/final_navigation_verification.json').read_text(encoding='utf8'))
    assert nav['status']=='PASS' and not nav['missing_equation_labels'] and not nav['invalid_destinations']
    source=E/'build/AERA_Illustrated_final_unbound.pdf'
    assert sha(source)==nav['output_sha256']
    attachment_root=E/'publication/reconstruction'
    manifest=json.loads((attachment_root/'ATTACHMENT_MANIFEST.json').read_text(encoding='utf8'))
    dest=a.output.resolve();assert not dest.exists(),'Refusing to overwrite a sealed reader'
    dest.parent.mkdir(parents=True,exist_ok=True)
    reader=PdfReader(source);writer=PdfWriter(reader,incremental=True)
    assert len(reader.pages)==nav['pages'] and not reader.attachments
    title=json.loads((E/'front_matter/title_page.json').read_text(encoding='utf8'))
    assert reader.metadata.title==title['pdf_title']
    # Explicitly carry Info into the final incremental trailer, visible in both
    # pypdf and MuPDF, by recording the edition as we bind the attachments.
    writer.add_metadata({'/AERAEdition':'Conventional notation r12'})
    for r in manifest['attachments']:
        p=attachment_root/r['name'];assert p.parent==attachment_root and p.name==r['name']
        assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256']
        writer.add_attachment(r['name'],p.read_bytes())
    writer.write(dest);writer.close();reader.close()
    final=PdfReader(dest)
    assert len(final.pages)==nav['pages'] and len(final.named_destinations)==nav['named_destinations']
    assert final.metadata.title==title['pdf_title']
    assert set(final.attachments)=={r['name'] for r in manifest['attachments']}
    for r in manifest['attachments']:
        data=final.attachments[r['name']];assert len(data)==1 and len(data[0])==r['bytes']
        assert hashlib.sha256(data[0]).hexdigest()==r['sha256']
    final.close()
    import pymupdf
    with pymupdf.open(dest)as view:
        assert '/Info' in view.pdf_trailer()
        assert view.metadata['title']==title['pdf_title'] and view.metadata['author']==title['attribution']
        assert view.metadata['subject']==title['subtitle'] and bool(view.metadata['keywords'])
    print(json.dumps({'status':'PASS','pdf':str(dest),'sha256':sha(dest),'bytes':dest.stat().st_size,
        'pages':nav['pages'],'named_destinations':nav['named_destinations'],
        'unbound_sha256':nav['output_sha256'],'attachments':manifest['attachments'],
        'native_qmo_modified_by_this_sealing_step':False,
        'attachment_scope':'Byte-preserved historical author-proofreading r04 reconstruction components. These do not contain the separate current maintained native corridor-geometry revision.'},ensure_ascii=False))
if __name__=='__main__':main()
