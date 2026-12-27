"""Read-only current author-proof publication access over sealed r03/native history.

Only the hash-pinned supplied r03 reconstruction loader executes. Native source
code in the preserved archive never executes. Current publication access is
explicitly versioned and never falls back to native or historical statements.
"""
from pathlib import Path, PurePosixPath
from dataclasses import dataclass
import argparse, hashlib, importlib.util, io, json, re, shutil, stat, sys, tempfile, zipfile
sys.dont_write_bytecode = True
EDITION = 'AERA-AuthorProof-r04-9fd6ccf0e6069c3e65960052'
MATH_EDITION = 'AERA-TimeSpace-r03-84d745baaf5caa44a4c09bf2'
PAYLOAD_NAME = 'AERA_Publication_QMO_AuthorProof_r04.zip'
BINDING_NAME = 'edition_binding_authorproof_r04.json'
PAYLOAD_SHA256 = '94f09ec2468c7256a7ce03445b42e3e5c13721a60a16c486bee27cf132227c7f'
PAYLOAD_BYTES = 96382643
BINDING_SHA256 = '0dae843c966ca736dca11b50844e22f33bd4048f140056a553b5d6b3d916f916'
R03_LOADER_SHA256 = 'c984fa205038dbcbec1c0a2b813f534d95651588301224d4dce1668f42bdffbf'
RESERVE = 100*1024**3
LIMIT = 256*1024**2
MEMBERS = 100

def digest(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024**2),b''):h.update(b)
    return h.hexdigest()

def _file(root,name):
    if not isinstance(name,str):raise ValueError('Non-string bound path')
    p=PurePosixPath(name)
    if '\\' in name or p.is_absolute() or any(s in ('','.','..') for s in name.split('/')) or any(':' in s for s in p.parts):
        raise ValueError('Unsafe bound path')
    target=(Path(root)/Path(*p.parts)).resolve();target.relative_to(Path(root).resolve())
    return target

def _one(rows,key,value):
    found=[r for r in rows if r[key]==value]
    if not found:raise KeyError(value)
    if len(found)!=1:raise ValueError('Ambiguous '+key)
    return found[0]

def _checked(root,row):
    raw=_file(root,row['path']).read_bytes()
    if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:
        raise ValueError('Bound member mismatch: '+row['path'])
    return raw

def _binding(root):
    raw=(Path(root)/BINDING_NAME).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=BINDING_SHA256:raise ValueError('Author-proof binding mismatch')
    b=json.loads(raw)
    if b['edition_id']!=EDITION or b['mathematical_lineage_edition_id']!=MATH_EDITION:raise ValueError('Wrong edition')
    names=[r['path'].casefold() for r in b['files']]
    if len(names)!=len(set(names)):raise ValueError('Ambiguous bound inventory')
    return b

def _bound(root,b,path):return _checked(root,_one(b['files'],'path',path))
def _json(root,b,path):return json.loads(_bound(root,b,path))

def _math_loader(root):
    p=Path(root)/'mathematical/reconstruct_qmo_r03.py'
    if digest(p)!=R03_LOADER_SHA256:raise ValueError('Unverified mathematical loader')
    name='_aera_authorproof_r03_'+hashlib.sha256(str(p).encode()).hexdigest()[:12]
    if name in sys.modules:return sys.modules[name]
    spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec)
    sys.modules[name]=m;spec.loader.exec_module(m);return m

def _current(root,b):
    manifest=_json(root,b,'current/source_manifest.json');index=_json(root,b,'current/section_index.json')
    if manifest['edition_id']!=EDITION or index['edition_id']!=EDITION:raise ValueError('Stale current source index')
    if len(manifest['chapters'])!=36 or len({x['id'] for x in manifest['chapters']})!=36:raise ValueError('Incomplete chapter set')
    return manifest,index

def _section(root,b,manifest,index,chapter_id,anchor):
    ch=_one(manifest['chapters'],'id',chapter_id)
    sections=[x for x in index['sections'] if x['chapter_id']==chapter_id]
    s=_one(sections,'anchor',anchor)
    text=_bound(root,b,ch['path']).decode('utf-8-sig').replace('\r\n','\n')
    start,end=s['start_char'],s['end_char']
    if not 0<=start<end<=len(text):raise ValueError('Invalid section bounds')
    quote=text[start:end]
    if hashlib.sha256(quote.encode()).hexdigest()!=s['section_sha256']:raise ValueError('Current section hash mismatch')
    if not re.match(r'^#{1,6} [^\n]*\{#'+re.escape(anchor)+r'\}\s*(?:\n|$)',quote):raise ValueError('Current section anchor mismatch')
    return dict(edition_id=EDITION,chapter_id=chapter_id,chapter_path=ch['source_path'],packaged_path=ch['path'],
        chapter_sha256=ch['sha256'],anchor=anchor,section_sha256=s['section_sha256'],exact_section_text=quote,
        normalization='UTF-8 BOM removed; CRLF converted to LF; otherwise exact direct-heading section',
        hypotheses_and_domains='Retained verbatim in exact_section_text; no shortened substitute',
        mathematical_validation=False,source_layer='current_authorproof_publication')

