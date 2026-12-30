"""Verify RI-07 preservation, evidence links, blank records and package bytes."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri07'
MUTABLE={'README.md','CHANGELOG.md','content/guide/index.md','content/knowledge/index.md','content/research/index.md','website/blog-posts.json','website/extra-pages.json','website/agents.mjs'}
NAVIGATION={p.relative_to(ROOT).as_posix() for p in (ROOT/'content/diagrams').glob('*.md')}|{'content/tools/index.md','content/model/index.md'}

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path): return json.loads(path.read_text())

def verify(check_package=False):
    baseline=read(OUT/'OIBOK-RI07-Repository-Baseline-2026-12-31.json')
    unchanged=[];edited=[]
    for row in baseline['files']:
        p=ROOT/row['path'];assert p.is_file(),f'Missing baseline {p}'
        if digest(p)==row['sha256']:unchanged.append(row['path'])
        else:
            assert row['path'] in MUTABLE|NAVIGATION,f'Unexpected baseline edit {p}'
            if row['path'] in NAVIGATION:
                restored=p.read_text().replace('0.7.12','0.7.11').encode()
                assert hashlib.sha256(restored).hexdigest()==row['sha256'],f'Navigation edit exceeds edition label: {p}'
            edited.append(row['path'])
    result={'initiative':'RI-07','date':'2026-12-31','baseline_commit':baseline['commit'],'baseline_files_unchanged':len(unchanged),'permitted_current_index_updates':edited}
    sources=read(OUT/'OIBOK-RI07-Source-Appraisals-v0.1-2026-12-31.json')['sources']
    claims=read(OUT/'OIBOK-RI07-Claim-Ledger-v0.1-2026-12-31.json')['claims']
    ids={x['source_id'] for x in sources}; cids={x['claim_id'] for x in claims}
    assert len(ids)==len(sources)==34 and len(cids)==len(claims)==14
    assert sum(s['access_level']=='selected_full_text_sections' for s in sources)==27
    assert {s for r in claims for s in r['source_ids']}==ids
    for label,rows in [('Source-Appraisals',sources),('Claim-Ledger',claims)]:
        with (OUT/f'OIBOK-RI07-{label}-v0.1-2026-12-31.csv').open(newline='') as f: exported=list(csv.DictReader(f))
        assert len(exported)==len(rows)
        for a,b in zip(rows,exported,strict=True):
            for k,v in a.items(): assert b[k]==('; '.join(v) if isinstance(v,list) else str(v)),(label,k)
    result['evidence']={'unique_sources':34,'body_sections':27,'limited_access':7,'qualified_claims':14,'all_sources_linked':True,'csv_json_agree':True}
    inventory_rows=0;csv_count=0
    sets={'TRACE':('0.7','0.8',{'integrated_stages':'Integrated-Stage-Register','chapters':'Chapter-Trace-Register','process_stages':'Process-Stage-Register','transitions':'Transition-Register','constructs':'Construct-Trace-Register','propositions':'Proposition-Trace-Matrix'}),'OPEN':('0.8','0.9',{'source_open_items':'Source-Open-Item-Register','integrated_open_questions':'Integrated-Open-Question-Register'}),'DIAG':('0.6','0.7',{'failure_modes':'Failure-Mode-Register','quality_dimensions':'Quality-Dimension-Register','indicator_groups':'Indicator-Group-Register','indicators':'Indicator-Register'})}
    for component,(old,new,tables) in sets.items():
        before=read(ROOT/f'downloads/research/Project-OI-BOK-{component}-001-Complete-Register-v{old}.json');after=read(ROOT/f'downloads/research/Project-OI-BOK-{component}-001-Complete-Register-v{new}.json')
        for key,name in tables.items():
            a,b=before[key],after[key];assert len(a)==len(b);inventory_rows+=len(a)
            for prior,current in zip(a,b,strict=True): assert all(current[k]==v for k,v in prior.items()),(component,key)
            with (ROOT/f'downloads/research/Project-OI-BOK-{component}-001-{name}-v{old}.csv').open(newline='') as f:oldrows=list(csv.DictReader(f))
            with (ROOT/f'downloads/research/Project-OI-BOK-{component}-001-{name}-v{new}.csv').open(newline='') as f:newrows=list(csv.DictReader(f))
            assert len(oldrows)==len(newrows)==len(a)
            for prior,current in zip(oldrows,newrows,strict=True): assert all(current[k]==v for k,v in prior.items()),(component,name)
            csv_count+=1
    assert inventory_rows==1559 and csv_count==12
    result['preservation']={'original_json_rows':inventory_rows,'csv_exports':csv_count,'prior_values_unchanged':True}
    for row in read(ROOT/'downloads/research/Project-OI-BOK-TRACE-001-Complete-Register-v0.8.json')['propositions']:
        if row['ri07_claim_ids']:
            selected=row['ri07_claim_ids'].split('; ');assert set(selected)<=cids
            expected={s for c in claims if c['claim_id'] in selected for s in c['source_ids']}
            assert set(row['ri07_source_records'].split('; '))==expected
    for name in ['Critical-Review','Sensemaking-Review-Specification','Study-and-Integration-Plan','Research-Protocol']:
        file=f'OIBOK-RI07-{name}-v0.1-2026-12-31.md'
        assert (OUT/file).read_bytes()==(ROOT/'content/research/ri07-review-2026-12-31'/file).read_bytes()
        assert (OUT/file).with_suffix('.pdf').is_file()
    with (OUT/'OIBOK-RI07-Sensemaking-Review-Template-v0.1-2026-12-31.csv').open(newline='') as f:rows=list(csv.reader(f))
    assert len(rows)==1 and len(rows[0])==len(set(rows[0]))==43
    result['template']={'fields':43,'observation_rows':0,'status':'blank'}
    pages=read(ROOT/'website/extra-pages.json')+read(ROOT/'website/blog-posts.json')
    for page in pages: assert (ROOT/page['source']).is_file(),page['source']
    assert len({x['path'] for x in pages})==len(pages)
    new_sources=[ROOT/p['source'] for p in pages if 'ri07' in p['source'] or p['path']=='/blog/when-everyone-agrees-on-the-explanation/']
    for p in new_sources:
        text=p.read_text();assert not re.search(r'Coursera|The AI Transformation Advisor|67%|private-inputs',text),p
    result['routing']={'new_research_routes':sum('/research/ri-07/' in p['path'] for p in pages),'registered_sources_exist':True,'no_duplicate_routes':True}
    if check_package:
        manifest=read(OUT/'OIBOK-RI07-Package-Manifest-2026-12-31.json')
        package=OUT/'OIBOK-RI07-Review-Package-v0.1-2026-12-31.zip'
        with zipfile.ZipFile(package) as z:
            assert set(z.namelist())=={r['path'] for r in manifest['files']}|{'MANIFEST-SHA256.json'}
            for row in manifest['files']:
                assert z.read(row['path'])==(OUT/row['path']).read_bytes()
                assert hashlib.sha256(z.read(row['path'])).hexdigest()==row['sha256']
            assert z.read('MANIFEST-SHA256.json')==(OUT/'OIBOK-RI07-Package-Manifest-2026-12-31.json').read_bytes()
        result['package']={'entries':len(manifest['files'])+1,'sha256':digest(package)}
    result['status']='pass';return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--package',action='store_true');p.add_argument('--write',action='store_true');a=p.parse_args()
    result=verify(a.package)
    if a.write:
        assert not a.package,'Do not change a file already contained in its checked package'
        (OUT/'OIBOK-RI07-Integrity-Checks-2026-12-31.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
