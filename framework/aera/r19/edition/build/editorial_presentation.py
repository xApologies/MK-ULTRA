"""Finite inspected editorial layout keeps and exact Nature asset cache binding."""
from pathlib import Path
import hashlib,json,re,os
from nature_presentation import group_fingerprint as inherited_fingerprint
R=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rules():return json.loads((R/'records/EDITORIAL_FLOW_KEEP_RULES.json').read_text(encoding='utf8'))['chapters']
def group_fingerprint(engine,chapters):
    base=inherited_fingerprint(engine,chapters)
    selected={x['id']:rules()[x['id']] for x in chapters if x['id'] in rules()}
    assets={}
    asset_record=R/'records/EDITORIAL_ASSET_CHANGES.json'
    changed_assets={x['path'] for x in json.loads(asset_record.read_text(encoding='utf8'))['records']} if asset_record.exists() else {f'assets/nature_visual_atlas/AERA-VN-{n:04d}.svg' for n in range(1,29)}
    for x in chapters:
        h=json.loads(Path(x['prepared']).read_text(encoding='utf8'))['html']
        for f in sorted(set(re.findall(r'src="aera-asset:/(assets/[^"<>]+)"',h))):assets[f]=sha(R/f)
    for name in ('AERA-V12-0107-r10.svg','AERA-V32-0174-r10.svg'):
        if ('assets/repaired/'+name)in assets:assets['bound/'+name]=sha(R/'build/volumes/render-art'/name)
    if 'assets/derived/d9db68bfe955cc67b9622c5b697e7dc0e73afa4b2d96f20fd94090306ae58d4c.svg' in assets:
        assert assets['assets/derived/d9db68bfe955cc67b9622c5b697e7dc0e73afa4b2d96f20fd94090306ae58d4c.svg']=='7fc480a0cbce3451eca1868212b1bd8ef0426d36238c136a4bb781227326cb9c'
        rendered=sha(R/'build/volumes/render-art/d9db68bfe955cc67b9622c5b697e7dc0e73afa4b2d96f20fd94090306ae58d4c.svg')
        assert rendered=='ddc46f923d83356e2cbfa36aae7668a730caadca6cd0a572af999685f9540a9e'
        assets['bound/d9db68bfe955cc67b9622c5b697e7dc0e73afa4b2d96f20fd94090306ae58d4c.svg']=rendered
    ids={x['id'] for x in chapters}
    layouts=[r for r in json.loads((R/'build/layout_overrides.json').read_bytes()) if r['chapter'] in ids]
    flow = json.loads((R/'build/r12_flow.json').read_bytes())
    selectedFlow = {k:flow.get(k,{}) for k in sorted(ids)}
    if 'C19' in ids:
        selectedFlow['routes'] = sha(R/'build/corridor_bindings.json')
        selectedFlow['segments'] = sha(R/'build/display_segments.json')
    plan=Path(os.environ.get('AERA_LAYOUT',str(R/'build/bound.json'))).resolve()
    options=json.loads(os.environ['AERA_TRIALS']) if 'AERA_TRIALS' in os.environ else json.loads((R/'build/choices11.json').read_bytes())
    if options.get('discover'):assert not options.get('control')
    proposal=dict(parameters=options,binding=sha(plan))
    return hashlib.sha256(json.dumps(dict(production=proposal,flow=selectedFlow,inherited=base,editorial_flow_rules=selected,assets=assets,implementation=sha(__file__),dispatcher=sha(R/"build/render_illustrated.py"),preparation=sha(R/"build/flow11.py"),layout_overrides=layouts),sort_keys=True).encode()).hexdigest()
def apply_editorial_presentation(source,chapter,math_payloads):
    result=source;receipts=[];openers=[];closer='</div><!-- /aera-editorial-flow-keep -->'
    for rule in rules().get(chapter,[]):
        exact=rule['exact_html'];assert result.count(exact)==1,(rule['id'],'exact fragment')
        token=rule.get('math_token');equation=rule.get('equation')
        if token is not None:
            m=math_payloads[token]
            assert m['display'] is True and re.search(r'\\tag\{'+re.escape(equation)+r'\}',m['source']),(rule['id'],'equation identity')
        if rule.get('unnumbered_math_token') is not None:
            n=rule['unnumbered_math_token'];m=math_payloads[n]
            assert m['display'] is True
            assert hashlib.sha256(m['source'].encode()).hexdigest()==rule['math_source_sha256'],(rule['id'],'unnumbered mathematical source identity')
            assert f'data-math-token="{n}"' in exact
        opener=f'<div data-aera-editorial-flow-keep="{rule["id"]}" style="break-inside: avoid; page-break-inside: avoid;">'
        result=result.replace(exact,opener+exact+closer,1);openers.append(opener)
        receipts.append(dict(id=rule['id'],section_anchor=rule['section_anchor'],equation=equation,math_token=token,baseline_physical_page=rule['baseline_physical_page'],fragment_sha256=hashlib.sha256(exact.encode()).hexdigest(),scope='Reversible generated-input wrapper only'))
    restored=result
    for opener in openers:restored=restored.replace(opener,'')
    restored=restored.replace(closer,'')
    assert restored==source
    assert re.findall(r'data-math-token="\d+"',result)==re.findall(r'data-math-token="\d+"',source)
    return result,receipts
