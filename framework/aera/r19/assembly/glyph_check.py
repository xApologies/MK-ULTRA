"""Check Chromium's Identity-H glyph runs for the missing-glyph index.

PDFium separately checks Unicode coverage and the build checks every font.
This supplemental check is restricted to embedded CIDFontType2 fonts with
the identity mapping. It also inspects form resources used by the artwork.
"""
from checks import *

def inspect(file):
    stats=collections.Counter()
    flagged=[]
    visited=set()
    shown=re.compile(rb'<([0-9A-Fa-f]+)>\s*Tj')
    font_name=re.compile(rb'/([^\s/]+)\s+[-.0-9]+\s+Tf')
    def visit(pg,resources,stream,loc):
        if not resources:return
        fonts=set()
        if '/Font' in resources:
            for k,v in resources['/Font'].items():
                obj=v.get_object()
                if obj.get('/Encoding')!='/Identity-H' or obj.get('/Subtype')!='/Type0':continue
                descendant=obj['/DescendantFonts'][0].get_object()
                if descendant.get('/Subtype')=='/CIDFontType2' and descendant.get('/CIDToGIDMap','/Identity')=='/Identity':
                    fonts.add(k[1:].encode('ascii'))
        if fonts:
            for block in stream.split(b'BT\n')[1:]:
                run=block.partition(b'ET')[0]
                font=font_name.search(run)
                if not font or font[1] not in fonts:continue
                stats['identity_text_objects']+=1
                chunks=shown.findall(run)
                stats['hex_strings']+=len(chunks)
                stats['two_byte_codes']+=sum(map(len,chunks))//4
                if b'0000' in run:
                    for code in chunks:
                        if any(code[i:i+4]==b'0000' for i in range(0,len(code),4)):
                            flagged.append(dict(page=pg,path=loc,font=font[1].decode(),sample=code[:64].decode()))
        if '/XObject' in resources:
            for k,v in resources['/XObject'].items():
                if v.idnum in visited:continue
                visited.add(v.idnum)
                obj=v.get_object()
                if obj.get('/Subtype')=='/Form':
                    stats['forms']+=1
                    visit(pg,obj.get('/Resources',resources).get_object(),obj.get_data(),loc+k)
    with pypdf.PdfReader(file) as doc:
        for n,p in enumerate(doc.pages,1):
            for part in p['/Contents'] if isinstance(p['/Contents'],list) else [p['/Contents']]:
                visit(n,p['/Resources'],part.get_object().get_data(),'page')
        stats['pages']=len(doc.pages)
    return dict(reader=sha(file),counts=stats,zero_glyphs=flagged,
                scope='Identity-H PDF text with two-byte codes and identity CIDToGIDMap, in Chromium hexadecimal Tj runs. Font embedding and Unicode checks are separate.')

if __name__=='__main__':
    data=inspect(OUT)
    dump(A/'GLYPH_INDEX_CHECK.json',data)
    print(data['counts'],'zero glyphs',len(data['zero_glyphs']),data['zero_glyphs'][:2])
