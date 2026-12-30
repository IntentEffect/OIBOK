"""Build RI-08 working editions with additive register annotations and exact amendments."""
from __future__ import annotations
import copy,csv,json,re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri08'
DATA=ROOT/'downloads/research'
RESEARCH=ROOT/'content/research'
KNOWLEDGE=ROOT/'content/knowledge'
DATE='2026-12-31'
DISPLAY='31 December 2026'
REVIEW='/research/ri-08/review/'
SPEC='/research/ri-08/specification/'
STUDY='/research/ri-08/study-design/'
TEMPLATE='/downloads/research/ri08/OIBOK-RI08-Capability-Evidence-Template-v0.1-2026-12-31.md'
EMPIRICAL='Open: independent human review, intended-user testing and prospective validation outstanding'
PLAN=json.loads((OUT/'OIBOK-RI08-Integration-Plan-Data-2026-12-31.json').read_text())
CLAIMS={c['claim_id']:c for c in json.loads((OUT/'OIBOK-RI08-Claim-Ledger-v0.1-2026-12-31.json').read_text())['claims']}

def dump(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def claimids(nums):return ['RI08-CL'+n for n in nums]
def sources(nums):return sorted({s for c in claimids(nums) for s in CLAIMS[c]['source_ids']})
def preserve(before,after):
    assert len(before)==len(after)
    for a,b in zip(before,after,strict=True):assert all(b[k]==v for k,v in a.items())
def export(prior,target,rows):
    with prior.open(newline='') as f:old=list(csv.DictReader(f));fields=list(old[0])
    extra=list(dict.fromkeys(k for r in rows for k in r if k not in fields))
    with target.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields+extra);w.writeheader()
        for a,b in zip(old,rows,strict=True):
            row=dict(a);row.update({k:json.dumps(b[k],ensure_ascii=False) if isinstance(b[k],(dict,list)) else b[k] for k in extra if k in b});w.writerow(row)
    with target.open(newline='') as f:preserve(old,list(csv.DictReader(f)))
def meta(data,old,new):
    data['metadata'].update(version=new,previous_component_version=old,date=DATE,publication_status='Working research edition - RI-08 update',ri08_review_route=REVIEW,ri08_specification_route=SPEC,ri08_study_route=STUDY,ri08_field_policy='Additive qualifications; every prior row field retained without evidence-grade change or empirical closure.')
def edition(path,old,new,addition,history):
    original=path.read_text();text=original.replace(f'**Version:** {old}',f'**Version:** {new}',1)
    text=re.sub(r'^\*\*Date:\*\* .+$','**Date:** '+DISPLAY+'  ',text,count=1,flags=re.M)
    text=re.sub(r'^\*\*Status:\*\* .+$','**Status:** Working research edition - RI-08 update  ',text,count=1,flags=re.M)
    text=re.sub(r'^\*\*Edition basis:\*\* .+$',f'**Edition basis:** Full version {old} chapter with targeted RI-08 additions and qualifications  ',text,count=1,flags=re.M)
    text=re.sub(r'^(## RI-\d+ working-edition record)$',r'\1 (preserved history)',text,flags=re.M)
    block='## RI-08 working-edition record\n\n'+addition+'\n\nRead the [critical review]('+REVIEW+'), [source appraisals](/research/ri-08/sources/), [qualified claims](/research/ri-08/claims/), [candidate specification]('+SPEC+'), [proposed study]('+STUDY+') and [publication decisions](/research/ri-08/publication-record/). Independent human review and field validation remain outstanding.\n\n---\n\n'
    marker='\n---\n\n';assert marker in text;text=text.replace(marker,marker+block,1)
    rows=re.findall(r'^\| '+re.escape(old)+r' \|[^\n]+',text,re.M)
    if len(rows)==1:text=text.replace(rows[0],rows[0]+f'\n| {new} | {DISPLAY} | {history} |',1)
    target=path.with_name(path.name.replace('-v'+old,'-v'+new));assert target!=path
    return original,text,target
def tables(component,old,new,data,prior,sets):
    for key,name in sets.items():
        preserve(prior[key],data[key]);export(DATA/f'Project-OI-BOK-{component}-001-{name}-v{old}.csv',DATA/f'Project-OI-BOK-{component}-001-{name}-v{new}.csv',data[key])
    dump(DATA/f'Project-OI-BOK-{component}-001-Complete-Register-v{new}.json',data)

