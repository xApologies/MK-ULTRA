"""Validate local source before dispatching the full chapter render."""
from checks import *
sys.path.insert(0,str(F))
from render_illustrated import transform,apply_heading_presentation,apply_layout_keeps,apply_flow_presentation,apply_nature_presentation,apply_editorial_presentation
import traceback
def preflight():
    manifest=read(E/'chapter_manifest.json')
    rows=[];issues=[];defined=read(F/'layout_overrides.json')
    for row in manifest:
        ch=row['id'];md=E/row['path']
        inp=read(E/row['prepared']);m=inp['math'];h=inp['html']
        tokens=list(map(int,re.findall(r'<span data-math-token="(\d+)"></span>',h)))
        keys=re.findall(r'data-key="([^"]+)"',h)
        if len(set(keys))!=len(keys):issues.append([ch,'ambiguous keys'])
        if not (len(tokens)==len(m)==row['math_expressions']):issues.append([ch,'length',len(tokens),len(m),row['math_expressions']])
        if sha(md)!=row['reader_sha256']:issues.append([ch,'changed Markdown'])
        old=next(x for x in read(B/'edition/chapter_manifest.json') if x['id']==ch)
        base=read(B/'edition'/old['prepared'])
        if ch=='QMO-FINAL' and (sha(md)!=old['reader_sha256'] or inp!=base):issues.append([ch,'QMO change'])
        for rule in defined:
            if ch==rule['chapter'] and m[rule['token']]['source'].strip()!=rule['original'].strip():issues.append([ch,'reflow source',rule['tag'],m[rule['token']]['source']])
        try:
            h,hp=apply_heading_presentation(h,ch)
            h,kp=apply_layout_keeps(h,ch)
            h,fp=apply_flow_presentation(h,ch,m)
            h,np=apply_nature_presentation(h,ch,m)
            h,ep=apply_editorial_presentation(h,ch,m)
            canonical=h
            h,turns=transform(h,ch)
            restored=h
            for item in reversed(turns):
                assert restored.count(item['presented'])==1
                restored=restored.replace(item['presented'],item['original'])
            assert restored==canonical
            if turns:dump(A/(ch+'_reversed.json'),dict(restored=hashlib.sha256(restored.encode()).hexdigest(),transforms=turns))
            rows.append(dict(chapter=ch,tokens=len(tokens),keys=len(keys),heading=len(hp or []),keep=len(kp or []),flow=len(fp or []),nature=len(np or []),editorial=len(ep or []),prepared_sha256=sha(E/row['prepared']),md_sha256=sha(md)))
        except Exception as er:
            issues.append([ch,traceback.format_exc()[-500:]])
    print('Issues',len(issues),issues[:10],'units',len(rows),'keys',sum(x['keys']for x in rows))
    dump(A/'PREFLIGHT.json',dict(issues=issues,inputs=rows))
    return issues
if __name__=='__main__':preflight()
