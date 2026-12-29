"""ER114. A separate positive control from archived H-v2 inputs.
Exact integer comparison of response differences with no chosen gain.
Run verify() with the H2 directory beside this file. No third-party imports.
"""
from pathlib import Path
from hashlib import sha256
from ast import literal_eval
from decimal import Decimal
import json, csv, struct

root=Path(__file__).resolve().parent/'H2'
side=32
n=side**3
# Every finite binary32 value is an integer times 2^-149.
D=1<<149


def raw(words,shape,channel=0):
    assert words[:8]==b'\x93NUMPY\x01\x00'
    off=10+int.from_bytes(words[8:10],'little')
    assert literal_eval(words[10:off].decode('ascii'))==dict(
        descr='<f4',fortran_order=False,shape=shape)
    assert len(words)==off+4*n*(shape[0] if len(shape)==4 else 1)
    def scaled(v):
        sign=-1 if v>>31 else 1
        exp=(v>>23)&255
        frac=v&((1<<23)-1)
        assert exp!=255
        return sign*(frac if not exp else ((1<<23)+frac)<<(exp-1))
    return [scaled(q) for q in struct.unpack_from('<%dI'%n,words,off+4*n*channel)]


def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    sha=lambda p:sha256(p.read_bytes()).hexdigest()
    index=root/'H2.json'
    assert sha(index)=='e8e826dfbdeebc4ac9773043c70b60f6c5bd43106d11896eac717fcc55e1705e'
    names={Path(k).name:v['sha256'] for k,v in json.loads(index.read_bytes())['members'].items()}
    def checked(name):
        p=root/name
        assert sha(p)==names[name]
        return p.read_bytes()
    meta=json.loads(checked('hydrogen_v2_manifest.json'))
    channel=meta['channel_order'].index('occupancy_load_1e')
    assert channel==3
    X=raw(checked('hydrogen_v2_chirality_field.npy'),(side,)*3)
    C=raw(checked('hydrogen_v2_source_projection_4d.npy'),(13,)+(side,)*3,channel)
    assert min(C)>=0
    # F_r = r*X*C/[D*(D+r*C)] for the r identical inputs in the archive.
    # Drop the positive common r/D. Compare by exact cross multiplication.
    numer=[x*c for x,c in zip(X,C)]
    rev=[];sameC=[];total=0
    for stride in (side**2,side,1):
        changes=equal_load=0
        for i in range(n):
            if (i//stride)%side==side-1:continue
            j=i+stride
            a=numer[j]
            b=numer[i]
            signs=[]
            for r in (1,2):
                left=a*(D+r*C[i])
                right=b*(D+r*C[j])
                assert left!=right and abs(left)!=abs(right)
                # An independent expansion, affine in copy count r.
                assert left-right==D*(a-b)+r*C[i]*C[j]*(X[j]-X[i])
                signs.append(left>right)
            changes+=signs[0]!=signs[1]
            equal_load+=C[i]==C[j]
            total+=1
        rev.append(changes)
        sameC.append(equal_load)
    assert total==3*side*side*(side-1)==95232
    assert rev==[130,430,132] and sameC==[1024,0,1024]
    print('PASS H-v2 exact response contrast on all',total,'edges in each source control, including',sum(sameC),'equal-load edges.')
    print('PASS one vs two identical H inputs:',sum(rev),'contrast sign reversals by axis',rev)
    logs=[]
    for name in ('ONE_H_T0_T7_control.csv','T0_T7_stage_metrics.csv','PAIR_CLOSURE_ABLATION_T0_T7.csv'):
        rows=list(csv.DictReader(checked(name).decode('ascii').splitlines()))
        t0,t1=rows[:2]
        assert (t0['stage'],t1['stage'])==('T0','T1')
        m='environment_chirality_abs_mean'
        peak='environment_chirality_max_abs'
        assert Decimal(t0[peak])==Decimal(t0[m])==0
        assert Decimal(t1[peak])>Decimal(t1[m])>0
        assert Decimal(t1['environment_adjacency_memory_mean'])>0
        logs.append(t1)
    assert logs[1]==logs[2]
    print('PASS T0/T1 ledger contrasts, controls and pair-closure ablation. This is not a Genesis placement or ER activation.')


if __name__=='__main__':verify()