@dataclass(frozen=True)
class AuthorProofPublicationQMO:
    root: Path
    @property
    def edition_id(self):return _binding(self.root)['edition_id']
    @property
    def mathematical_edition_id(self):return MATH_EDITION
    @property
    def mathematics(self):return _math_loader(self.root).PublicationQMO(self.root/'mathematical_restored')
    @property
    def canonical(self):return self.mathematics.canonical
    def connect(self):return self.mathematics.connect()
    def record(self,handle):return self.mathematics.record(handle)
    def historical_edition(self):return self.mathematics.historical_edition()
    def edition(self):return self.historical_edition()

    def _edition(self,edition):
        if edition!=EDITION:raise ValueError('Exact author-proof edition required; no version fallback')
        return _binding(self.root)

    def resolve_section(self,chapter_id,anchor,*,edition):
        b=self._edition(edition);manifest,index=_current(self.root,b)
        return _section(self.root,b,manifest,index,chapter_id,anchor)

    def resolve_publication(self,amendment_id,*,edition):
        b=self._edition(edition);manifest,index=_current(self.root,b)
        amendments=_json(self.root,b,'current/amendments.json')
        if amendments['edition_id']!=EDITION:raise ValueError('Stale amendment index')
        record=_one(amendments['amendments'],'amendment_id',amendment_id)
        if record['native_qmo_ids']!=[]:raise ValueError('Unverified native mapping forbidden')
        result=dict(record)
        result.update(edition_id=EDITION,source_layer='current_authorproof_publication',
          mathematical_lineage_edition_id=MATH_EDITION,
          amendment_identity_scope='Inherited publication amendment lineage; returned sections are current author-proof source, not native-object substitutions.',
          sections=[_section(self.root,b,manifest,index,s['chapter_id'],s['anchor']) for s in record['sections']],
          scientific_obligations=amendments['scientific_obligations'],access_is_mathematical_proof=False)
        return result

    def foreword(self,*,edition):
        b=self._edition(edition);row=_one(b['files'],'path','current/AERA_Foreword.md')
        return dict(edition_id=EDITION,approved_source_sha256=row['sha256'],exact_markdown=_checked(self.root,row).decode('utf8'),scientific_claim_validation=False)

    def front_matter(self,name,*,edition):
        b=self._edition(edition);manifest,index=_current(self.root,b)
        source=_one(manifest['front_matter'],'id',name)
        raw=_bound(self.root,b,source['path'])
        if hashlib.sha256(raw).hexdigest()!=source['sha256']:raise ValueError('Front-matter source mismatch')
        return dict(edition_id=EDITION,id=name,packaged_path=source['path'],source_path=source['source_path'],
            source_sha256=source['sha256'],exact_source_text=raw.decode('utf-8-sig').replace('\r\n','\n'),
            scientific_claim_validation=False,scope='Exact bound author-supplied front matter; no mathematical validation implied')

    def abstract(self,*,edition):return self.front_matter('abstract',edition=edition)
    def title_page(self,*,edition):return self.front_matter('title_page',edition=edition)

    def verify(self):
        b=_binding(self.root)
        for row in b['files']:_checked(self.root,row)
        manifest,index=_current(self.root,b)
        if {f['id'] for f in manifest['front_matter']}!={'foreword','abstract','title_page'}:raise ValueError('Incomplete front-matter set')
        for f in manifest['front_matter']:_bound(self.root,b,f['path'])
        sources={ch['id']:_bound(self.root,b,ch['path']).decode('utf-8-sig').replace('\r\n','\n') for ch in manifest['chapters']}
        keys=[]
        for s in index['sections']:
            keys.append((s['chapter_id'],s['anchor']));text=sources[s['chapter_id']]
            if not 0<=s['start_char']<s['end_char']<=len(text):raise ValueError('Invalid index bounds')
            quote=text[s['start_char']:s['end_char']]
            if hashlib.sha256(quote.encode()).hexdigest()!=s['section_sha256']:raise ValueError('Current index mismatch')
        if len(set(keys))!=len(keys):raise ValueError('Duplicate section identity')
        amendments=_json(self.root,b,'current/amendments.json')
        if len(amendments['amendments'])!=19 or amendments['edition_id']!=EDITION:raise ValueError('Incomplete amendment set')
        for a in amendments['amendments']:
            if a['native_qmo_ids']:raise ValueError('Native mapping introduced')
            for s in a['sections']:
                if (s['chapter_id'],s['anchor']) not in set(keys):raise ValueError('Unresolved amendment section')
        math=self.mathematics.verify()
        return dict(status='PASS',edition_id=EDITION,current_chapters=36,current_sections=len(keys),publication_amendments=19,
          mathematical_lineage_edition_id=MATH_EDITION,mathematical_capsule_unchanged=True,native_modified=False,
          mathematical_verification=math,front_matter_sources=3,scientific_revalidation=False)

