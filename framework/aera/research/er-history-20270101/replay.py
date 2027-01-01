"""Offline study replays. Checks only the stated targets. See README.md."""
import sys, subprocess, argparse, os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__: raise SystemExit('Use Python with assertions enabled.')
root=Path(__file__).resolve().parent
studies=root/'studies'
a=argparse.ArgumentParser(description=__doc__)
a.add_argument('--source',type=Path,help='Also check pinned QMO and implementation replays in an unmodified source tree.')
a.add_argument('--only-source',action='store_true')
a.add_argument('--jobs',type=int,choices=range(1,5),default=2)
args=a.parse_args()
if args.only_source and not args.source:a.error('--only-source needs --source')
early=studies/'origins'
tests=[]
if not args.only_source:
 tests.extend((p,[],1) for p in sorted((early/'02_Conditional_metric').glob('*.py')))
 tests.extend((p,[],1) for p in sorted((early/'01_New_results').glob('[ABC]*/*.py')))
 for part in ['08_Roadmap','09_Evolution']:
  files=sorted((early/part).glob('*/*.py'));assert len(files)==(9 if part=='08_Roadmap' else 7)
  tests.extend((p,[],1) for p in files)
 for f in sorted(studies.glob('[01]*-*/verify.py')):
  tests.append((f,[],len(list(f.parent.glob('*/check_*.py')))))
 assert len(tests)==37
if args.source:
 examples=[p for p in sorted(studies.glob('[01]*-*/*/replay*.py')) if p.name.startswith('replay')]
 examples+=list(studies.glob('16-*/replay_r2.py'))
 assert len(examples)==9
 tests.extend((p,[str(args.source.resolve())],1) for p in examples)
def one(entry):
 file,extra,n=entry
 # The winding programs explicitly import their sibling module, using the script directory.
 flags=['-B','-E','-s'] if file.parent.name=='A_Winding' else ['-I','-B']
 env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONUTF8='1')
 run=subprocess.run([sys.executable,*flags,'-X','utf8',str(file),*extra],cwd=file.parent,env=env,capture_output=True)
 tag=file.relative_to(root).as_posix()
 if run.returncode:
  print('FAIL',tag,run.stdout.decode('utf-8','replace')[-500:],run.stderr.decode('utf-8','replace')[-1200:],flush=True)
  return 0
 print('PASS',tag,n,flush=True)
 return n
with ThreadPoolExecutor(max_workers=args.jobs) as pool:counts=list(pool.map(one,tests))
if not all(counts):raise SystemExit('One or more tests failed')
print('PASS',sum(counts),'program runs in',len(counts),'invocations. P1 stays on hold. No native closure inferred.')
