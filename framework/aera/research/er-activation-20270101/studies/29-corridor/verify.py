"""Integrity, offline proof checks and optional replay with matching repository sources."""
from pathlib import Path
import argparse,csv,hashlib,subprocess,sys
if not __debug__:raise SystemExit('Run without -O')
root=Path(__file__).resolve().parent
def digest(b):return hashlib.sha256(b).hexdigest()
def inventory():
    path=root/'SHA256SUMS.txt'
    lines=path.read_text(encoding='utf8').splitlines()
    rows={s[66:]:s[:64] for s in lines}
    files={p.relative_to(root).as_posix():digest(p.read_bytes()) for p in root.rglob('*')
           if p.is_file() and p!=path and '__pycache__' not in p.parts}
    assert len(rows)==len(lines) and files==rows,'Check file integrity'
    print('PASS',len(files),'package members plus manifest',flush=True)
def sources(repo):
    with (root/'sources.csv').open(encoding='utf8') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==15
    for r in rows:
        name=r['repository_path']
        p=(repo/name).resolve()
        assert p.is_relative_to(repo) and p.is_file(),name
        b=p.read_bytes()
        assert digest(b)==r['sha256'] and hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==r['git_blob'],name
        if '/studies/28-neighbor/input/' in name:assert b==(root/'input'/p.name).read_bytes()
    print('PASS 15 source bindings and both supplied input tables.',flush=True)
def run(path,*args):
    subprocess.run([sys.executable,'-I','-B','-X','utf8',str(root/path),*map(str,args)],cwd=root,check=True)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path)
    args=p.parse_args()
    inventory()
    if args.source:
        repo=args.source.resolve()
        sources(repo)
        run('signature/check_signatures.py',repo)
        run('checks/check_channels.py',repo)
        sources(repo)
    else:
        run('signature/check_signatures.py')
        run('checks/check_channels.py')
    run('checks/check_memory.py')
    inventory()
    print('PASS stated controls. The native physical assignment remains open.')
if __name__=='__main__':main()
