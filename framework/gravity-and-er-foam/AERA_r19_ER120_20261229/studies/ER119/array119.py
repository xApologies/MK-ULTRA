"""Re-evaluate the H+H runner's deposited T5 boundary array with the standard library."""
import ast,csv,hashlib,math,struct,zipfile
from pathlib import Path

D=Path(__file__).resolve().parent
def unpack(raw):
    assert raw[:8]==b'\x93NUMPY\x01\x00'
    n,=struct.unpack_from('<H',raw,8)
    meta=ast.literal_eval(raw[10:10+n].decode('ascii').strip())
    assert meta==dict(descr='<f8',fortran_order=False,shape=(32,32,32))
    return struct.unpack('<32768d',raw[10+n:])

def verify():
    with (D/'array_source.tsv').open(encoding='utf-8') as stream:
        record,=list(csv.DictReader(stream,delimiter='\t'))
    file=D/'records'/Path(record['repository_path']).name
    assert hashlib.sha256(file.read_bytes()).hexdigest()==record['file_SHA256']
    with zipfile.ZipFile(file) as z:
        assert z.testzip() is None
        field=unpack(z.read('persistence.npy'))
        archived=unpack(z.read('timeshell_interface_strength.npy'))
    assert all(math.isfinite(x) and x>0 for x in field)
    diffs=[]
    for index,x in enumerate(field):
        a=0.0;n=0
        # C-order axes, forward then backward per axis, exactly as in the saved source.
        for stride in (1024,32,1):
            i=(index//stride)%32
            if i<31:a+=abs(field[index+stride]-x);n+=1
            if i>0:a+=abs(x-field[index-stride]);n+=1
        diffs.append(a/n)
    assert tuple(diffs)==archived
    assert min(archived)>0
    print('PASS archived H+H T5 array. All 32,768 mean neighbor contrasts agree exactly. Persistence and contrast are positive everywhere, so a strictly positive mask has no internal cut.')
if __name__=='__main__':verify()
