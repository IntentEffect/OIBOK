"""Create additive RI-07 working editions from preserved RI-06 baselines.

Run from the repository root. Source appraisal/claim JSON is the authority for
local RI-07 evidence links. Earlier files and original row values stay intact.
"""
from __future__ import annotations
import copy
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "content/research"
KNOWLEDGE = ROOT / "content/knowledge"
DOWNLOADS = ROOT / "downloads/research"
PACKAGE = DOWNLOADS / "ri07"
DATE = "2026-12-31"
DISPLAY_DATE = "31 December 2026"
REVIEW = "/research/ri-07/review/"
SOURCES = "/research/ri-07/sources/"
SPEC = "/research/ri-07/specification/"
STUDY = "/research/ri-07/study-design/"
RECORD = "/research/ri-07/publication-record/"
TEMPLATE = "/downloads/research/ri07/OIBOK-RI07-Sensemaking-Review-Template-v0.1-2026-12-31.md"
EMPIRICAL = "Open: independent human review, intended-user testing and field validation outstanding"
CLAIMS = {r["claim_id"]: r for r in json.loads((PACKAGE / "OIBOK-RI07-Claim-Ledger-v0.1-2026-12-31.json").read_text())["claims"]}

PROP_NOTES = {
    "OI-PROP-SEN-003": ("Attention depends on accessible evidence, roles and opportunities to raise an issue. Participation volume alone does not establish that consequential information entered the account.", ["05"]),
    "OI-PROP-SEN-005": ("Retain a credible alternative when it can change an action. The evidence supplies counterexamples to treating consensus as correctness; it does not establish a universal benefit from more dissent or a fixed number of alternatives.", ["04", "13"]),
    "OI-PROP-SEN-008": ("AI-supported exploration and comparison are task outcomes. Check consequential claims against their sources and examine omitted or convergent frames; more generated alternatives and fluent summaries do not establish better understanding.", ["08", "11", "12"]),
    "OI-PROP-CTX-001": ("Meaning can change through action and situated work. Separate the source observation, the participant's account and the analyst's later reconstruction, preserving the time and purpose relevant to the judgement.", ["02", "06"]),
    "OI-PROP-CTX-007": ("A written interpretation is a partial observation of understanding. Routine and embodied competence can require work observation, walkthroughs or access to expertise; form completion is not a measure of the whole activity.", ["02", "07"]),
    "OI-PROP-CTX-009": ("Understanding, agreement and permission are separate. An interpretation review may inform the authorised decision but supplies no delegation, override right or approval through its existence.", ["13"]),
    "OI-PROP-CTX-010": ("Keep factual adequacy, confidence, agreement and consequences separate. An accepted account can remain mistaken; explanations and review prompts require evaluation rather than being assumed to prevent inappropriate reliance.", ["04", "09"]),
    "OI-PROP-CTX-013": ("Check compatibility in the dependency that matters: what each participant expects next, which exception changes the action and what the recipient needs. Identical language is neither necessary nor sufficient for this compatibility.", ["03"]),
    "OI-PROP-COO-004": ("Differentiated expertise and related contributions can support collective action. Do not equate the collective with an average agreement rating or require everyone to know the same things.", ["03", "07"]),
    "OI-PROP-COO-010": ("Concrete work context can help participants interpret a shared object. Preserve consequential local distinctions and test the next action rather than infer common understanding from shared vocabulary.", ["03", "06"]),
    "OI-PROP-COO-012": ("Similarity and expert-referenced accuracy require distinct observations. Relevant field associations do not establish that similarity causes performance or that an assumed interaction between accuracy and similarity is supported.", ["04", "07"]),
    "OI-PROP-COO-017": ("AI benefits in specific tasks do not establish replacement of organisational coordination or durable capability. Compare feasible arrangements and keep performance against humans distinct from performance against the best feasible component.", ["10"]),
}

