"""Package original RI-08 outputs and metadata without third-party full texts."""
import hashlib,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'downloads/research/ri08'
NAME='OIBOK-RI08-Review-Package-v0.1-2026-12-31.zip';MANIFEST='OIBOK-RI08-Package-Manifest-2026-12-31.json'
files=[]
for p in sorted(OUT.iterdir()):
    if p.name in {NAME,MANIFEST} or not p.is_file():continue
    assert p.suffix in {'.md','.pdf','.csv','.json'} and p.name.startswith('OIBOK-RI08-'),p
    files.append({'path':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
data={'initiative':'RI-08','version':'0.1','date':'2026-12-31','scope':'Original research outputs, source metadata and verification records; no third-party full texts','files':files}
(OUT/MANIFEST).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(OUT/NAME,'w',zipfile.ZIP_DEFLATED) as z:
    for r in files:z.write(OUT/r['path'],r['path'])
    z.write(OUT/MANIFEST,'MANIFEST-SHA256.json')
print(json.dumps({'package':NAME,'payloads':len(files),'entries':len(files)+1,'bytes':(OUT/NAME).stat().st_size,'sha256':hashlib.sha256((OUT/NAME).read_bytes()).hexdigest()},indent=2))
