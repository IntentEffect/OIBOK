"""Build additive RI-09 register editions and declared exact chapter amendments."""
from __future__ import annotations
import copy,csv,json,re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'downloads/research/ri09'
DATA=ROOT/'downloads/research'
RESEARCH=ROOT/'content/research'
KNOWLEDGE=ROOT/'content/knowledge'
DATE='2026-12-31'
DISPLAY='31 December 2026'
REVIEW='/research/ri-09/review/'
SPEC='/research/ri-09/specification/'
STUDY='/research/ri-09/study-design/'
TEMPLATE='/downloads/research/ri09/OIBOK-RI09-Decision-Artefact-Template-v0.1-2026-12-31.md'
EMPIRICAL='Open: independent human review, intended-user testing and prospective validation outstanding'
PLAN=json.loads((OUT/'OIBOK-RI09-Integration-Plan-Data-2026-12-31.json').read_text())
CLAIMS={c['claim_id']:c for c in json.loads((OUT/'OIBOK-RI09-Claim-Ledger-v0.1-2026-12-31.json').read_text())['claims']}

def dump(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def claimids(nums):return ['RI09-CL'+n for n in nums]
def sources(nums):return sorted({s for c in claimids(nums) for s in CLAIMS[c]['source_ids']})
def preserve(before,after):
    assert len(before)==len(after)
    for a,b in zip(before,after,strict=True):assert all(b[k]==v for k,v in a.items())
def export(prior,target,rows):
    with prior.open(newline='') as f:old=list(csv.DictReader(f));fields=list(old[0])
    extra=list(dict.fromkeys(k for r in rows for k in r if k not in fields))
    with target.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields+extra);writer.writeheader()
        for a,b in zip(old,rows,strict=True):
            row=dict(a);row.update({k:json.dumps(b[k],ensure_ascii=False) if isinstance(b[k],(dict,list)) else b[k] for k in extra if k in b});writer.writerow(row)
    with target.open(newline='') as f:preserve(old,list(csv.DictReader(f)))
def meta(data,old,new):
    data['metadata'].update(version=new,previous_component_version=old,date=DATE,publication_status='Working research edition - RI-09 update',ri09_review_route=REVIEW,ri09_specification_route=SPEC,ri09_study_route=STUDY,ri09_field_policy='Additive qualifications; every prior row field retained without evidence-grade change or empirical closure.')
def edition(path,old,new,addition,history):
    original=path.read_text();text=original.replace(f'**Version:** {old}',f'**Version:** {new}',1)
    text=re.sub(r'^\*\*Date:\*\* .+$','**Date:** '+DISPLAY+'  ',text,count=1,flags=re.M)
    text=re.sub(r'^\*\*Status:\*\* .+$','**Status:** Working research edition - RI-09 update  ',text,count=1,flags=re.M)
    text=re.sub(r'^\*\*Edition basis:\*\* .+$',f'**Edition basis:** Full version {old} with targeted RI-09 additions and qualifications  ',text,count=1,flags=re.M)
    text=re.sub(r'^(## RI-\d+ working-edition record)$',r'\1 (preserved history)',text,flags=re.M)
    block='## RI-09 working-edition record\n\n'+addition+'\n\nRead the [critical review]('+REVIEW+'), [source appraisals](/research/ri-09/sources/), [qualified claims](/research/ri-09/claims/), [candidate specification]('+SPEC+'), [proposed study]('+STUDY+') and [publication decisions](/research/ri-09/publication-record/). Independent human review and field validation remain outstanding.\n\n---\n\n'
    marker='\n---\n\n';assert marker in text;text=text.replace(marker,marker+block,1)
    rows=re.findall(r'^\| '+re.escape(old)+r' \|[^\n]+',text,re.M)
    if len(rows)==1:text=text.replace(rows[0],rows[0]+f'\n| {new} | {DISPLAY} | {history} |',1)
    target=path.with_name(path.name.replace('-v'+old,'-v'+new));assert target!=path
    return original,text,target
def tables(component,old,new,data,prior,sets):
    for key,name in sets.items():
        preserve(prior[key],data[key]);export(DATA/f'Project-OI-BOK-{component}-001-{name}-v{old}.csv',DATA/f'Project-OI-BOK-{component}-001-{name}-v{new}.csv',data[key])
    dump(DATA/f'Project-OI-BOK-{component}-001-Complete-Register-v{new}.json',data)