OPEN_NOTES = {
    "001": ("Established sensemaking, interpretation-system and knowing-organisation accounts already connect understanding with action. RI-07 narrows claims about OIBOK's distinctiveness.", "Compare incremental information and practical value with credible established approaches, including burden.", ["01", "14"]),
    "005": ("Individual recognition, collective compatibility, coordinated action and persistent organisational capability are distinct units and claims.", "Specify allocation, observation and analysis units and justify any aggregation across participants, teams or time.", ["03", "07", "14"]),
    "007": ("Sensemaking can be recursive and partly embodied; the order of a review form does not establish temporal process order.", "Observe decision-time accounts, action, new evidence and revision prospectively; separate later reconstruction.", ["02", "14"]),
    "011": ("The optional interpretation review records selected explicit evidence. It is not a validated operationalisation of all organisational understanding.", "Test understandability, access, independent references and incremental usefulness; include work observation where appropriate.", ["07", "13"]),
    "013": ("Agreement, confidence, factual adequacy, compatible action and outcomes require separate evidence. No total sensemaking score is supplied.", "Pretest assessor interpretation, missingness, reliability and criterion independence without treating document completeness as performance.", ["04", "07"]),
    "014": ("Observed benefits could reflect source access, time, facilitation, expertise or resources rather than an OIBOK-specific mechanism.", "Use a credible active comparator with comparable evidence, support and allotted time; record actual effort and later outcomes.", ["10", "14"]),
    "016": ("Participation opportunities and attention structures affect which accounts can be heard. Silence and nominal attendance do not establish acceptance or representation.", "Document unavailable perspectives and challenge routes, then observe consequential contributions and their costs without prescribing universal participation.", ["05", "06"]),
    "019": ("Explicit accounts capture selected aspects of situated understanding. A fluent document may omit competent practical action or conceal a work mismatch.", "Combine relevant records with bounded walkthroughs and observations; test whether the aid misses tacit dependencies.", ["02", "06", "13"]),
    "020": ("A later coherent narrative should not replace the account and evidence that informed action at the time.", "Retain versions, availability times, source changes, alternative accounts and unresolved reference judgements.", ["02", "04", "13"]),
    "028": ("RI-07 adds a candidate practical review and staged study design; no participant observations or empirical validation are supplied.", "Obtain independent review, pretest proportionately, then conduct feasible comparisons and later checks with adverse outcomes and burden visible.", ["13", "14"]),
}

ROLES = {
    "DCE": "Observe interpretation and correction in a bounded case; keep a participant's account distinct from demonstrated work and later reconstruction.",
    "PCE": "Record how evidence, alternatives and challenge actually entered the inquiry. A documented procedure is not its enactment.",
    "TCE": "Check recipient expectations, required inputs, exceptions and acceptance. Repeated language does not establish compatible next actions.",
    "ENC": "Record source access, expertise, time and facilitation as conditions; do not attribute their effects automatically to the review aid.",
    "GVE": "Record actual authority and the route to challenge an account. Consensus and AI-generated interpretation do not confer permission.",
    "OCE": "Assess decision-time adequacy and subsequent consequences separately with independent criteria and full effort, delay and recipient burden.",
    "RSE": "Retain contrary evidence, excluded perspectives, false confidence, stale explanations and inappropriate reliance; do not score dissent itself as a benefit.",
    "LAE": "Observe warranted revision and its use in later work. A changed explanation or completed retrospective record does not establish learning or persistence.",
}

def claim_ids(nums):
    return ["RI07-CL" + n for n in nums]

def source_ids(nums):
    return sorted({s for n in claim_ids(nums) for s in CLAIMS[n]["source_ids"]})

def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")

def preserve_rows(before, after):
    assert len(before) == len(after)
    for old, new in zip(before, after, strict=True):
        for key, value in old.items():
            assert new[key] == value, key

def csv_export(prior, target, rows):
    with prior.open(newline="") as f:
        old = list(csv.DictReader(f)); old_fields = list(old[0]) if old else []
    fields = old_fields + [k for row in rows for k in row if k not in old_fields]
    fields = list(dict.fromkeys(fields))
    with target.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for index, row in enumerate(rows):
            out = dict(old[index])
            out.update({k: (json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v) for k, v in row.items() if k not in old_fields})
            w.writerow(out)
    with target.open(newline="") as f:
        after = list(csv.DictReader(f))
    for a, b in zip(old, after, strict=True):
        assert all(b[k] == v for k, v in a.items())

def metadata(data, old, new):
    data["metadata"].update({"version": new, "previous_component_version": old, "date": DATE, "publication_status": "Working research edition - RI-07 update", "ri07_review_route": REVIEW, "ri07_specification_route": SPEC, "ri07_study_route": STUDY, "ri07_field_policy": "Additive qualification only; every prior row field retained, no evidence-grade change or empirical closure."})

