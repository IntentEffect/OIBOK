"""Verify RI-08 preservation, evidence traceability, blank records and package bytes."""
from __future__ import annotations
import argparse,collections,csv,hashlib,json,re,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri08'
MUTABLE={'README.md','CHANGELOG.md','content/guide/index.md','content/knowledge/index.md','content/research/index.md','website/blog-posts.json','website/extra-pages.json','website/agents.mjs','website/build.mjs'}
NAVIGATION={p.relative_to(ROOT).as_posix() for p in (ROOT/'content/diagrams').glob('*.md')}|{'content/tools/index.md','content/model/index.md'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def csv_rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))
def scalar(v):return json.dumps(v,ensure_ascii=False) if isinstance(v,(dict,list)) else '' if v is None else str(v)
def verify(package=False):
    base=read(OUT/'OIBOK-RI08-Repository-Baseline-2026-12-31.json');unchanged=[];modified=[]
    for r in base['files']:
        p=ROOT/r['path'];assert p.is_file(),f'Missing baseline: {p}'
        if sha(p)==r['sha256']:unchanged.append(r['path'])
        else:
            assert r['path'] in MUTABLE|NAVIGATION,f'Unexpected baseline edit: {p}'
            if r['path'] in NAVIGATION:assert hashlib.sha256(p.read_text().replace('0.7.13','0.7.12').encode()).hexdigest()==r['sha256'],p
            if r['path']=='website/build.mjs':
                restored=p.read_text().replace("${escape(working.research_initiative)} update, ${escape(working.version.match(/\\d{1,2} [A-Za-z]+ \\d{4}/)?.[0] || 'date recorded in the publication record')}.",'${escape(working.research_initiative)} update, 28 December 2026.')
                assert hashlib.sha256(restored.encode()).hexdigest()==r['sha256'],'Build change exceeds dynamic publication-date fix'
            modified.append(r['path'])
    result={'initiative':'RI-08','date':'2026-12-31','baseline_commit':base['commit'],'baseline_files':len(base['files']),'baseline_files_unchanged':len(unchanged),'permitted_current_updates':modified}
    src=read(OUT/'OIBOK-RI08-Source-Appraisals-v0.1-2026-12-31.json')['sources'];claims=read(OUT/'OIBOK-RI08-Claim-Ledger-v0.1-2026-12-31.json')['claims']
    ids={s['source_id'] for s in src};cids={c['claim_id'] for c in claims}
    assert len(src)==len(ids)==27 and len(claims)==len(cids)==14
    assert collections.Counter(s['access_level'] for s in src)=={'selected_full_text_sections':25,'abstract_or_preview_only':2}
    used={s for c in claims for s in c['source_ids']};assert used<=ids and ids-used=={'RI08-F02','RI08-F06'}
    for label,rows in [('Source-Appraisals',src),('Claim-Ledger',claims)]:
        exp=csv_rows(OUT/f'OIBOK-RI08-{label}-v0.1-2026-12-31.csv');assert len(exp)==len(rows)
        for a,b in zip(rows,exp,strict=True):assert all(b[k]==scalar(v) for k,v in a.items()),label
    search=read(OUT/'OIBOK-RI08-Search-and-Access-Log-2026-12-31.json');assert search['total_exact_queries']==sum(search['exact_query_counts'].values())==56
    result['evidence']={'source_records':27,'body_sections':25,'limited_access':2,'qualified_claims':14,'background_only':['RI08-F02','RI08-F06'],'exact_queries':56,'csv_json_agree':True}
    sets={'TRACE':('0.8','0.9',{'integrated_stages':'Integrated-Stage-Register','chapters':'Chapter-Trace-Register','process_stages':'Process-Stage-Register','transitions':'Transition-Register','constructs':'Construct-Trace-Register','propositions':'Proposition-Trace-Matrix'}),'OPEN':('0.9','0.10',{'source_open_items':'Source-Open-Item-Register','integrated_open_questions':'Integrated-Open-Question-Register'}),'DIAG':('0.7','0.8',{'failure_modes':'Failure-Mode-Register','quality_dimensions':'Quality-Dimension-Register','indicator_groups':'Indicator-Group-Register','indicators':'Indicator-Register'})}
    nrows=nexports=0
    for comp,(old,new,tables) in sets.items():
        a=read(ROOT/f'downloads/research/Project-OI-BOK-{comp}-001-Complete-Register-v{old}.json');b=read(ROOT/f'downloads/research/Project-OI-BOK-{comp}-001-Complete-Register-v{new}.json')
        for key,name in tables.items():
            assert len(a[key])==len(b[key]);nrows+=len(a[key])
            for prior,current in zip(a[key],b[key],strict=True):assert all(current[k]==v for k,v in prior.items()),(comp,key)
            prior=csv_rows(ROOT/f'downloads/research/Project-OI-BOK-{comp}-001-{name}-v{old}.csv');current=csv_rows(ROOT/f'downloads/research/Project-OI-BOK-{comp}-001-{name}-v{new}.csv')
            assert len(prior)==len(current)==len(a[key])
            for x,y in zip(prior,current,strict=True):assert all(y[k]==v for k,v in x.items()),(comp,name)
            nexports+=1
    assert nrows==1559 and nexports==12
    trace=read(ROOT/'downloads/research/Project-OI-BOK-TRACE-001-Complete-Register-v0.9.json')
    qualified=[r for r in trace['propositions'] if r['ri08_claim_ids']];assert len(qualified)==16
    for r in qualified:
        chosen=r['ri08_claim_ids'].split('; ');assert set(chosen)<=cids
        assert set(r['ri08_source_records'].split('; '))=={s for c in claims if c['claim_id'] in chosen for s in c['source_ids']}
    opened=read(ROOT/'downloads/research/Project-OI-BOK-OPEN-001-Complete-Register-v0.10.json');assert sum(bool(r['ri08_claim_ids']) for r in opened['integrated_open_questions'])==10
    result['register_preservation']={'original_json_rows':nrows,'csv_exports':nexports,'prior_values_unchanged':True,'dated_proposition_qualifications':16,'open_question_dispositions':10}
    plan=read(OUT/'OIBOK-RI08-Integration-Plan-Data-2026-12-31.json');amend=read(OUT/'OIBOK-RI08-Editorial-Amendments-2026-12-31.json')['amendments'];assert len(amend)==18
    chapters=[]
    for c in plan['chapters']:
        oldpath=ROOT/f"content/knowledge/Project-OI-BOK-{c['stem']}-v{c['old']}.md";newpath=ROOT/f"content/knowledge/Project-OI-BOK-{c['stem']}-v{c['new']}.md"
        before=oldpath.read_text();after=newpath.read_text();restored=after
        for a in [a for a in amend if a['baseline_filename']==oldpath.name]:
            assert before.count(a['original'])==1 and after.count(a['replacement'])==1,a['amendment_id'];assert set(a['claim_ids'])<=cids
            restored=restored.replace(a['replacement'],a['original'],1)
        start=restored.index('## RI-08 working-edition record\n');end=restored.index('\n---\n\n',start)+len('\n---\n\n');restored=restored[:start]+restored[end:]
        for key in ['Version','Date','Status','Edition basis']:
            old=re.search(r'^\*\*'+key+r':\*\* .+$',before,re.M)
            if old:restored=re.sub(r'^\*\*'+key+r':\*\* .+$',lambda m:old.group(0),restored,count=1,flags=re.M)
        for match in re.findall(r'^## RI-\d+ working-edition record$',before,re.M):restored=restored.replace(match+' (preserved history)',match,1)
        restored=re.sub(r'^\| '+re.escape(c['new'])+r' \| 31 December 2026 \| RI-08:[^\n]+\n','',restored,flags=re.M)
        assert restored==before,f'Chapter contains edits outside declared amendments and edition metadata: {newpath}'
        prop=re.search(r'^## \d+\. (?:Project OI Propositions|Integrated Higher-Order Proposition Architecture).*?(?=^## |\Z)',before,re.M|re.S);assert prop and prop.group(0) in after
        chapters.append(newpath.name)
    result['chapter_preservation']={'chapters':chapters,'exact_amendments':18,'all_other_body_text_and_permanent_propositions_preserved':True}
    templates=[]
    for p in sorted(OUT.glob('*-Template-v0.1-2026-12-31.csv')):
        with p.open(newline='') as f:rows=list(csv.reader(f))
        d=read(p.with_suffix('.json'));assert len(rows)==1 and len(rows[0])==len(set(rows[0]));assert rows[0]==list(d)
        assert all(v is None or v==[] for v in d.values()),p
        templates.append({'filename':p.name,'fields':len(d),'observation_rows':0})
    assert len(templates)==3;result['blank_templates']=templates
    for name in ['Review','Capability-Evidence-Specification','Study-and-Integration-Plan','Research-Protocol']:
        p=OUT/f'OIBOK-RI08-{name}-v0.1-2026-12-31.md';assert p.read_bytes()==(ROOT/'content/research/ri08-review-2026-12-31'/p.name).read_bytes();assert p.with_suffix('.pdf').is_file()
    assert (OUT/'OIBOK-RI08-Capability-Evidence-Template-v0.1-2026-12-31.pdf').is_file()
    pages=read(ROOT/'website/extra-pages.json')+read(ROOT/'website/blog-posts.json');assert len(pages)==len({p['path'] for p in pages})
    for p in pages:assert (ROOT/p['source']).is_file(),p['source']
    routes={p['path']:p for p in pages};assert routes['/for-agents/']['component_version']=='0.3'
    for path in ['/guide/','/guide/read/','/guide/companion/','/guide/silvergum/']:assert routes[path]['component_version']=='0.7.13'
    for p in pages:
        if 'ri08' in p['source'] or p['path']=='/blog/the-work-hiding-behind-your-ai-inventory/':assert not re.search(r'Coursera|The AI Transformation Advisor|private-inputs|67%',(ROOT/p['source']).read_text()),p['source']
    result['routing']={'new_research_routes':sum(p['path'].startswith('/research/ri-08/') for p in pages),'registered_sources_exist':True,'unique_routes':True,'guide_edition':'0.7.13','agent_guide':'0.3'}
    if package:
        manifest=read(OUT/'OIBOK-RI08-Package-Manifest-2026-12-31.json');p=OUT/'OIBOK-RI08-Review-Package-v0.1-2026-12-31.zip'
        with zipfile.ZipFile(p) as z:
            assert set(z.namelist())=={r['path'] for r in manifest['files']}|{'MANIFEST-SHA256.json'}
            for r in manifest['files']:assert z.read(r['path'])==(OUT/r['path']).read_bytes() and hashlib.sha256(z.read(r['path'])).hexdigest()==r['sha256']
            assert z.read('MANIFEST-SHA256.json')==(OUT/'OIBOK-RI08-Package-Manifest-2026-12-31.json').read_bytes()
        result['package']={'entries':len(manifest['files'])+1,'sha256':sha(p)}
    result['status']='pass';return result
def main():
    p=argparse.ArgumentParser();p.add_argument('--package',action='store_true');p.add_argument('--write',action='store_true');a=p.parse_args();r=verify(a.package)
    if a.write:
        assert not a.package,'Do not rewrite a checked package member';(OUT/'OIBOK-RI08-Integrity-Checks-2026-12-31.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
if __name__=='__main__':main()