def note_fields(note,nums,kind='editorial_qualification'):
    return {f'ri09_{kind}':note,'ri09_claim_ids':'; '.join(claimids(nums)),'ri09_source_records':'; '.join(sources(nums)),'ri09_qualification_date':DATE,'ri09_review_route':REVIEW,'ri09_empirical_status':EMPIRICAL}

def build_registers():
    notes=PLAN['proposition_notes'];prior=json.loads((DATA/'Project-OI-BOK-TRACE-001-Complete-Register-v0.9.json').read_text());trace=copy.deepcopy(prior);meta(trace,'0.9','0.10')
    assert set(notes)<={r['proposition_id'] for r in trace['propositions']}
    fields=list(note_fields('',[]))
    for row in trace['propositions']:
        row.update({k:'' for k in fields})
        if row['proposition_id'] in notes:row.update(note_fields(*notes[row['proposition_id']]))
    trace['metadata']['ri09_qualified_propositions']=list(notes)
    tables('TRACE','0.9','0.10',trace,prior,{'integrated_stages':'Integrated-Stage-Register','chapters':'Chapter-Trace-Register','process_stages':'Process-Stage-Register','transitions':'Transition-Register','constructs':'Construct-Trace-Register','propositions':'Proposition-Trace-Matrix'})
    addition=f'This full v0.10 working edition adds {len(notes)} dated artefact/decision qualifications. Original statements, identifiers, grades and all prior row values remain intact.\n\n'+PLAN['proposition_interpretation_note']+'\n\n### Supplementary RI-09 proposition qualifications\n\n'
    for pid,(note,nums) in notes.items():addition+=f'**{pid}.** {note}\n\nTrace: {", ".join(claimids(nums))}; sources {", ".join(sources(nums))}. Empirical status remains open.\n\n'
    addition+='Current [TRACE JSON](/downloads/research/Project-OI-BOK-TRACE-001-Complete-Register-v0.10.json) and [proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.10.csv) carry matching annotations.'
    for component,title in [('PROP','Consolidated-Proposition-and-Evidence-Register'),('TRACE','Cross-Chapter-Traceability-Matrix')]:
        original,text,target=edition(RESEARCH/f'Project-OI-BOK-{component}-001-{title}-v0.9.md','0.9','0.10',addition,'RI-09: eight dated artefact/decision qualifications; original wording and grades retained.')
        if component=='TRACE':
            a,b=text.index('## 15. Machine-Readable Artefacts'),text.index('## 16. Historical First-Release Workflow');text=text[:a]+text[a:b].replace('-v0.9.','-v0.10.')+text[b:]
        rows=lambda s:re.findall(r'^\| OI-PROP-[A-Z]+-\d+ \|.*$',s,re.M)
        assert rows(original)==rows(text);target.write_text(text)

    prior=json.loads((DATA/'Project-OI-BOK-OPEN-001-Complete-Register-v0.10.json').read_text());opened=copy.deepcopy(prior);meta(opened,'0.10','0.11')
    notes=PLAN['open_question_notes'];fields=['ri09_working_disposition','ri09_remaining_question','ri09_claim_ids','ri09_source_records','ri09_disposition_date','ri09_empirical_status']
    for row in opened['integrated_open_questions']:
        row.update({k:'' for k in fields});suffix=row['integrated_question_id'].rsplit('-',1)[-1]
        if suffix in notes:
            note,remaining,nums=notes[suffix];row.update(dict(zip(fields,[note,remaining,'; '.join(claimids(nums)),'; '.join(sources(nums)),DATE,EMPIRICAL],strict=True)))
    tables('OPEN','0.10','0.11',opened,prior,{'source_open_items':'Source-Open-Item-Register','integrated_open_questions':'Integrated-Open-Question-Register'})
    addition=f'This full v0.11 working edition adds {len(notes)} dated documentary dispositions while retaining all 173 source open items, 28 integrated questions and previous minimum-evidence requirements. Empirical questions remain open.\n\n'
    for suffix,(note,remaining,nums) in notes.items():addition+=f'**OI-OPEN-IQ-{suffix}.** {note}\n\n**Still required:** {remaining}\n\nTrace: {", ".join(claimids(nums))}.\n\n'
    addition+='Current [complete JSON](/downloads/research/Project-OI-BOK-OPEN-001-Complete-Register-v0.11.json) and [integrated questions CSV](/downloads/research/Project-OI-BOK-OPEN-001-Integrated-Open-Question-Register-v0.11.csv).'
    _,text,target=edition(RESEARCH/'Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.10.md','0.10','0.11',addition,'RI-09: eight dated documentary dispositions; no empirical closure.')
    a,b=text.index('## 18. Machine-Readable Artefacts'),text.index('## 19. Historical First-Release Workflow');target.write_text(text[:a]+text[a:b].replace('-v0.10.','-v0.11.')+text[b:])

    prior=json.loads((DATA/'Project-OI-BOK-DIAG-001-Complete-Register-v0.8.json').read_text());diag=copy.deepcopy(prior);meta(diag,'0.8','0.9');notes=PLAN['indicator_notes']
    assert set(notes)<={r['id'] for r in diag['indicators']}
    fields=['ri09_optional_review_record','ri09_review_guidance','ri09_claim_ids','ri09_source_records','ri09_guidance_date','ri09_assessment_status']
    for row in diag['indicators']:
        row.update({k:'' for k in fields})
        if row['id'] in notes:
            note,nums=notes[row['id']];row.update(dict(zip(fields,[TEMPLATE,note,'; '.join(claimids(nums)),'; '.join(sources(nums)),DATE,'Optional unvalidated guidance; no observation, score or evidence-grade change supplied'],strict=True)))
    diag['ri09_optional_review_record']={'template_route':TEMPLATE,'specification_route':SPEC,'status':'Blank optional candidate; reuse existing case and Outcome and Learning Record identifiers'}
    diag['metadata']['ri09_annotated_indicators']=list(notes)
    tables('DIAG','0.8','0.9',diag,prior,{'failure_modes':'Failure-Mode-Register','quality_dimensions':'Quality-Dimension-Register','indicator_groups':'Indicator-Group-Register','indicators':'Indicator-Register'})
    addition=f'This full v0.9 working edition adds optional guidance to {len(notes)} selected existing indicators. All 437 failure modes, 205 quality IDs, 97 indicator groups and 253 semantic indicators preserve their previous fields and evidence roles. Unselected RI-09 fields are blank.\n\n'
    for iid,(note,nums) in notes.items():addition+=f'**{iid}.** {note} Trace: {", ".join(claimids(nums))}.\n\n'
    addition+='The [blank record]('+TEMPLATE+') is optional and unvalidated. A blank means unfilled, not failure or success. Current [DIAG JSON](/downloads/research/Project-OI-BOK-DIAG-001-Complete-Register-v0.9.json) retains all prior inventories.'
    _,text,target=edition(RESEARCH/'Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.8.md','0.8','0.9',addition,'RI-09: optional guidance for eight existing indicators; no new measurement scale.')
    a,b=text.index('## 20. Machine-Readable Register Fields'),text.index('## 21. Historical First-Release Workflow');target.write_text(text[:a]+text[a:b].replace('-v0.8.','-v0.9.')+text[b:])
    return {'proposition_qualifications':len(PLAN['proposition_notes']),'open_question_dispositions':len(PLAN['open_question_notes']),'selected_indicator_guidance':len(PLAN['indicator_notes'])}