def new_edition(path, old, new, addition, history):
    original = path.read_text()
    text = original.replace(f"**Version:** {old}", f"**Version:** {new}", 1)
    text = re.sub(r"^\*\*Date:\*\* .+$", "**Date:** " + DISPLAY_DATE + "  ", text, count=1, flags=re.M)
    text = re.sub(r"^\*\*Status:\*\* .+$", "**Status:** Working research edition - RI-07 update  ", text, count=1, flags=re.M)
    text = text.replace("## RI-06 working-edition record", "## RI-06 working-edition record (preserved history)", 1)
    block = f"## RI-07 working-edition record\n\n{addition}\n\nRead the [critical review]({REVIEW}), [source appraisals]({SOURCES}), [candidate specification]({SPEC}), [proposed study]({STUDY}) and [publication decisions]({RECORD}). Independent human review and field validation remain outstanding.\n\n---\n\n"
    marker = "\n---\n\n"
    assert marker in text, path
    text = text.replace(marker, marker + block, 1)
    hist = re.findall(r"^\| " + re.escape(old) + r" \|[^\n]+", text, re.M)
    if len(hist) == 1:
        text = text.replace(hist[0], hist[0] + f"\n| {new} | {DISPLAY_DATE} | {history} |", 1)
    target = path.with_name(path.name.replace("-v" + old, "-v" + new))
    assert target != path
    return original, text, target

