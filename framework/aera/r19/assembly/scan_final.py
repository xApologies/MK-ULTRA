"""Verify sealed page text, folios and Unicode only."""
from checks import *
import multiprocessing as mp
import io, csv, os
from pathlib import Path

def part(pair):
    lo,hi=pair
    d=pdfium.PdfDocument(OUT)
    rows=[]


    for i in range(lo,hi):
        p=d[i];size=p.get_size()
        assert max(abs(size[0]-612),abs(size[1]-792))<0.9,(i+1,size)
        page_text=p.get_textpage()
        text=page_text.get_text_range();page_text.close()
        footer_ok=(i==0 or bool(re.search(r'(?:^|\s)'+str(i+1)+r'\s*$',text)))
        body=re.sub(r'\s+\d+\s*$','',text).replace('aera | A Transduction Framework','').strip()
        flags=[]
        if not footer_ok:flags.append('folio')
        if not body:flags.append('no_body_text')
        if '\ufffd' in text:flags.append('replacement')
        if i>=6:
            # Remove the running header and numbered footer from this
            # horizontal edge check. The CSS line box is inset 48.96 pt.
            bmp=p.render(scale=1,crop=(0,44,0,42),grayscale=True)
            ink=bmp.to_pil().point(lambda k:255 if k<202 else 0).getbbox()
            bmp.close()
            if not ink:flags.append('no_body_ink')
            elif ink[0]<44 or ink[2]>568:flags.append('side_margin_ink')
        rows.append((i+1,len(body),hashlib.sha256(text.encode('utf8')).hexdigest(),','.join(flags)))
        p.close()
    d.close()
    return rows

def main():
    n=read(E/'records/master_assembly.json')['actual_pages']
    jobs=max(1,min(6,int(os.environ.get('AERA_PDF_SCAN_JOBS','6'))))
    ranges=[(i,min(n,i+64)) for i in range(0,n,64)]
    with mp.get_context('spawn').Pool(jobs) as pool:
        rows=[r for rs in pool.map(part,ranges) for r in rs]
    assert [r[0] for r in rows]==list(range(1,n+1))
    texts=read(E/'records/final_page_text.json')
    assert all(hashlib.sha256(s.encode('utf8')).hexdigest()==r[2] for s,r in zip(texts,rows,strict=True))
    flagged=[r for r in rows if r[-1]]
    out=A/'PAGE_SCAN.csv'
    with out.open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f)
        w.writerow('page body_chars pdfium_text_sha256 flags'.split())
        w.writerows(rows)
    receipt=dict(status='PASS' if not flagged else 'INSPECT',pages=n,renderer='PDFium '+str(pdfium.PDFIUM_INFO),
      method='Confirm continuous folios, valid Unicode and identical sealed page text. Rasterize chapter bodies at 72 dpi for blank output and ink within 44 points of either side of the sheet. No page-use analysis.',
      all_page_text_matches_before_sealing=True,flags=flagged,unresolved=len(flagged),
      pdf_sha256=sha(OUT),page_scan_sha256=sha(out))
    dump(A/'PAGE_SCAN.json',receipt)
    print(receipt['status'],n,'pages',len(flagged),'flags',flagged[:10],flush=True)

if __name__=='__main__':main()