def main():
    result={'initiative':'RI-09','date':DATE,'registers':build_registers(),'chapters':[]}
    for c in PLAN['chapters']:
        _,text,target=edition(KNOWLEDGE/f"Project-OI-BOK-{c['stem']}-v{c['old']}.md",c['old'],c['new'],c['addition'],'RI-09: decision artefacts, criteria and acceptance qualifications; original propositions retained.')
        target.write_text(text);result['chapters'].append({'source':str(target.relative_to(ROOT)),'prior_version':c['old'],'version':c['new']})
    amendments=json.loads((OUT/'OIBOK-RI09-Editorial-Amendments-2026-12-31.json').read_text())['amendments']
    for item in amendments:
        stem=item['baseline_filename'].rsplit('-v',1)[0];matches=[x for x in result['chapters'] if Path(x['source']).name.startswith(stem+'-v')];assert len(matches)==1
        target=ROOT/matches[0]['source'];text=target.read_text();assert text.count(item['original'])==1,item['amendment_id'];target.write_text(text.replace(item['original'],item['replacement'],1))
    result['accepted_exact_amendments']=[a['amendment_id'] for a in amendments]
    dump(OUT/'OIBOK-RI09-Integration-Build-Record-2026-12-31.json',result);print(json.dumps(result,indent=2))
if __name__=='__main__':main()
