"""Validate the ten preserved studies. Use --full for the offline math checks."""
import argparse
import csv
import hashlib
from pathlib import Path, PurePosixPath
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PIN = 'b64366b63976aba49dfb657ad3d87b3bd4ddfe14'
STAGES = ('19-weak','20-activation','21-preresolution','22-provenance','23-return',
          '24-energy','25-cases','26-firing','27-silent','28-neighbor')
CHECKS = (11,6,5,6,7,7,6,6,6,7)
REPO = 'https://github.com/xApologies/MK-ULTRA/blob/' + PIN + '/'


def need(ok, name):
    if not ok:
        raise SystemExit('FAIL ' + str(name))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path):
    with path.open('r', encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def file_at(base, name):
    parts = PurePosixPath(name)
    need(not parts.is_absolute() and '..' not in parts.parts and '\\' not in name
         and ':' not in name and parts.as_posix() == name, name)
    p = base.joinpath(*parts.parts)
    need(p.resolve() == p and p.is_file(), name)
    return p


def inventory():
    ledger = rows(file_at(ROOT,'archives.csv'))
    need([r['study'] for r in ledger] == list(STAGES), 'archive order')
    school = ROOT / 'studies'
    need({p.name for p in school.iterdir() if p.name != '__pycache__'} == set(STAGES), 'study directories')
    total = 0
    jobs = []
    references = {}
    for row, count in zip(ledger,CHECKS):
        stage = row['study']
        folder = school / stage
        manifest = file_at(folder,'SHA256SUMS.txt')
        need(digest(manifest) == row['study_manifest_sha256'], manifest)
        seen = {'SHA256SUMS.txt'}
        for line in manifest.read_text(encoding='utf-8').splitlines():
            stated, name = line.split('  ',1)
            need(name not in seen and digest(file_at(folder,name)) == stated, stage+'/'+name)
            seen.add(name)
        found = {p.relative_to(folder).as_posix() for p in folder.rglob('*')
                 if p.is_file() and '__pycache__' not in p.parts}
        need(found == seen and len(seen) == int(row['members']), (stage,found ^ seen))
        need(sum((folder/k).stat().st_size for k in seen) == int(row['expanded_bytes']), stage)
        need(file_at(folder,Path(row['archive']).stem+'.pdf').read_bytes().startswith(b'%PDF-'), stage)
        total += len(seen)
        checks = sorted(k for k in seen if Path(k).name.startswith('check_') and k.endswith('.py'))
        need(len(checks) == count, stage+' offline checks')
        jobs.append((stage,[folder/n for n in checks]))
        for r in rows(file_at(folder,'sources.csv')):
            key = r.get('repository_path',r.get('path'))
            url = r.get('pinned_url',r.get('revision_url'))
            need(url == REPO+key, key)
            detail = references.setdefault(key,[r['sha256'],set(),[]])
            need(r['sha256']==detail[0],key)
            if r.get('git_blob'):
                detail[1].add(r['git_blob'])
            detail[2].append(stage)
    pins = rows(file_at(ROOT,'pinned-sources.csv'))
    need(len(pins)==len(references)==44 and {r['repository_path'] for r in pins}==set(references),'source count')
    for r in pins:
        k=r['repository_path']
        sha,blobs,studies=references[k]
        need(r['sha256']==sha and blobs.issubset({r['git_blob']}) and r['used_by'].split()==studies
             and r['pinned_url']==REPO+k,k)
    nuses=sum(len(x[-1]) for x in references.values())
    need(nuses==114 and total==253,'study inventory')
    for name,count in [('all_steps.csv',6),('joint_history.csv',9)]:
        files=list(school.rglob(name))
        need(len(files)==count and len({digest(p) for p in files})==1, name)
    print('PASS 10 studies, 253 files, 10 reports, 67 offline programs, 114 source references, 44 pinned sources.',flush=True)
    print('PASS 6 matching event tables and 9 matching synchronized records.',flush=True)
    return jobs


def run(stage_jobs):
    stage,jobs=stage_jobs
    for path in jobs:
        result=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(path)],
                              cwd=path.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if result.returncode:
            print(result.stdout.decode('utf-8','replace'),flush=True)
            raise SystemExit('FAIL '+path.relative_to(ROOT).as_posix())
    return 'PASS '+stage+' ('+str(len(jobs))+' checks)'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='run all 67 offline check programs')
    parser.add_argument('--jobs', type=int, default=2, choices=range(1,11), help='parallel studies (default 2)')
    args=parser.parse_args()
    jobs=inventory()
    if args.full:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            for msg in pool.map(run, jobs):
                print(msg,flush=True)
        inventory()
        print('PASS 67 offline checks. Evidence is limited to the conditions in each study.')


if __name__=='__main__':
    main()
