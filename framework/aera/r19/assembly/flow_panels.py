"""Create reversible multi-panel display instructions for exactly two C19 tags."""
from checks import *
def flow_panels(chapter,flags):
    if not flags.get('segment'):return {}
    output={}
    for token,tag in [(769,'34.301'),(818,'34.349')]:
        original=chapter['math'][token]['source']
        start=r'\begin{gathered}'
        end=r'\end{gathered} \tag{'+tag+'}'
        assert original.startswith(start) and original.endswith(end)
        body=original[len(start):-len(end)]
        if tag=='34.301':
            # The split and both arms through the join stay in a single physical panel.
            sep=r'\\'
            i=body.index(r'\\'+'\n'+r'\downarrow\\\text{ADMISSIBLE CONFIGURATION GRAPH}')
            k=body.index(r'\\\downarrow\\'+'\n'+r'\text{TRANSPORTED INVARIANT SET }')
            pieces=[body[:i],body[i+len(sep):k],body[k+len(sep):]]
            assert r'\begin{array}' in pieces[1] and r'\text{PERSISTENCE / RECOVERABILITY}' in pieces[1]
            assert pieces[1].count(r'\searrow')==pieces[1].count(r'\swarrow')==2
        else:
            sep=r'\\[0.3em]'
            lines=body.split(sep)
            titles=[n for n,x in enumerate(lines) if not x.strip().startswith(r'\bullet\, ')]
            assert titles==[0,16,23,28],titles
            groups=[0,6,13,16,23,28,len(lines)]
            pieces=[sep.join(lines[i:k]) for i,k in zip(groups,groups[1:])]
        assert sep.join(pieces)==body and start+sep.join(pieces)+end==original
        expressions=[start+piece+r'\end{gathered}'+(r' \tag{'+tag+'}' if i==0 else '') for i,piece in enumerate(pieces)]
        output[str(token)]=dict(tag=tag,source=original,sha256=hashlib.sha256(original.encode()).hexdigest(),join=sep,parts=expressions)
    return output
def update_routes(chapters):
    routes={}
    old=read(B/'assembly/C19_PROSE_TO_MATH.json')
    for r in old:
        k=r['occurrence']
        t=r['token']
        name=r['identifier']
        ref=chapters['C19']['math'][t]['source']
        old_route=read(B/'edition/build/corridor_bindings.json')[k]
        assert old_route[:2]==[t,name] and ref.count(r'\mathrm{'+name+'}')>old_route[2],(k,t,name)
        routes[k]=old_route
    path=W/'delta/corridor_bindings.json'
    if path.exists():
        for key,slot in read(path).items():
            if key in routes:assert routes[key]==slot
            routes[key]=slot
    need=set(re.findall(r'<span data-occ="([^"]+)"></span>',chapters['C19']['html']))
    assert need==set(routes),(len(need),len(routes),list(need^set(routes))[:3])
    assert len(set(map(tuple,routes.values())))==len(routes)
    dump(F/'corridor_bindings.json',routes)
    flags=read(F/'r16_flow.json')
    panels=flow_panels(chapters['C19'],flags.get('C19',{}))
    base_panels=read(B/'edition/build/display_segments.json')
    assert set(panels)==set(base_panels)=={'769','818'} and panels['769']==base_panels['769']
    assert base_panels['818']['sha256']=='b602f177dfbcc03f5e03386a45de7b7a0899c75e4f60983c51e8b5ca2bf9db63' and panels['818']['sha256']=='72b806ad536ef8dd9213b6a99a720a51be6a6c698f99db0e02bafa18b926adbb'
    assert panels==read(F/'display_segments.json') and sha(F/'display_segments.json')=='b6f96754b7eae4bd62e5f5954c399aac181e95e0145316dac16e6e1e7bb3e334'
    dump(F/'display_segments.json',panels)