def build_registers():
    prior = json.loads((DOWNLOADS / "Project-OI-BOK-TRACE-001-Complete-Register-v0.7.json").read_text())
    trace = copy.deepcopy(prior); metadata(trace, "0.7", "0.8")
    fields = ["ri07_editorial_qualification", "ri07_claim_ids", "ri07_source_records", "ri07_qualification_date", "ri07_review_route", "ri07_empirical_status"]
    for row in trace["propositions"]:
        row.update({k: "" for k in fields})
        if row["proposition_id"] in PROP_NOTES:
            note, nums = PROP_NOTES[row["proposition_id"]]
            row.update(dict(zip(fields, [note, "; ".join(claim_ids(nums)), "; ".join(source_ids(nums)), DATE, REVIEW, EMPIRICAL], strict=True)))
    trace["metadata"]["ri07_qualified_propositions"] = list(PROP_NOTES)
    sets = {"integrated_stages":"Integrated-Stage-Register", "chapters":"Chapter-Trace-Register", "process_stages":"Process-Stage-Register", "transitions":"Transition-Register", "constructs":"Construct-Trace-Register", "propositions":"Proposition-Trace-Matrix"}
    for key, name in sets.items():
        preserve_rows(prior[key], trace[key]); csv_export(DOWNLOADS/f"Project-OI-BOK-TRACE-001-{name}-v0.7.csv", DOWNLOADS/f"Project-OI-BOK-TRACE-001-{name}-v0.8.csv", trace[key])
    write_json(DOWNLOADS/"Project-OI-BOK-TRACE-001-Complete-Register-v0.8.json", trace)
    notes = "### Supplementary RI-07 proposition qualifications\n\nTwelve annotations supplement existing statements and all prior qualifications. They do not revise original proposition wording, evidence grades, confidence, status or identifiers.\n\n"
    for pid, (note, nums) in PROP_NOTES.items():
        notes += f"**{pid}.** {note}\n\nTrace: {', '.join(claim_ids(nums))}; sources {', '.join(source_ids(nums))}. Empirical status remains open.\n\n"
    for component, title in [("PROP", "Consolidated-Proposition-and-Evidence-Register"), ("TRACE", "Cross-Chapter-Traceability-Matrix")]:
        p = RESEARCH/f"Project-OI-BOK-{component}-001-{title}-v0.7.md"
        old, text, target = new_edition(p, "0.7", "0.8", "This full v0.8 working edition adds twelve dated sensemaking qualifications. All 182 proposition traces, 87 historical evidence anchors, 47 core constructs and previous row values remain preserved. Sensemaking already appears in the baseline; RI-07 consolidates and qualifies its treatment.\n\n" + notes + "Current [TRACE JSON](/downloads/research/Project-OI-BOK-TRACE-001-Complete-Register-v0.8.json) and [proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.8.csv) carry matching source/claim links.", "RI-07: twelve additive sensemaking qualifications; original wording and grades retained.")
        if component == "TRACE":
            a, b = text.index("## 15. Machine-Readable Artefacts"), text.index("## 16. Historical First-Release Workflow")
            text = text[:a] + text[a:b].replace("-v0.7.", "-v0.8.") + text[b:]
        prop_rows = lambda s: re.findall(r"^\| OI-PROP-[A-Z]+-\d+ \|.*$", s, re.M)
        assert prop_rows(old) == prop_rows(text)
        target.write_text(text)

    prior = json.loads((DOWNLOADS/"Project-OI-BOK-OPEN-001-Complete-Register-v0.8.json").read_text())
    opened = copy.deepcopy(prior); metadata(opened,"0.8","0.9")
    fields = ["ri07_working_disposition", "ri07_remaining_question", "ri07_claim_ids", "ri07_source_records", "ri07_disposition_date", "ri07_empirical_status"]
    for row in opened["integrated_open_questions"]:
        row.update({k:"" for k in fields}); suffix=row["integrated_question_id"].rsplit("-",1)[-1]
        if suffix in OPEN_NOTES:
            note, remaining, nums=OPEN_NOTES[suffix]
            row.update(dict(zip(fields,[note,remaining,"; ".join(claim_ids(nums)),"; ".join(source_ids(nums)),DATE,EMPIRICAL],strict=True)))
    for key,name in [("source_open_items","Source-Open-Item-Register"),("integrated_open_questions","Integrated-Open-Question-Register")]:
        preserve_rows(prior[key],opened[key]);csv_export(DOWNLOADS/f"Project-OI-BOK-OPEN-001-{name}-v0.8.csv",DOWNLOADS/f"Project-OI-BOK-OPEN-001-{name}-v0.9.csv",opened[key])
    write_json(DOWNLOADS/"Project-OI-BOK-OPEN-001-Complete-Register-v0.9.json",opened)
    section="This full v0.9 working edition adds ten dated research dispositions while retaining all 173 source items, 28 integrated questions, original minimum-evidence requirements and earlier annotations. Every empirical question remains open.\n\n"
    for suffix,(note,remaining,nums) in OPEN_NOTES.items():
        section+=f"**OI-OPEN-IQ-{suffix}.** {note}\n\n**Still required:** {remaining}\n\nTrace: {', '.join(claim_ids(nums))}.\n\n"
    section+="Current inventories: [complete JSON](/downloads/research/Project-OI-BOK-OPEN-001-Complete-Register-v0.9.json) and [integrated questions CSV](/downloads/research/Project-OI-BOK-OPEN-001-Integrated-Open-Question-Register-v0.9.csv)."
    _,text,target=new_edition(RESEARCH/"Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.8.md","0.8","0.9",section,"RI-07: ten additive sensemaking dispositions; no empirical closure.")
    a,b=text.index("## 18. Machine-Readable Artefacts"),text.index("## 19. Historical First-Release Workflow")
    text=text[:a]+text[a:b].replace("-v0.8.","-v0.9.")+text[b:];target.write_text(text)

    prior=json.loads((DOWNLOADS/"Project-OI-BOK-DIAG-001-Complete-Register-v0.6.json").read_text())
    diag=copy.deepcopy(prior);metadata(diag,"0.6","0.7")
    for row in diag["indicators"]:
        row.update({"ri07_optional_review_record":TEMPLATE,"ri07_review_guidance":ROLES[row["evidence_role"]],"ri07_guidance_date":DATE,"ri07_assessment_status":"Optional candidate guidance; no observation, score, grade change or measured capability supplied"})
    diag["ri07_evidence_role_guidance"]=ROLES
    diag["ri07_optional_review_record"]={"template_route":TEMPLATE,"specification_route":SPEC,"status":"Candidate blank aid; select relevant fields and reuse existing cases and Outcome and Learning Record 0.4"}
    for key,name in [("failure_modes","Failure-Mode-Register"),("quality_dimensions","Quality-Dimension-Register"),("indicator_groups","Indicator-Group-Register"),("indicators","Indicator-Register")]:
        preserve_rows(prior[key],diag[key]);csv_export(DOWNLOADS/f"Project-OI-BOK-DIAG-001-{name}-v0.6.csv",DOWNLOADS/f"Project-OI-BOK-DIAG-001-{name}-v0.7.csv",diag[key])
    write_json(DOWNLOADS/"Project-OI-BOK-DIAG-001-Complete-Register-v0.7.json",diag)
    section="This full v0.7 working edition adds optional interpretation-review guidance for the eight existing evidence roles. All 437 failure modes, 205 quality IDs, 97 indicator groups and 253 semantic indicators retain their earlier fields and values. No source indicator or organisation has been reassessed.\n\n| Existing evidence role | Optional sensemaking observation |\n| --- | --- |\n"
    for role,note in ROLES.items():section+=f"| {role} | {note} |\n"
    section+=f"\nUse the [blank template]({TEMPLATE}) only where it helps the existing case. Blank means unspecified, not zero or failure. Claim trace: RI07-CL07, RI07-CL13 and RI07-CL14 are measurement qualifications and a proposed design, not validation. Current [DIAG JSON](/downloads/research/Project-OI-BOK-DIAG-001-Complete-Register-v0.7.json) preserves all prior optional records."
    _,text,target=new_edition(RESEARCH/"Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.6.md","0.6","0.7",section,"RI-07: optional sensemaking observations for eight existing evidence roles; original inventories retained.")
    a,b=text.index("## 20. Machine-Readable Register Fields"),text.index("## 21. Historical First-Release Workflow")
    text=text[:a]+text[a:b].replace("-v0.6.","-v0.7.")+text[b:];target.write_text(text)
    return {"proposition_qualifications":len(PROP_NOTES),"open_dispositions":len(OPEN_NOTES),"trace_counts":{k:len(trace[k]) for k in sets},"diagnostic_counts":{k:len(diag[k]) for k in ["failure_modes","quality_dimensions","indicator_groups","indicators"]}}

