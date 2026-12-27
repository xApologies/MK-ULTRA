"""Compare the printed guide with the reader and the current chapter sources."""
from checks import *
from PIL import ImageChops
import csv
g=Path('front_matter/Notation_Guide.pdf')
records=read(A/'guide_changes.json')
inputs={z['occurrence']:z for z in csv.DictReader((B/'review/occurrence_log.csv').open(encoding='utf-8-sig'))if z['old_anchor']=='Notation guide'}
assert records.keys()==inputs.keys()and len(inputs)==15
rows=read(E/'chapter_manifest.json')
evidence={
    '3.6':[r'\sigma_{\mathrm{FieldBundle}}',r'\pi_{\mathrm{FieldBundle}}'],
    '3.10':[r'\mathrm{FieldOut}_{\mathrm{out}}'],
    '3.11':[r'\mathrm{TimeField}_{\mathrm{QFT}}',r'\mathrm{TimeCarrier}',r'\mathrm{FieldClass}_{\mathrm{field}}'],
    '6.4':[r'\operatorname{PersProfile}_{\mathrm{prof}}',r'\operatorname{PersShare}_d'],
    '10.30':[r'\mathrm{GuardPick}'],
    '10.37':[r'\Phi',r'\operatorname{PT}']}
checked={}
for x in rows:
    chapter=x['id'];source=read(E/x['prepared'])
    for i,m in enumerate(source['math']):
        match=re.search(r'\\tag\{([^}]+)\}',m['source'])
        if not match or match[1]not in evidence:continue
        eq=match[1];assert eq not in checked
        for part in evidence[eq]:assert part in m['source'],(eq,part,m['source'])
        checked[eq]=[chapter,i]
    if chapter=='C12':
        src=(E/x['path']).read_text('utf-8')
        real=src.split('{#section-27-40}')[1].split('{#section-27-41}')[0]
        assert 'RealClasses' in real and 'RealInput' in real
assert evidence.keys()==checked.keys()
def render(p,n=0):
    with pdfium.PdfDocument(p)as doc:
        pg=doc[n]
        bmp=pg.render(scale=2)
        txt=pg.get_textpage()
        img=bmp.to_pil().convert('RGB')
        raw=txt.get_text_bounded()
        txt.close();bmp.close();pg.close()
    return img,raw
pg,text=render(E/g)
final,reader=render(OUT,4)
assert pg.size==final.size
# Exclude only the added running rule/folio at the page edges.
bbox=(50,86,1174,1488)
diff=ImageChops.difference(pg.crop(bbox),final.crop(bbox)).getbbox()
assert diff is None,diff
norm=lambda s:''.join(s.split())
for k,x in records.items():
    assert x['name']==inputs[k]['r13_role_or_form']
    for t in [x['name'],x['explanation']]:
        assert norm(t)in norm(text)and norm(t)in norm(reader),(k,t)
audit=dict(reader=sha(OUT),prior=sha(B/'edition'/g),guide=sha(E/g),guide_map=sha(A/'guide_changes.json'),
           page=5,roles=len(records),matched_explanations=len(records),changed=0,source_role_scope='15 r13 explanations unchanged and matched against r15 guide',guide_pdf_equal_to_r13=sha(E/g)==sha(B/'edition'/g),
           printed_qualifier_checks=checked,section='27.40',raster_check='144 dpi, all content inside the running rule and folio',difference_bbox=diff)
dump(A/'GUIDE_CHECK.json',audit)
print(audit)