def _input(source):
    p=Path(source).resolve()
    if p.suffix.lower()=='.pdf':
        from pypdf import PdfReader,filters
        old=filters.MAX_DECLARED_STREAM_LENGTH
        try:
            filters.MAX_DECLARED_STREAM_LENGTH=max(old,PAYLOAD_BYTES)
            reader=PdfReader(p)
            try:
                values=reader.attachments.get(PAYLOAD_NAME)
                if not values or len(values)!=1:raise ValueError('Missing or ambiguous author-proof payload')
                raw=values[0]
            finally:reader.close()
        finally:filters.MAX_DECLARED_STREAM_LENGTH=old
    else:raw=p.read_bytes()
    if len(raw)!=PAYLOAD_BYTES or hashlib.sha256(raw).hexdigest()!=PAYLOAD_SHA256:raise ValueError('Author-proof payload mismatch')
    return io.BytesIO(raw)

def reconstruct_qmo(source,destination,reserve_bytes=RESERVE):
    if reserve_bytes<RESERVE:raise ValueError('100 GiB reserve cannot be lowered')
    target=Path(destination).resolve()
    if target.exists():raise FileExistsError('Destination exists; no overwrite')
    target.parent.mkdir(parents=True,exist_ok=True)
    if shutil.disk_usage(target.parent).free<reserve_bytes+2*1024**3:raise OSError('Insufficient reserve')
    payload=_input(source);stage=Path(tempfile.mkdtemp(prefix='aera-authorproof-',dir=target.parent))
    try:
        with zipfile.ZipFile(payload) as z:
            infos=z.infolist()
            if len(infos)>MEMBERS or sum(i.file_size for i in infos)>LIMIT:raise ValueError('Payload expansion limit')
            raw=z.read(BINDING_NAME)
            if hashlib.sha256(raw).hexdigest()!=BINDING_SHA256:raise ValueError('Payload binding mismatch')
            b=json.loads(raw);expected={r['path']:r for r in b['files']};expected[BINDING_NAME]={'bytes':len(raw),'sha256':BINDING_SHA256}
            if len(expected)!=len(b['files'])+1 or {i.filename for i in infos}!=set(expected) or len(infos)!=len(expected):raise ValueError('Unexpected or duplicate members')
            for i in infos:
                p=_file(stage,i.filename)
                if i.is_dir() or i.flag_bits&1 or stat.S_ISLNK(i.external_attr>>16):raise ValueError('Unsafe payload member')
                p.parent.mkdir(parents=True,exist_ok=True);row=expected[i.filename];h=hashlib.sha256();size=0
                with z.open(i) as src,p.open('xb') as dst:
                    for chunk in iter(lambda:src.read(1024**2),b''):
                        size+=len(chunk)
                        if size>row['bytes'] or shutil.disk_usage(stage).free-len(chunk)<reserve_bytes:raise OSError('Payload size/reserve violation')
                        dst.write(chunk);h.update(chunk)
                if size!=row['bytes'] or h.hexdigest()!=row['sha256']:raise ValueError('Extracted payload mismatch')
        loader=_math_loader(stage)
        loader.reconstruct_qmo(stage/'mathematical/AERA_Publication_QMO_r03.zip',stage/'mathematical_restored',reserve_bytes)
        receipt=AuthorProofPublicationQMO(stage).verify()
        (stage/'authorproof_reconstruction_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf8')
        if target.exists():raise FileExistsError('Destination appeared')
        stage.rename(target)
    except BaseException as exc:
        raise RuntimeError('Isolated reconstruction attempt retained at '+str(stage)) from exc
    return AuthorProofPublicationQMO(target)

PublicationQMO=AuthorProofPublicationQMO
reconstruct_publication_qmo=reconstruct_qmo
if __name__=='__main__':
    p=argparse.ArgumentParser(description='Restore the exact current author-proof publication, preserving native r04a and Reader03')
    p.add_argument('source');p.add_argument('destination');a=p.parse_args()
    print(json.dumps(reconstruct_qmo(a.source,a.destination).verify(),indent=2))
