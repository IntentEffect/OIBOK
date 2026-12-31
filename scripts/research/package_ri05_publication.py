"""Package the current RI-05 reports and audit without third-party full texts.

Run after publication records, validation and PDF QA have been updated. The
manifest fingerprints every included file except itself and the archive.
"""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri05'
DATE='2026-12-28'

def main():
    for source,target in [
        ('ri05-publication-record.md',f'OIBOK-RI05-Publication-Record-v0.1-{DATE}.md'),
        ('ri05-audit.md',f'OIBOK-RI05-Executed-Audit-v0.1-{DATE}.md'),
        ('ri05-sources.md',f'OIBOK-RI05-Source-Appraisals-v0.1-{DATE}.md'),
    ]:
        (OUT/target).write_bytes((ROOT/'content/research'/source).read_bytes())
    records=[]
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or p.suffix=='.zip' or p.name=='MANIFEST-SHA256.json':continue
        records.append({'path':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
    manifest={'version':'0.1','date':DATE,'scope':'RI-05 working publication package; manifest excludes itself and archive to avoid circular hashing.','files':records}
    (OUT/'MANIFEST-SHA256.json').write_text(json.dumps(manifest,indent=2)+'\n')
    target=OUT/f'OIBOK-RI05-Review-Package-v0.1-{DATE}.zip'
    with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(OUT.rglob('*')):
            if not p.is_file() or p.suffix=='.zip':continue
            info=zipfile.ZipInfo(p.relative_to(OUT).as_posix(),(2026,12,28,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            z.writestr(info,p.read_bytes())
    with zipfile.ZipFile(target) as z:
        assert z.testzip() is None
        for a in records:
            b=z.read(a['path']);assert len(b)==a['bytes'];assert hashlib.sha256(b).hexdigest()==a['sha256']
    print(json.dumps({'package':str(target.relative_to(ROOT)),'manifest_files':len(records),'archive_entries':len(records)+1,'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'status':'pass'}))
if __name__=='__main__':main()