def build_chapters():
    config=[
        ("001-Signals-and-Attention","0.3","0.4","""This full v0.4 working edition consolidates existing attention and sensemaking material. The source chapter already connects interpretation with action; RI-07 makes the limits of a sequential reading explicit and connects the existing propositions to a bounded review.

### Attention, interpretation and revisable action

Attention selects what can enter an account, while existing accounts shape attention. An action can generate the next signal or alter the setting being interpreted. Treat the chapter's process as an analytical arrangement rather than a compulsory sequence that every episode follows. A practical record may begin with an action, a discrepancy or a recipient's question. Preserve whether evidence was available at the time or reconstructed later. RI07-CL02 is supported by conceptual and historical sources, not an OIBOK intervention trial.

Where uncertainty could change a consequential action, retain a credible alternative and identify the evidence that would distinguish it. More alternatives, more participants or more discussion are not automatically better. Record which relevant evidence entered consideration and which perspective was unavailable. A bounded response with a review trigger can be appropriate when delay itself carries a cost. RI07-CL04 and RI07-CL05 supply qualified mechanisms and counterexamples, not a universal dissent prescription.

AI-supported exploration can assist a task while missing critical evidence or producing variations on one frame. Check consequential claims at their sources and keep the effort to verify them visible. RI07-CL08 to RI07-CL12 preserve the task, design and comparator limits of the AI evidence. The candidate review is optional and supplies no new score or authority."""),
        ("002-Organisational-Context","0.4","0.5","""This full v0.5 working edition preserves earlier representation guidance and qualifies the existing sensemaking account. Contextualise remains connective. Orientation remains an integrated condition, not a new capability or a demand for uniform belief.

### Interpreting context without requiring consensus

Keep a source observation, a participant's interpretation and an analyst's retrospective reconstruction distinguishable. Record the time, purpose, source version and material uncertainty. A later coherent account should not replace the evidence and explanation that informed action. Situated routine work may express understanding that a written record cannot capture; use relevant observation or access to expertise when a document is insufficient. RI07-CL02 and RI07-CL06 inform this qualification.

Test shared context at the dependency that matters. Ask what the sender, recipient or decision owner expects next, which exception changes the action and what evidence is needed. Different language or specialist knowledge may remain compatible with coordinated work. Conversely, agreement on one phrase does not establish agreement on its operational consequences. RI07-CL03 develops the chapter's existing proposition that shared context does not require full consensus.

Factual adequacy, confidence, agreement, permission and realised outcome are separate judgements. Some questions admit a strong reference; others involve uncertainty or legitimate differences of purpose. Preserve the basis for adjudication and unresolved disagreement. Neither group acceptance nor an AI-generated account grants permission. The RI-07 candidate record is an optional design synthesis for the current work question; its fields are not a complete context model or validated measure."""),
        ("005-Coordination-and-Collective-Action","0.3","0.4","""This full v0.4 working edition develops the existing account of compatible understanding and interdependent contribution. All original propositions remain intact. The review adds evidence boundaries and practical observations without requiring a common belief in every participant.

### Compatible understanding in the work dependency

Examine what people need to know about one another's contributions, inputs, exceptions and next actions. Collective performance can depend on differentiated expertise and access to the right person. An average agreement rating cannot show whether the necessary knowledge is available at a consequential handoff. RI07-CL03 draws on established team cognition, transactive memory and collective-mind accounts.

Mental-model similarity and expert-referenced accuracy are different observations. Their relationships with performance in a field study do not establish a causal intervention effect, and the proposed interaction in that study was unsupported. Measurement choices also affect what is being observed. A recipient explaining a next action can be useful evidence of compatibility for that dependency, while leaving correctness, authority and later results to separate checks. RI07-CL04 and RI07-CL07 preserve those boundaries.

Concrete work objects and occupational context can help explain a mismatch, but a shared artefact is not a guarantee. Retain a consequential local distinction and identify who can resolve or work with it. Observe review time and downstream effort as well as apparent alignment. An optional interpretation review should be simplified or stopped when it adds delay without useful information.

AI-assisted task results remain bounded by the arrangement studied. The 2026 journal version of the Cybernetic Teammate experiment is one report family with its working paper; it does not establish that AI replaces human diversity, legitimate authority or enduring coordination. RI07-CL10 retains the comparator and persistence questions."""),
        ("010-Integrated-and-Responsible-Organisational-Intelligence","0.9","0.10","""This full v0.10 working edition consolidates the existing sensemaking account and narrows claims about distinctiveness. It retains Orient, Coordinate and Improve; Sense, Know, Choose, Mobilise, Learn and Adapt; Contextualise's connective status; and all original OI-IP statements and normative ownership. The review supplies no seventh capability or new general intelligence score.

### Sensemaking, established alternatives and the empirical question

Chapter 10 already states that Orientation is not consensus. RI-07 makes the implications more explicit: agreement, evidential adequacy, compatible contribution, legitimate action and realised outcome require different observations. A widely shared account can remain mistaken, while different specialist accounts can support compatible work. Review material uncertainty and the next dependency without requiring a fixed number of alternative interpretations. RI07-CL03 to RI07-CL07 identify the relevant conceptual, empirical and measurement boundaries.

Sensemaking theory already connects meaning and action, and Choo's knowing-organisation account connects sensemaking, knowledge and decisions. OIBOK's practical synthesis may be useful, but those connections alone do not establish a distinctive construct or incremental value. Compare the proposed observations with credible established practices, equal evidence access and comparable support. If a simpler decision record performs as well with less burden, that result should narrow the OIBOK claim. RI07-CL01 and RI07-CL14 define this comparison.

### Proposed sensemaking evaluation within the existing programme

The candidate review separates observations, accounts, material alternatives, participation, authority, action and revision. Use existing case identifiers and the Outcome and Learning Record 0.4. Field order is not temporal process order; enacted understanding can precede or exceed written explanation. Preserve decision-time references and uncertainty rather than scoring form completeness.

Independent domain and methodological review, intended-user pretesting, reserved cases, active comparison and later observation remain proposed. Specify units, allocation, case eligibility, reference judgements, access, effort, missingness, adverse outcomes and the analysis before interpreting results. Keep task gains distinct from enduring organisational capability. No empirical question is closed by this editorial integration."""),
    ]
    versions=[]
    for stem,old,new,addition in config:
        p=KNOWLEDGE/f"Project-OI-BOK-{stem}-v{old}.md"
        _,text,target=new_edition(p,old,new,addition,"RI-07 sensemaking consolidation, comparison boundaries and optional review guidance; original propositions preserved.")
        target.write_text(text);versions.append({"source":str(target.relative_to(ROOT)),"prior_version":old,"version":new})
    return versions

def main():
    result={"date":DATE,"registers":build_registers(),"chapters":build_chapters()}
    amendments=json.loads((PACKAGE/"OIBOK-RI07-Editorial-Amendments-2026-12-31.json").read_text())["amendments"]
    for item in amendments:
        stem=item["baseline_filename"].rsplit("-v",1)[0]
        matches=[r for r in result["chapters"] if Path(r["source"]).name.startswith(stem+"-v")]
        assert len(matches)==1, item["amendment_id"]
        target=ROOT/matches[0]["source"];text=target.read_text()
        assert text.count(item["original"])==1, item["amendment_id"]
        target.write_text(text.replace(item["original"],item["replacement"],1))
    result["accepted_exact_amendments"]=[a["amendment_id"] for a in amendments]
    write_json(PACKAGE/"OIBOK-RI07-Integration-Build-Record-2026-12-31.json",result)
    print(json.dumps(result,indent=2))

if __name__=="__main__": main()
