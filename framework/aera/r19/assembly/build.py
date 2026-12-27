"""Run after the chapter volume renderer. Does not touch historical editions."""
from checks import *
import subprocess,time,os,concurrent.futures

def run(name,*args):
    print(name,flush=True)
    start=time.monotonic()
    p=subprocess.run([sys.executable,'-X','utf8','-B',*map(str,args)],text=True,encoding='utf8',capture_output=True)
    log=A/(name+'.log')
    log.write_text(p.stdout+'\n'+p.stderr,encoding='utf8')
    if p.returncode:
        print(p.stdout[-1200:]+p.stderr[-2000:],flush=True);raise SystemExit(p.returncode)
    print('  OK',round(time.monotonic()-start,1),'s',flush=True)
    return p.stdout

def verify():
    with (A/'scan.log').open('w',encoding='utf8') as log:
        scan=subprocess.Popen([sys.executable,'-X','utf8','-B',str(A/'scan_final.py')],stdout=log,stderr=subprocess.STDOUT)
        try:run('verify',A/'verify.py')
        finally:status=scan.wait()
    print((A/'scan.log').read_text(encoding='utf8')[:1000])
    assert not status
    scan=read(A/'PAGE_SCAN.json')
    assert scan['pdf_sha256']==read(A/'PRESERVATION.json')['pdf_sha256']
    print(run('confirm_positions',A/'positions.py','--check'))
    assert scan['status']=='PASS',scan['flags'][:5]

def main():
    if '--verify-only' in sys.argv:verify();return
    if (A/'ASSEMBLY_HOLD').exists():raise SystemExit('Volume work saved pending final input corrections.')
    rows=read(E/'chapter_manifest.json')
    groups=list(dict.fromkeys(x['group'] for x in rows))
    receipts=[read(F/'volumes'/g/'receipt.json') for g in groups]
    sig=dict(build_inputs=[dict(id=x['id'],paper_sha256=sha(E/x['path']),prepared_sha256=sha(E/x['prepared'])) for x in rows],
      group_pdfs={g:sha(E/'output/volumes'/f'{g}.pdf') for g in groups},
      receipt_fingerprints=[r['fingerprint'] for r in receipts],
      engine_by_group={r['group']:r.get('engine_sha256',sha(F/'render_engine.js')) for r in receipts},
      renderer=sha(F/'render_engine.js'),assembler=sha(A/'assemble_master.py'),front=front_sources(E),reconstruction=sha(E/'publication/reconstruction/ATTACHMENT_MANIFEST.json'),
      tool_versions=dict(python=sys.version,pypdf=pypdf.__version__,pypdfium2=str(pdfium.PYPDFIUM_INFO)))
    assert all(sig['group_pdfs'][g]==m['pdf_sha256'] for m,g in zip(receipts,groups))
    assert sig['front']=={**read(A/'baseline.json')['preserved_front_matter_sources'],'AERA_Abstract.md':read(W/'r19_delta.json')['abstract']}
    assert sig['reconstruction']==sha(B/'edition/publication/reconstruction/ATTACHMENT_MANIFEST.json')
    assert sha(REF)==read(A/'baseline.json')['release_sha256']
    key=fingerprint(sig);checkpoint=A/'CHECKPOINT.json'
    current=read(checkpoint) if checkpoint.is_file() else {}
    prior=current.get('input_fingerprint')==key
    if OUT.exists():
        assert prior and sha(OUT)==read(A/'SEAL.json')['sha256'],'An existing sealed reader must be retained separately'
        if current['stage']=='VERIFIED':
            print('Verified output already exists',sha(OUT));return
    def save(stage):
        dump(checkpoint,dict(stage=stage,input_fingerprint=key,reader=OUT.name))
    if not OUT.exists():
        stage=current.get('stage') if prior else None
        dump(A/'BUILD_INPUTS.json',sig)
        dump(E/'records/volume_build_summary.json',receipts)
        if stage not in ['SYNC','ASSEMBLY','NAVIGATION']:
            sync_state=dict(prepared={x['id']:x['prepared_sha256'] for x in sig['build_inputs']},placements=sha(E/'records/placements.json'),assets=sha(A/'effective_figure_inputs.json')if (A/'effective_figure_inputs.json').exists()else None)
            if not (A/'PRECHECKED_FIGURES.json').exists() or sync_state!=read(A/'PRECHECKED_FIGURES.json'):
                run('sync',A/'sync_figures.py')
            with concurrent.futures.ThreadPoolExecutor(3) as pool:
                pos=pool.submit(run,'positions',A/'positions.py')
                census=pool.submit(run,'final_census',A/'blocks11.py','final')
                assemble=pool.submit(run,'assemble',A/'assemble_master.py')
                pos.result();census.result();assemble.result()
            save('ASSEMBLY')
            stage='ASSEMBLY'

        if stage not in ['ASSEMBLY','NAVIGATION']:
            run('assemble',A/'resume_links.py' if '--resume-links' in sys.argv else A/'assemble_master.py')
            save('ASSEMBLY')
        if stage!='NAVIGATION':
            run('navigation',A/'finalize_navigation.py')
            save('NAVIGATION')
        seal=json.loads(run('seal',F/'seal_preserved_reconstruction.py','--output',OUT))
        assert seal['status']=='PASS' and seal['sha256']==sha(OUT)
        dump(A/'SEAL.json',seal)
        save('SEALED')
    verify()
    save('VERIFIED');print('Verified',OUT,sha(OUT),flush=True)

if __name__=='__main__':main()
