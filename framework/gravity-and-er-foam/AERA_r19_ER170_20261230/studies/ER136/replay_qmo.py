"""Replay the actual QMO tests from a digest-matched local repository. No network."""
from pathlib import Path
import hashlib,json,tempfile,subprocess,sys,csv,shutil
root=Path(__file__).resolve().parent
modules=['configuration_lift','native_configuration_correspondence','corridor_geometry']
def replay(repo):
    h={r['repository_path']:r['file_SHA256'] for r in csv.DictReader((root/'ER136_sources.tsv').open(encoding='utf8'),delimiter='\t')}
    with tempfile.TemporaryDirectory() as d:
        d=Path(d)
        # Copy only reviewed, digest-matched sources into an isolated temporary tree.
        for k in modules:
            for fn in ['mk43_integration/'+k+'.py','tests/test_'+k+'.py']:
                rel='api/gr-qmo/'+fn
                b=(repo/rel).read_bytes()
                if hashlib.sha256(b).hexdigest()!=h[rel]:raise ValueError('Expected original Git bytes at '+rel)
                path=d/fn
                path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes(b)
        for k,total in zip(modules,[71,231,144]):
            out=d/(k+'.json')
            args=['--root',str(d)] if k=='corridor_geometry' else ['--module',str(d/'mk43_integration'/(k+'.py'))]
            if k=='native_configuration_correspondence':
                args.extend(['--accepted-module',str(d/'mk43_integration/configuration_lift.py')])
            subprocess.run([sys.executable,'-I','-B',str(d/'tests'/('test_'+k+'.py')),*args,'--output',str(out)],check=True,cwd=d,capture_output=True)
            r=json.loads(out.read_text(encoding='utf8'))
            ref=json.loads((root/'qmo_checks'/(k+'.json')).read_text(encoding='utf8'))
            pieces=[{'name':p['name'],'passed':p['passed']}for p in r['checks']]
            if len(pieces)!=total or not all(t['passed']for t in pieces) or pieces!=ref['checks']:raise ValueError('Review changed checks for '+k)
            print('PASS',k,len(pieces),'checks matched')
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Pass the local repository root.')
    replay(Path(sys.argv[1]).resolve())

