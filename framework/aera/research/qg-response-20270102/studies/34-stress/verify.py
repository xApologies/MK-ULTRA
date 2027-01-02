"""Run all exact checks. Needs Python 3 and SymPy. Does not access the network."""
from pathlib import Path
import csv,hashlib,sys,subprocess
import sympy
here=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")
def rows(name):
    with (here/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def say(*args):print(*args,flush=True)
say("Python",sys.version.split()[0],"SymPy",sympy.__version__)
manifest=here/'SHA256SUMS.txt'
if manifest.is_file():
    for line in manifest.read_text(encoding='utf8').splitlines():
        digest,fn=line.split('  ',1)
        assert hashlib.sha256((here/fn).read_bytes()).hexdigest()==digest,fn
    say("PASS  Package digests")
import argparse
parser=argparse.ArgumentParser(description="Study 34 exact calculations")
parser.add_argument('--repo',type=Path,help='also compare the 20 pinned Git files to an existing local checkout')
args=parser.parse_args()
refs=rows("sources.csv")
assert len(refs)==len(set(r["repository_path"] for r in refs))==20
for r in refs:
    assert r['url']=="https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/"+r["repository_path"]
    if args.repo is not None:
        # Use the exact committed bytes to avoid local CRLF conversions.
        b=subprocess.check_output(['git','-C',str(args.repo),'cat-file','blob','88a3566c9f04596565ab9fd0be7beb76b8c2c138:'+r['repository_path']])
        assert hashlib.sha256(b).hexdigest()==r['sha256'],r['repository_path']
        assert hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==r['git_blob'],r['repository_path']
row,=[r for r in refs if r['repository_path'].endswith('joint_history.csv')]
assert hashlib.sha256((here/'input/joint_history.csv').read_bytes()).hexdigest()==row['sha256']
say('PASS  20 pinned source entries and byte identity of the bundled History with its ledger row')
if args.repo:say('PASS  Local Git object and content checks for all 20 sources')
for label in ('source','joint','two_samples','moving_test','stress_transfer','vacuum','orbit','moving_mean','shell'):
    fn=label+'_check.py'
    say('\n'+fn)
    z=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(here/fn)],cwd=here,capture_output=True,encoding='utf8')
    if z.stderr:print(z.stderr,file=sys.stderr)
    z.check_returncode()
    say(z.stdout.rstrip())
say('\nPASS  All nine check programs. These do not certify a native physical vacuum or coupling.')