def build_registers():
    notes=PLAN['proposition_notes']
    prior=json.loads((DATA/'Project-OI-BOK-TRACE-001-Complete-Register-v0.8.json').read_text());trace=copy.deepcopy(prior);meta(trace,'0.8','0.9')
    assert set(notes)<={r['proposition_id'] for r in trace['propositions']}
    fields=['ri08_editorial_qualification','ri08_claim_ids','ri08_source_records','ri08_qualification_date','ri08_review_route','ri08_empirical_status']
    for row in trace['propositions']:
        row.update({k:'' for k in fields})
        if row['proposition_id'] in notes:
            note,nums=notes[row['proposition_id']];row.update(dict(zip(fields,[note,'; '.join(claimids(nums)),'; '.join(sources(nums)),DATE,REVIEW,EMPIRICAL],strict=True)))
    trace['metadata']['ri08_qualified_propositions']=list(notes)
    tables('TRACE','0.8','0.9',trace,prior,{'integrated_stages':'Integrated-Stage-Register','chapters':'Chapter-Trace-Register','process_stages':'Process-Stage-Register','transitions':'Transition-Register','constructs':'Construct-Trace-Register','propositions':'Proposition-Trace-Matrix'})
    addition=f'This full v0.9 working edition adds {len(notes)} dated capability-evidence qualifications. All prior row values, permanent statements, identifiers and evidence grades remain intact.\n\n### Supplementary RI-08 proposition qualifications\n\n'
    for pid,(note,nums) in notes.items():addition+=f'**{pid}.** {note}\n\nTrace: {", ".join(claimids(nums))}; sources {", ".join(sources(nums))}. Empirical status remains open.\n\n'
    addition+='Current [TRACE JSON](/downloads/research/Project-OI-BOK-TRACE-001-Complete-Register-v0.9.json) and [proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.9.csv) carry matching annotations.'
    for component,title in [('PROP','Consolidated-Proposition-and-Evidence-Register'),('TRACE','Cross-Chapter-Traceability-Matrix')]:
        component_addition=addition
        if component=='PROP':
            component_addition=addition.replace('\n\n### Supplementary RI-08 proposition qualifications', '\n\n'+PLAN['proposition_interpretation_note']+'\n\n### Supplementary RI-08 proposition qualifications',1)
        original,text,target=edition(RESEARCH/f'Project-OI-BOK-{component}-001-{title}-v0.8.md','0.8','0.9',component_addition,'RI-08: sixteen dated capability-evidence qualifications; original wording and grades retained.')
        if component=='TRACE':
            a,b=text.index('## 15. Machine-Readable Artefacts'),text.index('## 16. Historical First-Release Workflow');text=text[:a]+text[a:b].replace('-v0.8.','-v0.9.')+text[b:]
        rows=lambda s:re.findall(r'^\| OI-PROP-[A-Z]+-\d+ \|.*$',s,re.M)
        assert rows(original)==rows(text);target.write_text(text)

    prior=json.loads((DATA/'Project-OI-BOK-OPEN-001-Complete-Register-v0.9.json').read_text());opened=copy.deepcopy(prior);meta(opened,'0.9','0.10')
    notes=PLAN['open_question_notes'];fields=['ri08_working_disposition','ri08_remaining_question','ri08_claim_ids','ri08_source_records','ri08_disposition_date','ri08_empirical_status']
    for row in opened['integrated_open_questions']:
        row.update({k:'' for k in fields});suffix=row['integrated_question_id'].rsplit('-',1)[-1]
        if suffix in notes:
            note,remaining,nums=notes[suffix];row.update(dict(zip(fields,[note,remaining,'; '.join(claimids(nums)),'; '.join(sources(nums)),DATE,EMPIRICAL],strict=True)))
    tables('OPEN','0.9','0.10',opened,prior,{'source_open_items':'Source-Open-Item-Register','integrated_open_questions':'Integrated-Open-Question-Register'})
    addition=f'This full v0.10 working edition adds {len(notes)} dated dispositions, preserving all 173 source open items, 28 integrated questions and prior minimum-evidence requirements. All empirical questions remain open.\n\n'
    for suffix,(note,remaining,nums) in notes.items():addition+=f'**OI-OPEN-IQ-{suffix}.** {note}\n\n**Still required:** {remaining}\n\nTrace: {", ".join(claimids(nums))}.\n\n'
    addition+='Current inventories: [complete JSON](/downloads/research/Project-OI-BOK-OPEN-001-Complete-Register-v0.10.json) and [integrated questions CSV](/downloads/research/Project-OI-BOK-OPEN-001-Integrated-Open-Question-Register-v0.10.csv).'
    _,text,target=edition(RESEARCH/'Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.9.md','0.9','0.10',addition,'RI-08: ten dated dispositions; no empirical closure.')
    a,b=text.index('## 18. Machine-Readable Artefacts'),text.index('## 19. Historical First-Release Workflow');target.write_text(text[:a]+text[a:b].replace('-v0.9.','-v0.10.')+text[b:])

    prior=json.loads((DATA/'Project-OI-BOK-DIAG-001-Complete-Register-v0.7.json').read_text());diag=copy.deepcopy(prior);meta(diag,'0.7','0.8');roles=PLAN['evidence_role_guidance']
    for row in diag['indicators']:row.update(ri08_optional_review_record=TEMPLATE,ri08_review_guidance=roles[row['evidence_role']],ri08_guidance_date=DATE,ri08_assessment_status='Optional candidate guidance; no observation, score, grade change or measured capability supplied')
    diag['ri08_evidence_role_guidance']=roles;diag['ri08_optional_review_record']={'template_route':TEMPLATE,'specification_route':SPEC,'status':'Blank candidate aid; select relevant fields and reuse case and Outcome and Learning Record 0.4 identifiers'}
    tables('DIAG','0.7','0.8',diag,prior,{'failure_modes':'Failure-Mode-Register','quality_dimensions':'Quality-Dimension-Register','indicator_groups':'Indicator-Group-Register','indicators':'Indicator-Register'})
    addition='This full v0.8 working edition adds optional capability-evidence guidance for eight existing evidence roles. All 437 failure modes, 205 quality IDs, 97 indicator groups and 253 semantic indicators preserve their original and earlier supplementary fields.\n\n| Existing evidence role | Optional capability observation |\n| --- | --- |\n'
    for role,note in roles.items():addition+=f'| {role} | {note} |\n'
    addition+='\nThe [blank candidate record]('+TEMPLATE+') is optional. Blank means unspecified, not inability, zero or a passed check. RI08-CL13 and RI08-CL14 identify its design and evaluation status. Current [DIAG JSON](/downloads/research/Project-OI-BOK-DIAG-001-Complete-Register-v0.8.json) retains earlier records.'
    _,text,target=edition(RESEARCH/'Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.7.md','0.7','0.8',addition,'RI-08: optional capability-evidence guidance; original inventories retained.')
    a,b=text.index('## 20. Machine-Readable Register Fields'),text.index('## 21. Historical First-Release Workflow');target.write_text(text[:a]+text[a:b].replace('-v0.7.','-v0.8.')+text[b:])
    return {'proposition_qualifications':len(PLAN['proposition_notes']),'open_question_dispositions':len(PLAN['open_question_notes']),'evidence_roles':len(roles)}

