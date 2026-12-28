"""Verify RI-05 source, record, historical-input and package consistency.

This is a publication-integrity check, not an empirical validation. Run with
Python 3 after packaging. It does not mutate publication content.
"""
from pathlib import Path
import csv,hashlib,json,re,zipfile
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri05'
DATE='2026-12-28'
def read(p):return json.loads(p.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def same_rows(old,new):
    assert len(old)==len(new)
    for a,b in zip(old,new):
        for key,value in a.items():assert b[key]==value,(key,a,b)
def leaves(obj):
    if isinstance(obj,dict):
        for v in obj.values():yield from leaves(v)
    else:yield obj

def main():
    baseline=read(OUT/f'protocol-baseline/OIBOK-RI05-Baseline-and-Protocol-Manifest-v0.1-{DATE}.json')
    for group,base in [('baseline_documents',ROOT),('protocol_files',OUT/'protocol-baseline')]:
        for a in baseline[group]:assert digest(base/a['path'])==a['sha256'],a['path']
    sources=read(OUT/f'OIBOK-RI05-Source-Appraisal-Register-v0.1-{DATE}.json')['sources']
    ids={x['source_id'] for x in sources};assert len(ids)==len(sources)==28
    claims=read(OUT/f'OIBOK-RI05-Claim-Ledger-v0.1-{DATE}.json')['claims']
    assert len({x['claim_id'] for x in claims})==len(claims)==12
    for x in claims:assert set(x['source_record_ids'])<=ids
    template=read(OUT/f'OIBOK-RI05-Human-AI-Comparison-Record-Template-v0.1-{DATE}.json')
    values=list(leaves(template['record']));assert len(values)==25 and all(x is None for x in values)
    execution=read(OUT/'audit/execution-summary.json');core=execution['core_queries']
    matrix=read(OUT/f'protocol-baseline/OIBOK-RI05-Search-Matrix-v0.1-{DATE}.json')
    fixed=matrix if isinstance(matrix,list) else matrix['queries']
    assert {x['query_id']:x['query'] for x in core}=={x['query_id']:x['query'] for x in fixed}
    assert len(core)==18 and sum(len(x['result_urls']) for x in core)==182
    assert sum(min(10,len(x['result_urls'])) for x in core)==170
    for a in core:assert a['within_first_ten_bound']==min(10,len(a['result_urls']))
    copies=[]
    for kind in ['Critical-Review','Human-AI-Comparison-Specification','Study-and-Integration-Plan']:
        name=f'OIBOK-RI05-{kind}-v0.1-{DATE}.md';p=OUT/name
        assert p.read_bytes()==(ROOT/f'content/research/ri05-review-{DATE}'/name).read_bytes()
        assert p.with_suffix('.pdf').is_file();copies.append(name)
    for stem,book in [('guide','Guide'),('working-companion','Working-Companion'),('silvergum-case-pack','Silvergum-Case-Pack')]:
        assert (ROOT/f'content/guide/{stem}-draft-0.7.10.md').read_bytes()==(ROOT/f'downloads/guide/OIBOK-{book}-Draft-0.7.10.md').read_bytes()
    assert (ROOT/'content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.4.md').read_bytes()==(ROOT/'downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.4.md').read_bytes()
    record_root=ROOT/'downloads/research';pairs=[('OPEN','0.6','0.7'),('TRACE','0.5','0.6'),('DIAG','0.4','0.5')];row_counts={};csv_files=0
    for name,oldv,newv in pairs:
        old=read(record_root/f'Project-OI-BOK-{name}-001-Complete-Register-v{oldv}.json');new=read(record_root/f'Project-OI-BOK-{name}-001-Complete-Register-v{newv}.json')
        for key,rows in old.items():
            if isinstance(rows,list) and rows and all(isinstance(x,dict) for x in rows):
                same_rows(rows,new[key]);row_counts[name+':'+key]=len(rows)
        for oldcsv in record_root.glob(f'Project-OI-BOK-{name}-001-*-v{oldv}.csv'):
            newcsv=oldcsv.with_name(oldcsv.name.replace(f'-v{oldv}.csv',f'-v{newv}.csv'))
            if not newcsv.exists():continue
            with oldcsv.open(newline='') as a,newcsv.open(newline='') as b:same_rows(list(csv.DictReader(a)),list(csv.DictReader(b)))
            csv_files+=1
    propbase=ROOT/'content/research/Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.5.md'
    propnew=propbase.with_name(propbase.name.replace('v0.5','v0.6'))
    rows=lambda s:re.findall(r'^\| OI-PROP-[A-Z]+-\d+ \|.*$',s,flags=re.M)
    assert len(rows(propbase.read_text()))==182 and rows(propbase.read_text())==rows(propnew.read_text())
    manifest=read(OUT/'MANIFEST-SHA256.json')['files']
    archive=OUT/f'OIBOK-RI05-Review-Package-v0.1-{DATE}.zip'
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert set(z.namelist())=={x['path'] for x in manifest}|{'MANIFEST-SHA256.json'}
        for a in manifest:
            p=OUT/a['path'];assert p.stat().st_size==a['bytes'] and digest(p)==a['sha256'],a['path']
            assert z.read(a['path'])==p.read_bytes(),a['path']
        assert z.read('MANIFEST-SHA256.json')==(OUT/'MANIFEST-SHA256.json').read_bytes()
    print(json.dumps({'status':'pass','baseline_documents':len(baseline['baseline_documents']),'frozen_protocol_files':len(baseline['protocol_files']),'source_records':28,'qualified_claims':12,'core_queries':18,'exposed_core_url_occurrences':182,'within_bound_url_occurrences':170,'blank_optional_field_groups':25,'matching_research_markdown_copies':len(copies),'matching_practitioner_markdown_copies':4,'preserved_register_row_sets':row_counts,'preserved_csv_files':csv_files,'preserved_original_proposition_rows':182,'package_manifest_entries_verified':len(manifest),'archive_bytes':archive.stat().st_size,'archive_sha256':digest(archive),'qualification':'Technical integrity only; independent human methodological review and field validation remain outstanding.'},indent=2))
if __name__=='__main__':main()
