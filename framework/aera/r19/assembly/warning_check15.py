"""Inspect exact final ink for inherited metric warnings and HorDatum recovery."""
from checks import *
from blocks11 import pdf
import itertools
def run():
    out=A/'warning_ink';out.mkdir(exist_ok=True)
    rows=list(csv.DictReader((H/'reference/glyphs.csv').open(encoding='utf-8-sig')))
    assert len(rows)==7
    idx=read(A/'math_locations.json');src={x['id']:read(E/x['prepared'])['math'] for x in read(E/'chapter_manifest.json')}
    measured=[]
    with pdf.open(OUT) as doc:
        for r in rows+[dict(key='Gravity#710',tag='2.157',glyphs='')]:
            ch,t=r['key'].split('#')
            m=idx[ch][t]
            assert m['tag']==r['tag'] and m['display']
            b,=m['boxes']
            n=b[0];page=doc[n-1]
            clip=pdf.Rect(b[1:])+(-5,-4,5,4)
            text=page.get_text(clip=clip)
            s=src[ch][int(t)]['source']
            clean=''.join(text.split())
            assert '('+r['tag']+')' in clean and all(0<text.count(g)==s.count(g) for g in r['glyphs'].split()),(r,text,s)
            traces=[(e['font'],chr(c),gid,box)for e in page.get_texttrace()for c,gid,pt,box in e['chars'] if chr(c)in r['glyphs'].split()and clip.intersects(pdf.Rect(box))]
            assert all(gid>0 for _,_,gid,_ in traces)
            assert len(traces)==sum(s.count(g)for g in r['glyphs'].split())
            if r['key']=='Gravity#710':
                assert text.count('HorDatum')==2 and all(s in text for s in ['HorRecord','HorizonInfo','HorCount'])
            name=out/(r['tag']+'.png')
            page.get_pixmap(clip=clip,matrix=pdf.Matrix(2.3,2.3),alpha=False,annots=False).save(name)
            measured.append(dict(label=r['key'],tag=r['tag'],prior_warnings=r.get('metrics_warnings'),tex=s,actual=text,page=n,box=list(clip),font_and_characters=traces,png=name.name,sha256=sha(name)))
        p=doc[5];s=p.get_text()
        assert 'r04' in doc[-1].get_text() and 'The attachments reconstruct the r04 archive. The separate r19 source package rebuilds this edition.' in s
        seen=s[s.index('The attachments'):][:180]if 'The attachments'in s else s[-230:]
        a=list(doc.embfile_names())
        assert len(a)==3
        att={k:hashlib.sha256(doc.embfile_get(k)).hexdigest() for k in a}
        assert att=={r['name']:r['sha256']for r in read(A/'SEAL.json')['attachments']}
        rec=dict(sha256=sha(OUT),pages=len(doc),archive_note_page=6,tag_bindings=measured,archive_text=seen,attachments=att)
        dump(A/'PRINT_WARNINGS.json',rec)
        print([(r['tag'],r['page'])for r in measured],seen)
if __name__=='__main__':run()
