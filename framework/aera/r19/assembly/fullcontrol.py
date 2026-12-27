"""Fresh content-correct print. The kit's staged front assembler emits the non-navigable control."""
from blocks11 import *
from build import run
def main():
 p=A/'tmp/control.pdf'
 assert not p.exists()
 opt=read(F/'choices11.json')
 assert opt==dict(control=True)
 groups=list(dict.fromkeys(x['group']for x in read(E/'chapter_manifest.json')))
 receipts=[read(F/'volumes'/g/'receipt.json')for g in groups]
 assert len(groups)==35 and sum(len(q['chapter_render_receipts'])for q in receipts)==37
 assert all(q['trial_options']==opt and q['engine_sha256']==sha(F/'render_engine.js')for q in receipts)
 dump(E/'records/volume_build_summary.json',receipts)
 with concurrent.futures.ThreadPoolExecutor(3)as pool:
  tasks=[pool.submit(run,'control-'+n,A/(n+'.py'),*args)for n,args in [('assemble_master',['--control']),('positions',[]),('blocks11',['control'])]]
  for t in tasks:t.result()
 d=read(A/'CONTROL_RECEIPT.json')
 assert d['sha256']==sha(p)
 with pdf.open(p)as doc:
  assert len(doc)==read(A/'control_census.json')['pages']==d['pages']
  assert not doc.embfile_names()
 folder=J/'flow/control';folder.mkdir(exist_ok=False,parents=True)
 for name in ['math_locations','figure_locations','key_locations','occ_locations','control_census','measured_blocks','KEYS','LOCATORS']:
  shutil.copyfile(A/(name+'.json'),folder/(name+'.json'))
 dump(A/'control_book.json',read(F/'r16_flow.json'))
 dump(A/'FULL_CONTROL.json',dict(reader=sha(p),path='assembly/tmp/control.pdf',source_manifest=sha(E/'chapter_manifest.json'),flow=sha(F/'r16_flow.json'),prior_flow=sha(F/'r10_flow.json'),boundaries=sha(A/'control_boundaries.json.gz'),stats=read(A/'control_census.json'),note='The fixed staged assembler records the r10 rule book for comparison. The actual r15 rule book and browser engine are fingerprinted in every rendered volume.'))
 print('CONTROL READY',p,d['pages'],sha(p),flush=True)
if __name__=='__main__':main()
