from pathlib import Path
import json,sys,os,subprocess,concurrent.futures,time
R=Path(__file__).resolve().parents[1];E=R/'edition'
def j(p):return json.loads(p.read_bytes())
def run(group):
 p=R/'assembly/render_logs'/(group+'.log');p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('wb')as log:
  ret=subprocess.run([sys.executable,'-B','-X','utf8',str(E/'build/render_illustrated.py'),'--only',group],stdout=log,stderr=subprocess.STDOUT)
 print(group,ret.returncode,p.read_text(encoding='utf8')[-300:],flush=True)
 return ret.returncode
if __name__=='__main__':
 groups=list(dict.fromkeys(x['group']for x in j(E/'chapter_manifest.json')))
 order=sys.argv[1:] or sorted(groups,key=lambda x:-sum((E/y['prepared']).stat().st_size for y in j(E/'chapter_manifest.json') if y['group']==x))
 assert all(g in groups for g in order)
 jobs=max(1,min(8,int(os.environ.get('AERA_RENDER_JOBS','8'))))
 with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
  failures=list(pool.map(run,order))
 sys.exit(int(any(failures)))

