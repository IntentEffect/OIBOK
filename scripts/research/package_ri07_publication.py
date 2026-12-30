"""Package original RI-07 research outputs, excluding private/third-party inputs."""
import hashlib
import json
import zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri07'
NAME='OIBOK-RI07-Review-Package-v0.1-2026-12-31.zip'
MANIFEST='OIBOK-RI07-Package-Manifest-2026-12-31.json'
files=[]
for p in sorted(OUT.iterdir()):
    if p.name in {NAME,MANIFEST} or not p.is_file():continue
    assert p.suffix in {'.md','.pdf','.csv','.json'},p
    assert p.name.startswith('OIBOK-RI07-'),p
    files.append({'path':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
data={'initiative':'RI-07','version':'0.1','date':'2026-12-31','scope':'Original research outputs, source metadata and check records; no private course material or third-party full texts','files':files}
(OUT/MANIFEST).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
with zipfile.ZipFile(OUT/NAME,'w',zipfile.ZIP_DEFLATED) as z:
    for item in files:z.write(OUT/item['path'],item['path'])
    z.write(OUT/MANIFEST,'MANIFEST-SHA256.json')
print(json.dumps({'package':NAME,'files':len(files),'entries':len(files)+1,'bytes':(OUT/NAME).stat().st_size},indent=2))
