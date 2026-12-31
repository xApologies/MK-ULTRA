"""Search the relative paths in a local release index, without fetching payloads."""
import argparse, gzip, hashlib, json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
DEFAULT=HERE/'paths.jsonl.gz'
PIN='b9eee43881328b396984666712af55edf56aeaf363eac3e3a8fcaca21e363e2f'

def main():
    cmd=argparse.ArgumentParser(description=__doc__)
    cmd.add_argument('query',help='Case-insensitive substring, for example ER200')
    cmd.add_argument('--paths',type=Path,default=DEFAULT,help='Optional paths.jsonl.gz asset')
    cmd.add_argument('--sha256',default=PIN,help='SHA-256 of the compressed paths asset')
    cmd.add_argument('--limit',type=int,default=25)
    cmd.add_argument('--dirs',action='store_true',help='Directories only')
    args=cmd.parse_args()
    if not args.query or args.limit<=0:cmd.error('Use a nonempty query and positive result limit')
    count=0
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    with args.paths.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=args.sha256:cmd.error('Index checksum mismatch')
        stream.seek(0)
        query=args.query.casefold()
        with gzip.GzipFile(fileobj=stream) as rows:
            for path,n,h,_ in map(json.loads,rows):
                if args.dirs and h is not None:continue
                if query in path.casefold():
                    print(('dir' if h is None else str(n))+'\t'+path)
                    count+=1
                    if count==args.limit:break
    print('Shown:',count,file=sys.stderr)
if __name__=='__main__':main()
