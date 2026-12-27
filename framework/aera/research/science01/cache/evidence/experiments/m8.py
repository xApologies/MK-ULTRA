"""M8 metric consistency and source receipt. No source code from uploads is run.
  python -B m8.py
  python -B m8.py --reader PATH_TO_R19_PDF --sources HISTORICAL_ROOT
Basic calculation requires NumPy. Source checks also use PyMuPDF.
"""
import argparse,csv,hashlib,io,json,math,re
from pathlib import Path
from zipfile import ZipFile
import numpy as np

def need(test, message):
    if not test: raise ValueError(message)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(z,key):
    need(z.namelist().count(key)==1,key)
    return z.read(key)
def page(doc,number):return ' '.join(doc[number-1].get_text().split())
s5=(11,32,32,32,2)
r5,f5,e5,p5=.9999839380,.9892750057,.0019193722,.0089030650
r3,m3=.9631099269,.08520533
def calc(r,e):return e/math.sqrt((1-r)*(1+r))
def arithmetic():
    n=math.prod(s5)
    # Explicit counterexample only. No arrays are saved. None are data from aera.
    x=r5*calc(r5,e5)*np.tile([1.,1.,-1.,-1.],n//4)
    b=math.sqrt((n*e5**2-4*p5**2)/(n-4))
    err=b*np.tile([1.,-1.,1.,-1.],n//4)
    err[:4]=[p5,-p5,p5,-p5]
    w=np.tile([1.,-1.,-1.,1.],n//4)
    z=f5*x+r5*calc(r5,e5)*math.sqrt(1-f5**2)*w
    # Both outputs access x through a side channel. Neither depends on z.
    y=x+err
    q=dict(forward_correlation=float(np.corrcoef(x,z)[0,1]),
           return_correlation=float(np.corrcoef(x,y)[0,1]),
           rms=float(np.sqrt(np.mean((y-x)**2))),max_absolute=float(abs(y-x).max()))
    for a,c in zip(q.values(),[f5,r5,e5,p5]):
        need(abs(a-c)<1e-11,'illustrative summary differs')
    return dict(scope='Numerical consistency checks only. No original run was reconstructed.',
                assumptions='Unweighted Pearson and unscaled RMS on identical entries with population variances.',
                reported5=dict(shape=s5,entries=n,forward=f5,returned=r5,rms=e5,max_absolute=p5),
                reported3=dict(returned=r3,mse=m3),
                max_input_sd5=calc(r5,e5), max_input_sd3=calc(r3,math.sqrt(m3)),
                max_input_sd5_allowing_rounding=calc(r5+5e-11,e5+5e-11),
                rms3_if_MSE_means_entrywise=math.sqrt(m3),
                synthetic_side_channel_control_only=q,nonpeak_error_magnitude=b)
def reader(path):
    import fitz
    h=sha(path.read_bytes())
    need(h=='2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34','reader mismatch')
    names=['AERA_Publication_QMO_AuthorProof_r04.zip','mathematical/AERA_Publication_QMO_r03.zip','legacy/aera_Publication_QMO.zip','seed/MK_Ultra_Tome_QMO_r04a.zip','complete_baseline/checkpoints/archives/Genesis_GR_Step_03.zip','Genesis_GR_Step_03/source/3_Audit_2_original.zip','GENESIS_GR_DROPIN_v1.2.1/PRIOR_PASS/GENESIS_GR_v1_1/PRIOR/GENESIS_GR_v1/SOURCE_LIBRARY/Identity Through History.zip']
    with fitz.open(path) as d:
        for n,s in [(32,'0.9999839380'),(860,'0.9631099269'),(1810,'0.9631099269')]:
            need(s in page(d,n),str(n))
        b=d.embfile_get(names[0])
    inputs={names[0]:sha(b)}
    for name in names[1:]:
        with ZipFile(io.BytesIO(b)) as z: b=read(z,name)
        inputs[name]=sha(b)
    evidence={}
    with ZipFile(io.BytesIO(b)) as z:
        for tail in ['FORMAL/03_PERSISTENCE_VS_RECOVERY.md','SOURCES/POINTERS/PROJECT_SOURCE_POINTERS.md']:
            key='IDENTITY_THROUGH_HISTORY_V1_0_20260816/'+tail
            v=read(z,key)
            lines=[i for i,s in enumerate(v.decode('utf-8-sig').splitlines(),1) if '0.9631099269' in s]
            need(len(lines)==1,key)
            if 'POINTERS' in key: need('Pipeline Report.pdf' in v.decode().splitlines()[lines[0]-1],key)
            evidence[key]={'sha256':sha(v),'line':lines[0]}
    return dict(r19_sha256=h,pages=[32,860,1810],attachment_chain=inputs,source_records=evidence)
def sources(base):
    import fitz
    q={}
    paths=['Dark Matter/MK43U_Persistent_Recursive_Topology_13_Page_Report.pdf','Navier Stokes/Pipeline Report.pdf','MK 43 Ultra/REPORT.pdf','_backpack/O.zip','Dark Matter/O.zip','Navier Stokes/Pipeline.zip','Navier Stokes/Pipeline 2.zip','Navier Stokes/Environment.zip','T0_T7_STAGE_METRICS.csv','MK 43 Ultra/T0_T7_stage_metrics.csv','Mapping with Chirality/H.zip']
    files=[base/p for p in paths]
    for n,f in zip(paths,files):q[n]=sha(f.read_bytes())
    for i,n,strings in [(0,6,['11, 32, 32, 32, 2','0.9892750057','0.9999839380','0.0019193722','0.0089030650']),(1,2,['0.9631099269','0.08520533']),(2,7,['0.9999839380'])]:
        with fitz.open(files[i])as doc:need(all(s in page(doc,n)for s in strings),paths[i])
    with ZipFile(files[3])as z:
        w=read(z,'MK43U_Oxygen_Manifold_Phase5_v1/oxygen_phase5_setlift_5d.npy')
        x=np.load(io.BytesIO(w),allow_pickle=False)
        sd=float(np.std(x,dtype=np.float64))
        oxygen=dict(npy_sha256=sha(w),shape=x.shape,entry_count=x.size,dtype=str(x.dtype),population_sd=sd,
                    min_rmse=sd*math.sqrt(1-r5*r5),min_rmse_allowing_rounding=sd*math.sqrt(1-(r5+5e-11)**2),
                    min_correlation_if_reported_rmse=math.sqrt(1-(e5/sd)**2))
        need(x.shape!=s5 and oxygen['min_rmse_allowing_rounding']>e5+5e-11,'candidate oxygen')
    with ZipFile(files[4])as z:need(any(s.endswith('part_O.bin')for s in z.namelist()),'R62 archive')
    with ZipFile(files[5])as z:
        v=read(z,'MK43U_Phase3_Ready_Recursive_Continuity_Pipeline_v0_3/src/phase3_ready_scaffold.py')
        need(b'not a full simulator' in v,'scaffold')
    with ZipFile(files[6])as z:
        need(b'Reference pseudocode' in read(z,'r4_r5_r6_reference_pseudocode.py'),'pseudocode')
    with ZipFile(files[7])as z:
        for f in files[5:7]:
            b=read(z,'MK43U_ER_Foam_Environment_v0_1/components/'+f.name)
            need(b==f.read_bytes(),f.name)
    for f in files[8:10]:
        with f.open(encoding='utf-8-sig')as stream:
            a=list(csv.reader(stream))
        need([s[0] for s in a[1:]]==['T'+str(j)for j in range(8)],f.name)
    with ZipFile(files[10])as z:
        w=read(z,'hydrogen_v2_setlift_5d.npy')
        x=np.load(io.BytesIO(w),allow_pickle=False)
        sd=float(np.std(x,dtype=np.float64))
        hydrogen=dict(npy_sha256=sha(w),shape=x.shape,entry_count=x.size,dtype=str(x.dtype),population_sd=sd,
                       min_rmse=sd*math.sqrt(1-r5*r5))
        need(x.shape!=s5 and hydrogen['min_rmse']<e5,'candidate hydrogen')
    return dict(sha256=q,oxygen_candidate=oxygen,hydrogen_candidate=hydrogen,environment_pipelines_identical=True,
                tested_reports=[6,2,7],metrics_csvs='eight forward rows each')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--reader',type=Path)
    p.add_argument('--sources',type=Path)
    a=p.parse_args()
    out=arithmetic()
    if a.reader:out['r19_trace']=reader(a.reader)
    if a.sources:out['source_checks']=sources(a.sources)
    print(json.dumps(out,indent=2))

