"""Validate both local snapshots and rerun the finite controls, Python 3.10+.
Use --full for the numerical extensions. External manuscript comparisons are
separate. Execute trusted copies only, without optimization, from any directory.
"""
import argparse
import csv
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
EARLIER = "AERA_r19_ER33_20261227"
PIN = "5fda52de6e8b3759f40402ffcc4e18b57e7bd4811ea92ba9701794461d1ec67f"

def check(ok, issue):
    if not ok:
        raise ValueError(issue)

def digest(f):
    return sha256(f.read_bytes()).hexdigest()

def intact(root):
    m = root / "SHA256SUMS.txt"
    if root.name == EARLIER:
        check(digest(m) == PIN, "Unexpected ER33 manifest")
    files = {}
    for f in root.rglob("*"):
        check(not f.is_symlink() and not getattr(f.lstat(), "st_file_attributes", 0) & 0x400,
              f"Unexpected link {f}")
        if f == m or f.is_dir():
            continue
        check(f.is_file(), f"Unexpected entry {f}")
        files[f.relative_to(root).as_posix()] = digest(f)
    expected = {}
    for line in m.read_text(encoding="utf-8").splitlines():
        d, name = line.split("  ", 1)
        check(name not in expected, "Repeated manifest entry")
        expected[name] = d
    check(expected == files, f"Check the inventory or SHA-256 in {root}")
    return digest(m)

def tsv(name):
    with (HERE/name).open(encoding="utf8", newline="") as fh:
        return list(csv.DictReader(fh,delimiter="\t"))

def validate_index(early):
    roots = {early.name: early, HERE.name: HERE}
    ids = [f"FO{n:02}" for n in range(1,5)] + [f"ER{n:02}" for n in range(1,53)]
    rows = tsv("INDEX.tsv")
    check([r["id"] for r in rows] == ids, "Incomplete series")
    meta = json.loads((HERE/"records.json").read_text(encoding="utf-8"))["records"]
    check([x['id'] for x in meta] == ids[-19:], "Bad new records")
    expected = {}
    for i, r in enumerate(rows):
        root = roots[r["snapshot"]]
        check(root == (early if i<37 else HERE), "Incorrect snapshot")
        f = root/r["document"]
        check(digest(f) == r["sha256"] and (root/r["register"]).is_file(), str(f))
        if i >= 37:
            a = meta[i-37]
            check(not a["amends_r19"] and a["sha256"] == r["sha256"] and
                  a["document"] == r["document"] and int(r["pages"]) == a["pages"]
                  and (HERE/a["script"]).is_file(), "Record mismatch")
        for p in range(1,int(r["pages"])+1):
            expected[r["id"],str(p)] = (root.name, r["document"])
    pages = tsv("sources/pages.tsv")
    check(len(pages)==len(expected)==372, "Page count")
    for r in pages:
        check(expected.pop((r["record"],r["page"]))==(r["snapshot"],r["document"])
              and r["heading"].strip(), "Page reference")
    links = tsv("sources/repository_links.tsv")
    check(len(links)==849, "Link occurrence count")
    counts = {r['id']:int(r['pages']) for r in rows}
    for r in links:
        loc = r["note_page"]
        valid = r["record"] in ("FO01","ER09") if loc=="HTML" else 1<=int(loc)<=counts[r["record"]]
        check(valid and
              r["original_uri"].startswith("https://github.com/"), "Bad link record")
    bindings = tsv("sources/ER52_sources.tsv")
    check([r["original_uri"] for r in links if r["record"]=="ER52"] ==
          [r["original_uri"] for r in bindings] and len(bindings)==40,"ER52 source index")
    print(f"PASS. {len(rows)} reports, {len(pages)} page entries and {len(links)} repository links.",flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline",type=Path,default=HERE.parent/EARLIER)
    p.add_argument("--full",action="store_true",help="include archived numerical extensions")
    a=p.parse_args()
    check(__debug__ and sys.version_info >= (3,10), "Use Python 3.10+ without -O")
    b=a.baseline.resolve(strict=True)
    check(b.name==EARLIER,"Wrong baseline path")
    pins = [intact(r) for r in (b,HERE)]
    validate_index(b)
    env = {k:v for k,v in os.environ.items() if k.upper() not in
           ("PYTHONPATH","PYTHONHOME","PYTHONOPTIMIZE","PYTHONSTARTUP")}
    env.update(PYTHONDONTWRITEBYTECODE="1",PYTHONUTF8="1")
    with tempfile.TemporaryDirectory() as cwd:
        def run(path,*args,code=0):
            out = subprocess.run([sys.executable,"-I","-B","-X","utf8",str(path),*map(str,args)],
                      env=env,cwd=cwd,capture_output=True,encoding="utf8",errors="replace")
            if out.returncode!=code:
                raise ValueError(f"{path.name} exited {out.returncode}, expected {code}\n"
                                 +out.stdout[-2400:]+out.stderr[-2400:])
            return out.stdout
        prev=run(b/"verify.py",*(["--full"] if a.full else []))
        print("\n".join(x for x in prev.splitlines() if "bundled checks" in x or
              x.startswith(("External reader","numpy ","scipy "))),flush=True)
        if not a.full:
            print("Standard mode omits numerical extensions of ER33, ER35 and ER38.")
        for n in range(34,53):
            f=HERE/"checks"/f"aera_ER{n}_verify.py"
            args=[]
            if n==34:
                args=["--graph",b/"checks/figure_6_8.json"]
            if n in (36,37) or (a.full and n in (35,38)):
                args=["--archive",b]
            result=run(f,*args)
            if n==52:
                check("11520" in result and "[10206, 924, 390]" in result,"ER52 enumeration")
            print(f"PASS. ER{n}"+(" (ER33 data)" if args else ""),flush=True)
        cases = sorted((HERE/"examples").glob("*.json"))
        check(len(cases)==4,"Need four controls")
        for case, count, code, canon in zip(cases,[4,1,1,0],[0,0,1,1],[True,False,False,False]):
            x = json.loads(run(f,"--case",case,code=code))
            check(x["maps"]==count and x["unique"]==(count==1) and
                  x["representative_allowed"]==canon and x["closed_recovery"]["exact"]==(code==0)
                  and x["joint_recovery"]["exact"] and x["input_recovery"]["exact"]==(count>0),case)
            print(f"PASS. {case.name} returned {count} maps and expected status {code}.")
    check([intact(r) for r in (b,HERE)]==pins, "Snapshot changed during replay")
    print("PASS. Both snapshots intact after replay. ER34–52 ran 19 scripts and four case checks.")
    print("Finite checks only. No physical certification or manuscript-wide audit.")

if __name__=="__main__":
    try:
        main()
    except (OSError,ValueError,KeyError,TypeError) as e:
        sys.exit("Stopped. "+str(e))
