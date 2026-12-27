"""Line breaks at inspected mathematical boundaries, only in the browser layer."""
from checks import *
from copy import deepcopy

def scientific(s):
    # Strip only presentation controls. Equation tags, braces of identifiers,
    # qualifiers, signs, operators and argument order must all survive.
    return re.sub(r'\\(?:begin|end)\{gathered\}|\\\\\[\.35em\]|\\q?quad\b|\\ |\{\}|[\s&]','',s)

def configure(data):
    base=read(B/'edition/build/layout_overrides.json')
    rules=[];changes=[]
    for inherited in base:
        q=deepcopy(inherited)
        ch,t,tag=key=(q['chapter'],q['token'],q['tag'])
        src=data[ch]['math'][t]['source']
        assert src.count(r'\tag{'+tag+'}')==1,key
        if q['original']!=src:
            # An obsolete override may not run on a new mathematical reading.
            changes.append(dict(chapter=ch,token=t,tag=tag,action='Retired stale presentation break. Recheck native display widths.',source=src))
            continue
        rules.append(q)
    # 2.157 has three comma-separated declarations. Inline HorDatum adds visible
    # width. Keep the whole native equation wrapper and source; use rows only in print.
    src=data['Gravity']['math'][710]['source']
    assert src.count(r'\qquad')==2 and src.endswith(r'\tag{2.157}')
    alt=src.replace(r'\begin{equation}',r'\begin{equation}\begin{gathered}').replace(r'\end{equation}',r'\end{gathered}\end{equation}').replace(r'\qquad',r'\\[.35em]')
    assert scientific(src)==scientific(alt)
    extra=[dict(tag='2.157',chapter='Gravity',token=710,original=src,replacement=alt)]
    assert [x for x in rules if x['tag']=='2.157'] and all(x==extra[0] for x in rules if x['tag']=='2.157')
    rules=list({q['tag']:q for q in rules}.values()) if all(x['tag']=='2.157' or sum(r['tag']==x['tag'] for r in rules)==1 for x in rules) else rules
    extra=[]
    for q in rules:
        assert scientific(q['original'])==scientific(q['replacement']),q['tag']
    if read(F/'layout_overrides.json')!=rules:dump(F/'layout_overrides.json',rules)
    dump(A/'OVERRIDE_BINDINGS.json',dict(inherited=len(base),retained=len(rules)-len(extra),added=extra,changes=changes))
