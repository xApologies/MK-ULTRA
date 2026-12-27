"""Restore verified historical research checkpoints from the portable notebooks.
No code from a notebook is executed. Use --out with a new directory outside
the repository if local copies are needed. Without arguments, verify only.
"""
from pathlib import Path
import json,hashlib,argparse

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(ok,why):
    if not ok:raise ValueError(why)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    root=Path(__file__).resolve().parent
    index=json.loads((root/"checkpoints.json").read_bytes())
    originals={}
    for name,pair in index["editions"].items():
        require(Path(name).name==name and "/" not in name and "\\" not in name,"Invalid source name")
        portable=(root.parent/name).read_bytes()
        require(sha(portable)==pair["portable_sha256"],"Wrong portable file "+name)
        require(portable.count(b"original-inputs")==5,"Unexpected placeholder count")
        raw=portable.replace(b"original-inputs",b"/"+b"mnt"+b"/data")
        require(sha(raw)==pair["original_sha256"] and len(raw)==pair["original_bytes"],"Original digest mismatch")
        originals[name]=raw
    old=originals['ATLAS_OF_BECOMING_LIVE_MODEL_v2.5.0.md']
    require(len(old)==341787 and sha(old)=="30b8245e0b2500de34733a572037145b2f2ced39429be89afd4e87ad1de37985","Report E.1 mismatch")
    require(originals['ATLAS_OF_BECOMING_LIVE_MODEL_v2.5.1.md'].startswith(old),"Notebook ancestry mismatch")
    for row in index['slices']:
        name=row['name']
        require(Path(name).name==name and name not in originals and name.endswith(('.md','.json')) and "/" not in name and "\\" not in name,"Invalid saved name")
        start,n=row['offset'],row['bytes']
        b=old[start:start+n]
        require(start>=0 and len(b)==n and sha(b)==row['sha256'],"Mismatch "+name)
        originals[name]=b
    require(len(originals)==19,'Incorrect number of source records')
    if args.out is not None:
        out=args.out.resolve()
        require(not out.is_relative_to(root.parents[4]),"Choose a destination outside this checkout")
        out.mkdir(parents=False,exist_ok=False)
        for name,b in originals.items():
            with (out/name).open('xb') as f:f.write(b)
            require((out/name).read_bytes()==b,"Output readback failed")
    print("PASS. 18 notebooks and one embedded JSON result match their saved bytes. E.1 v2.5.0 verified.")
if __name__=="__main__":main()
