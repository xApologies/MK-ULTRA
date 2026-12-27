"""Verify embedded font programs and text coverage. Never edits PDF."""
from checks import *
from pypdf.generic import ArrayObject,IndirectObject
from pypdfium2 import raw

def survey(file):
    records={};seen=set()
    def font(ref):
        r=ref.get_object()
        oid=r.indirect_reference.idnum
        if oid in records:return
        typ=str(r['/Subtype']);base=str(r.get('/BaseFont',''))
        children=r.get('/DescendantFonts')
        if children:children=children.get_object()
        if not children:children=[r]
        embedded=True
        for child in children:
            obj=child.get_object()
            if typ=='/Type3':
                embedded=embedded and bool(obj.get('/CharProcs'));continue
            desc=obj.get('/FontDescriptor')
            if desc:desc=desc.get_object()
            present=desc and any(desc.get(k) for k in ['/FontFile','/FontFile2','/FontFile3'])
            embedded=bool(embedded and present)
        records[oid]=dict(font=base,type=typ,embedded=embedded,unicode_map=bool(r.get('/ToUnicode')))
    def walk(obj):
        if not obj:return
        res=obj.get_object()
        for obj in res.get('/Font',{}).values() if isinstance(res.get('/Font'),dict) else res['/Font'].values() if '/Font' in res else []:
            font(obj)
        if '/XObject' in res:
            for obj in res['/XObject'].values():
                if obj.idnum in seen:continue
                seen.add(obj.idnum);v=obj.get_object()
                if v.get('/Subtype')=='/Form':walk(v.get('/Resources'))
    with pypdf.PdfReader(file) as doc:
        for pg in doc.pages:walk(pg.get('/Resources'))
    missing={k:v for k,v in records.items() if not v['embedded'] or not v['unicode_map']}
    print(len(records),'programs,',len(missing),'resource exceptions',list(missing.items())[:8],flush=True)
    return records,missing

def inspect(file):
    records,missing=survey(file)
    faults=[];characters=0
    with pdfium.PdfDocument(file) as doc:
        for n,p in enumerate(doc,1):
            t=p.get_textpage();count=t.count_chars()
            errors=[i for i in range(count)if raw.FPDFText_HasUnicodeMapError(t.raw,i)==1]
            if errors:faults.append(dict(page=n,errors=len(errors),samples=[(i,t.get_text_range(max(0,i-10),20)) for i in errors[:8]]))
            characters+=count
            t.close();p.close()
    result=dict(font_resources=records,unembedded_or_missing_tounicode=missing,unicode_errors=faults,characters=characters,reader=sha(file),pages=n)
    print('Inspected Unicode mapping on',n,'pages',characters,'characters, flags',len(faults),faults[:1])
    return result

if __name__=='__main__':
    logical=OUT if len(sys.argv)==1 else Path(sys.argv[1]);dump(A/('FONT_COVERAGE.json' if logical==OUT else 'TEST_FONTS.json'),inspect(logical))
