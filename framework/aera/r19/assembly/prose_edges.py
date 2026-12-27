"""Verify the actual PDF side margins for inline browser scroll-width flags."""
from checks import *
flags=read(A/'FINAL_CHECKS.json')['prose_layout']
assert read(A/'FINAL_CHECKS.json')['sha256']==sha(OUT)
sides={}
records=read(A/'chapter_pages.json')
with pdfium.PdfDocument(OUT)as doc:
    for cid in sorted(set(z['chapter']for z in flags['review'])):
        info=records[cid]
        # Check the full chapter. Omit the running rule and folio. Crop
        # to the two side strips to avoid collecting any page-use data.
        for n in range(info['start'],info['end']+1):
            pg=doc[n-1]
            d=[]
            w=pg.get_width()
            for side in (0,1):
                crop=(0,44,w-54,42) if side==0 else(w-54,44,0,42)
                bmp=pg.render(scale=2,crop=crop,grayscale=True)
                px=bmp.to_pil()
                bounds=px.point(lambda k:255 if k<202 else 0).getbbox()
                d.append(54 if not bounds else (px.width-bounds[2])/2 if side else bounds[0]/2)
                bmp.close()
            pg.close()
            sides[n]=min(d)
result=dict(reader=sha(OUT),affected_chapters=len({z['chapter'] for z in flags['review']}),
            prose_blocks_checked=flags['checked'],flagged_blocks=len(flags['review']),
            max_browser_overhang_pt=max((x['spill']for x in flags['review']),default=0)*.75,
            pages_checked=len(sides),min_printed_side_margin_pt=min(sides.values(),default=None),
            below_44pt=[n for n,x in sides.items() if x<44],
            scope='144 dpi side strips in all chapters with CSS scroll-width flags. Excludes header and folio. Grayscale below 202 counts as ink.')
assert not result['below_44pt']
dump(A/'PROSE_EDGE_CHECK.json',result)
print(result)