def main():
    result={'date':DATE,'registers':build_registers(),'chapters':[]}
    for c in PLAN['chapters']:
        _,text,target=edition(KNOWLEDGE/f"Project-OI-BOK-{c['stem']}-v{c['old']}.md",c['old'],c['new'],c['addition'],'RI-08: capability evidence, bounded inventory and remedy qualifications; original propositions retained.')
        target.write_text(text);result['chapters'].append({'source':str(target.relative_to(ROOT)),'prior_version':c['old'],'version':c['new']})
    amendments=json.loads((OUT/'OIBOK-RI08-Editorial-Amendments-2026-12-31.json').read_text())['amendments']
    for item in amendments:
        stem=item['baseline_filename'].rsplit('-v',1)[0]
        matches=[x for x in result['chapters'] if Path(x['source']).name.startswith(stem+'-v')];assert len(matches)==1
        target=ROOT/matches[0]['source'];text=target.read_text();assert text.count(item['original'])==1,item['amendment_id'];target.write_text(text.replace(item['original'],item['replacement'],1))
    result['accepted_exact_amendments']=[a['amendment_id'] for a in amendments]
    dump(OUT/'OIBOK-RI08-Integration-Build-Record-2026-12-31.json',result);print(json.dumps(result,indent=2))
if __name__=='__main__':main()
