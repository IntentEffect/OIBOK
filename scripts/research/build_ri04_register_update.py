"""Build additive RI-04 working-register editions from preserved source editions.

The review ledger supplies local claim IDs and source records. Existing row values,
proposition wording, classifications and stable identifiers are never rewritten.
Run from any directory; --review-inputs can point at the original review archive.
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "content/research"
DOWNLOADS = ROOT / "downloads/research"
DATE = "2026-12-28"
REVIEW = "/research/ri-04/review/"
SPEC = "/research/ri-04/performance-specification/"
STUDY = "/research/ri-04/study-design/"
RECORD = "/research/ri-04/publication-record/"
EMPIRICAL = "Open - no empirical closure or OIBOK field validation established"

# These are dated research dispositions, not replacements for the source questions.
OPEN_NOTES = {
    "001": (
        "The bounded direct and adjacent review does not establish OIBOK's distinctiveness or added predictive information. Compare selected OIBOK observations with baseline performance, context and suitable established constructs before claiming additional value.",
        "Discriminant validity and useful incremental prediction in genuinely reserved periods or organisational units, including the added collection cost.",
        ["RI04-CL02", "RI04-CL10", "RI04-CL12"],
    ),
    "004": (
        "Connection Quality remains a candidate explanation. A successful decision or accepted handoff does not by itself establish later workflow completion, recipient benefit or organisation-level performance.",
        "Observe specified transitions and later independent criteria; compare coordination, case mix and resource explanations without turning connection quality into an overall score.",
        ["RI04-CL05", "RI04-CL07", "RI04-CL08"],
    ),
    "005": (
        "Performance cards distinguish the unit receiving change, respondent, observation, analysis and claimed inference. Multiple employees or episodes within one organisation are not multiple independent organisations.",
        "A justified aggregation account covering eligible work, repeated observations, dependence, resource transfers and effects on other workflows.",
        ["RI04-CL05", "RI04-CL11"],
    ),
    "006": (
        "Retained practices, later reuse, transfer and maintained performance require separate observations. The textile follow-up belongs to the original trial lineage; its inspected working-paper proxies are not directly remeasured final-publication productivity.",
        "Later eligible opportunities under declared support and changed conditions, with observed results distinguished from practice retention and imputed outcomes.",
        ["RI04-CL04", "RI04-CL09"],
    ),
    "007": (
        "Archive capability evidence at its observation cutoff and distinguish commitment, implementation and subsequent outcomes. Prior performance may enable practice investment; multiple waves or a mediation path alone do not identify causality.",
        "Prospective chronology, explicit rival explanations and a design appropriate to the intended descriptive, predictive or causal claim.",
        ["RI04-CL08", "RI04-CL12"],
    ),
    "008": (
        "One completed loop, stored lesson or successful recovery cannot establish recurring organisational capability. Later response opportunities and their results remain separate from evidence of the earlier episode.",
        "Trace reuse and maintained performance across later opportunities, staff changes and ordinary support, including failure and non-use cases.",
        ["RI04-CL09", "RI04-CL11"],
    ),
    "009": (
        "Inspect substantive capability/criterion content as well as source, assessor knowledge and timing. Shared successful-delivery or performance content prevents an independent validity claim even when documents or assessors differ.",
        "Remove shared outcome content, change the proposed relationship or restrict it to description; preserve unresolved overlap instead of assuming independence.",
        ["RI04-CL07", "RI04-CL10", "RI04-CL11"],
    ),
    "010": (
        "Adjacent relationships differ by context, intensity, criterion and horizon. Specific management bundles and AI workflow studies do not establish a universal OIBOK effect or a transferable optimum.",
        "Setting-specific comparisons with relevant case mix, resources, conditions and uncertainty; transport must be examined rather than inferred from a source citation.",
        ["RI04-CL03", "RI04-CL04", "RI04-CL05"],
    ),
    "011": (
        "The proposed performance cards specify purpose, reference, eligibility, denominators, timing, source, missingness, cost, distribution and persistence. They complement the RI-02 capability observations and RI-03 decision criteria without validating either.",
        "Independent content review, intended-user pretesting, independent assessor judgements, feasibility, burden and subsequent validation for the stated use.",
        ["RI04-CL07", "RI04-CL11", "RI04-CL12"],
    ),
    "013": (
        "The bounded review preserves access limits, incomplete citation coverage, sample dependencies and unresolved candidates. A card's denominator starts with eligible intake and retains unfinished, missing and disputed outcomes as distinct states.",
        "A defensible evidence portfolio for the intended inference, with coverage, comparable ascertainment, practical burden and unresolved cases disclosed; no universal sufficiency threshold is established.",
        ["RI04-CL02", "RI04-CL07", "RI04-CL11", "RI04-CL12"],
    ),
    "014": (
        "Description, association, prediction, causal effect and normative judgement remain separate. A bundle trial identifies its specified intervention; workflow productivity alone does not establish financial or mission value.",
        "A justified comparator and identification assumptions, implementation and spillover records, independent-unit uncertainty, resource costs and sensitivity to unresolved outcomes.",
        ["RI04-CL04", "RI04-CL05", "RI04-CL08", "RI04-CL12"],
    ),
    "015": (
        "The four proposed performance domains organise distinct purposes and consequences. Choosing acceptable outcomes, harms and burdens is a normative commitment, not an empirical result or an implication of a favourable average.",
        "Declare relevant purposes, obligations, stakeholder perspectives and disagreements; report non-monetisable consequences separately where combination cannot be justified.",
        ["RI04-CL01", "RI04-CL06", "RI04-CL11"],
    ),
    "016": (
        "Record whose outcomes are observed and who supplies, checks or maintains the evidence. Improved staff or workflow results do not establish recipient benefit, and response coverage may omit those least well served.",
        "Eligible recipient and staff populations, absent perspectives, subgroup burdens, detection changes and the distribution of implementation and maintenance costs.",
        ["RI04-CL05", "RI04-CL06", "RI04-CL11"],
    ),
    "025": (
        "Conditional AI note: RI-04 appraises named workflow and firm exposures at their reported version and time. An AI task result does not establish a continuing organisation-level benefit after model, workflow or support changes.",
        "Maintain the exposure, source version, criterion, horizon and review trigger. Broader AI evidence maintenance remains within the separate RI-05 programme.",
        ["RI04-CL05", "RI04-CL11"],
    ),
    "027": (
        "Conditional AI note: short-run supported productivity does not resolve later unaided capability, learning or changed dependence. Benefits and quality effects can differ with prior expertise.",
        "Where relevant, observe later learning opportunities, oversight, ordinary support and differently supported performance. RI-04 does not complete the RI-05 capability programme.",
        ["RI04-CL05", "RI04-CL09", "RI04-CL11"],
    ),
    "028": (
        "Retain the staged pathway: independent domain and measurement review, intended-user testing, a bounded feasibility exercise and comparative observation before a separately justified intervention. No participants, empirical results or field-study approvals are supplied by publication.",
        "Select a workflow, specify criteria and locally justified gates, then plan precision from frequency, clustering, dependence, attrition and practical importance; no universal sample size is provided.",
        ["RI04-CL11", "RI04-CL12"],
    ),
}

# Each qualification explicitly identifies its inference boundary and source lineage.
# Keys are existing permanent proposition IDs; RI04-CL identifiers remain local.
PROP_NOTES = {
    "OI-PROP-DEC-006": {
        "qualification": "Preserve the distinction between observed decision practices, implementation and later performance. The inspected adjacent acquisition evidence does not establish a prospective causal pathway or OIBOK's additional predictive value.",
        "claims": ["RI04-CL02", "RI04-CL08", "RI04-CL10"],
        "role": "Bounded direct evidence map, adjacent organisational association and methodological caution.",
        "lineage": "MECH-P05 is the same Lou report used as RI-03 M054, not a second independent result; retrospective process reports remain distinct from later archival criteria.",
        "inference": "Investigate specified pathways and rival explanations; no general OIBOK causal or predictive validation.",
    },
    "OI-PROP-DEC-014": {
        "qualification": "Fix decision-time evidence and the later performance criterion separately. Outcome knowledge, shared content and source dependence require distinct checks; masking outcomes alone does not establish independence.",
        "claims": ["RI04-CL07", "RI04-CL08", "RI04-CL11"],
        "role": "Methodological synthesis and candidate measurement proposal.",
        "lineage": "The reused acquisition report is RI-03 M054 / RI-04 MECH-P05; methodological contributions and claim-limited direct records are not independent organisational trials.",
        "inference": "Separate decision-time reasonableness, implementation and consequences; no retrospective inference that success proves process quality.",
    },
    "OI-PROP-EVL-002": {
        "qualification": "Specify purpose, affected parties, organisational boundary, unit, eligible population and period before judging improvement. RI-04's four domains organise separate criteria and are not validated subscales or an overall score.",
        "claims": ["RI04-CL01", "RI04-CL11"],
        "role": "Methodological synthesis and explicitly normative choice of relevant purposes and perspectives.",
        "lineage": "Hamann 2013 and 2021 records (RI04-M06/M07) use overlapping firm data. Their economic dimensions do not validate RI-04's proposed domain arrangement.",
        "inference": "A declared performance profile with visible disagreements; no universal weights, threshold or inference that one domain substitutes for another.",
    },
    "OI-PROP-EVL-006": {
        "qualification": "Retain a specified intervention, comparator and identification assumptions. A practice-bundle trial estimates the bundle under its study conditions; more repeated records do not replace independent allocation units.",
        "claims": ["RI04-CL04", "RI04-CL08", "RI04-CL12"],
        "role": "Causal evidence within a specified intervention setting plus methodological and study-design requirements.",
        "lineage": "I01 and I11 belong to one Indian-textile trial lineage. I01 has 17 firms and material small-cluster uncertainty; I11's final abstract and inspected 2018 working-paper methods have different access/version roles.",
        "inference": "Bound the intervention claim, retain implementation and spillovers, and distinguish directly observed outcomes from imputation; no component-by-component or universal OIBOK effect.",
    },
    "OI-PROP-EVL-009": {
        "qualification": "Report benefits, costs, quality and missing perspectives by relevant recipient and staff groups. A favourable workflow or staff average can coexist with unestablished recipient benefit or burdens elsewhere.",
        "claims": ["RI04-CL05", "RI04-CL06", "RI04-CL11"],
        "role": "Workflow evidence, contrary longitudinal association and candidate distribution/burden specification.",
        "lineage": "The 160-trust longitudinal NHS report (RI04-M12) may overlap the 127-trust 2008 direct-lane population (RI04-D-S06). Customer-support agents and startup firms are different study denominators.",
        "inference": "Keep recipient results, staff results and organisational value separate; no universal causal null, equivalence finding or pooled stakeholder benefit.",
    },
    "OI-PROP-EVL-011": {
        "qualification": "Audit substantive criterion content, eligibility, denominators and observation changes. Another source, document or assessor does not repair a performance measure that repeats the capability definition.",
        "claims": ["RI04-CL07", "RI04-CL11"],
        "role": "Methodological synthesis and proposed performance-card requirements.",
        "lineage": "Access-limited or shared-content direct records support only their appraised claims. The methodological source records are not new OIBOK field observations.",
        "inference": "Preserve absent, present or unresolved overlap and distinct missingness states; revise or withdraw independent-validation claims when shared outcome content remains.",
    },
    "OI-PROP-EVL-020": {
        "qualification": "An AI workflow productivity result requires further evidence about quality, costs, redeployment, distribution and persistence before supporting firm-level financial or mission value.",
        "claims": ["RI04-CL05", "RI04-CL11"],
        "role": "Bounded human-AI workflow and firm-intervention evidence with an explicit level-of-inference requirement.",
        "lineage": "I09 is the final published customer-support report with non-random rollout; I06 is a working-paper startup experiment. Their exposures, units and populations cannot be combined as one effect.",
        "inference": "Distinguish time released, capacity available, capacity actually redeployed and realised cash or mission benefit; preserve source version and horizon.",
    },
    "OI-PROP-EVL-023": {
        "qualification": "Specify later outcomes and references before inspecting them, preserving the earlier evidence cutoff. Retain eligible intake, unfinished work and changed detection rather than evaluating only completed or conveniently documented cases.",
        "claims": ["RI04-CL08", "RI04-CL11", "RI04-CL12"],
        "role": "Methodological synthesis and prospective evaluation proposal.",
        "lineage": "Multiple waves and linked reports provide temporal information, not automatically independent samples or identified causal effects. Baseline and later observations remain linked to the same units.",
        "inference": "Label descriptive, associational, predictive, causal and normative uses separately; test prediction on reserved units or periods with inputs available at the prediction point.",
    },
    "OI-PROP-LRN-024": {
        "qualification": "Observe later opportunities, actual reuse, transfer and maintained results separately. Stored lessons and retained routines are insufficient evidence of persistent performance under ordinary support.",
        "claims": ["RI04-CL09", "RI04-CL11"],
        "role": "Context-specific learning/persistence evidence and proposed follow-up criteria.",
        "lineage": "I11 is a follow-up of I01, not an independent replication. Its inspected working-paper methods use proxy/imputation; MECH-ARG and MECH-DIMILIA retain their setting and level limits.",
        "inference": "Investigate persistence with explicit opportunity and support conditions; no universal decay rate or conversion of a pending check into an observed result.",
    },
    "OI-PROP-ADP-003": {
        "qualification": "The bounded review does not establish independent organisation-level performance effects of an OIBOK-defined intervention. Capability, later performance and additional predictive usefulness remain separate empirical questions.",
        "claims": ["RI04-CL02", "RI04-CL09", "RI04-CL10"],
        "role": "Bounded evidence-map finding and open empirical questions.",
        "lineage": "Direct records include individual endpoints, related reports and access-limited mappings; 54 appraisal records are not 54 independent organisational samples.",
        "inference": "Non-establishment in inspected reports is not proof of no relationship; compare independent later criteria and simpler explanations before claiming added OIBOK value.",
    },
    "OI-PROP-ADP-020": {
        "qualification": "More change or more intense practice does not imply a universal performance gain. Adjacent relationships can differ by context, intensity, criterion and horizon, and change may disrupt other work.",
        "claims": ["RI04-CL03", "RI04-CL09", "RI04-CL11"],
        "role": "Conditional adjacent associations and candidate adaptation/persistence criteria.",
        "lineage": "The source set mixes abstract-limited syntheses with more closely inspected studies. Primary studies inside a synthesis cannot be counted again as independent confirmation.",
        "inference": "Use specified continuity, recovery and later-use criteria with costs and uncertainty; no universal optimum, linear target or causal OIBOK effect.",
    },
}

ROLE_GUIDANCE = {
    "DCE": "Record a specified capability behaviour at its observation cutoff; do not define it by the later performance result being tested.",
    "PCE": "Record process enactment or a control as a proposed mechanism. Its existence or use alone does not establish the outcome or a causal effect.",
    "TCE": "Distinguish handoff acceptance from the later delivered result. Shared acceptance content needs an overlap check before prediction or validation.",
    "ENC": "Record resources, access or other enabling conditions as context or candidate comparators; their presence is not realised performance.",
    "GVE": "Record purpose, authority, accountability and affected perspectives. Legitimate governance and observed consequences answer different questions.",
    "OCE": "Use an independently specified criterion with eligible population, reference, denominator, horizon, missingness and cost; outcome evidence is not standalone capability proof.",
    "RSE": "Preserve signals, disputed failures, coverage and ascertainment changes. More recorded errors can reflect better detection rather than worse underlying quality.",
    "LAE": "Record later opportunities, use, changed support and maintained results. Keep future observations out of earlier predictors and do not infer persistence from one episode.",
}


def replace_once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old[:90]!r}; found {text.count(old)}")
    return text.replace(old, new, 1)


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def preserve_rows(previous: list[dict], current: list[dict]) -> None:
    assert len(previous) == len(current)
    for old, new in zip(previous, current, strict=True):
        assert all(key in new and new[key] == value for key, value in old.items())


def export_csv(previous: Path, current: Path, rows: list[dict]) -> None:
    # Preserve field ordering and verify every prior cell, including empty values.
    with previous.open(newline="") as f:
        reader = csv.DictReader(f)
        old_fields = reader.fieldnames or []
        old_rows = list(reader)
    fields = old_fields + [key for row in rows for key in row if key not in old_fields]
    fields = list(dict.fromkeys(fields))
    with current.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    with current.open(newline="") as f:
        actual = list(csv.DictReader(f))
    assert len(old_rows) == len(actual)
    for old, new in zip(old_rows, actual, strict=True):
        assert all(new[key] == value for key, value in old.items()), previous.name


def update_metadata(data: dict, old: str, new: str) -> None:
    meta = data["metadata"]
    meta.update({
        "version": new,
        "previous_component_version": old,
        "publication_status": "Working research edition - RI-04 update",
        "date": DATE,
        "ri04_review_route": REVIEW,
        "ri04_performance_specification_route": SPEC,
        "ri04_study_route": STUDY,
        "ri04_editorial_disposition_route": RECORD,
        "ri04_evidence_package_version": "0.1",
        "ri04_publication_narrative_version": "0.2",
        "ri04_claim_ledger_source": "downloads/research/ri04/OIBOK-RI04-Claim-Ledger-v0.1-2026-12-28.json",
        "ri04_field_policy": "All previous source row fields and values remain unchanged. Additive RI-04 notes are research dispositions or candidate annotations, not new evidence grades or empirical validation.",
    })


def header(text: str, old: str, new: str, prior: str, current: str) -> str:
    text = replace_once(text, f"**Version:** {old}  ", f"**Version:** {new}  ")
    text = re.sub(r"^\*\*Status:\*\* .+$", "**Status:** Working research edition - RI-04 update  ", text, count=1, flags=re.M)
    text = replace_once(text, prior, prior + " (preserved history)")
    return replace_once(text, prior + " (preserved history)", current + "\n\n---\n\n" + prior + " (preserved history)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--review-inputs", type=Path, default=DOWNLOADS / "ri04")
    args = parser.parse_args()
    ledger = json.loads((args.review_inputs / "OIBOK-RI04-Claim-Ledger-v0.1-2026-12-28.json").read_text())
    claims = {row["claim_id"]: row for row in ledger["claims"]}

    def source_ids(ids: list[str]) -> list[str]:
        return list(dict.fromkeys(item for claim_id in ids for item in claims[claim_id]["source_record_ids"]))

    # OPEN: additive question dispositions, without changing any prior row value.
    open_path = DOWNLOADS / "Project-OI-BOK-OPEN-001-Complete-Register-v0.5.json"
    old_open = json.loads(open_path.read_text())
    open_data = copy.deepcopy(old_open)
    update_metadata(open_data, "0.5", "0.6")
    fields = ["ri04_working_disposition", "ri04_disposition_date", "ri04_remaining_question", "ri04_empirical_status", "ri04_claim_ids", "ri04_source_records", "ri04_review_route", "ri04_specification_route", "ri04_study_route", "ri04_scope"]
    for row in open_data["integrated_open_questions"]:
        row.update({key: "" for key in fields})
        suffix = row["integrated_question_id"].rsplit("-", 1)[-1]
        if suffix in OPEN_NOTES:
            note, remaining, ids = OPEN_NOTES[suffix]
            row.update(dict(zip(fields, [note, DATE, remaining, EMPIRICAL, "; ".join(ids), "; ".join(source_ids(ids)), REVIEW, SPEC, STUDY, "Conditional AI note; RI-05 remains separate" if suffix in {"025", "027"} else "Core RI-04 performance research disposition"], strict=True)))
    open_data["metadata"]["ri04_disposition_ids"] = ["OI-OPEN-IQ-" + key for key in OPEN_NOTES]
    open_data["metadata"]["ri04_core_disposition_count"] = 14
    open_data["metadata"]["ri04_conditional_ai_note_count"] = 2
    open_data["metadata"]["source_field_policy"] = "All earlier row fields and values remain preserved; additive RI-04 dispositions and conditional AI notes keep empirical status open."
    preserve_rows(old_open["source_open_items"], open_data["source_open_items"])
    preserve_rows(old_open["integrated_open_questions"], open_data["integrated_open_questions"])
    write_json(DOWNLOADS / open_path.name.replace("v0.5", "v0.6"), open_data)
    for key, filename in [("source_open_items", "Source-Open-Item-Register"), ("integrated_open_questions", "Integrated-Open-Question-Register")]:
        export_csv(DOWNLOADS / f"Project-OI-BOK-OPEN-001-{filename}-v0.5.csv", DOWNLOADS / f"Project-OI-BOK-OPEN-001-{filename}-v0.6.csv", open_data[key])

    open_md_path = RESEARCH / "Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.5.md"
    text = open_md_path.read_text()
    current = """## RI-04 working-edition record

This full v0.6 working edition adds dated performance-research dispositions to 14 existing questions: OI-OPEN-IQ-001, -004 through -011, -013 through -016 and -028. Two conditional AI notes inform -025 and -027 while retaining the separate RI-05 programme. All 173 source records, 28 integrated questions, original wording, priorities, minimum-evidence requirements and prior dispositions remain preserved. Every empirical question remains open.

Read the [bounded RI-04 review](/research/ri-04/review/), [candidate performance specification](/research/ri-04/performance-specification/), [proposed study](/research/ri-04/study-design/) and [publication record](/research/ri-04/publication-record/). The notes use the v0.1 evidence package and local Claim Ledger, presented in the v0.2 publication narrative. They do not establish a validated score, independent human methodological review or completed field study. The current v0.6 inventories in §18 preserve earlier values and add the claim/source trace for each new note."""
    text = header(text, "0.5", "0.6", "## RI-03 working-edition record", current)
    text = replace_once(text, "RI-03 reconciliation with Chapter 4 v0.4 and Chapter 10 v0.6  ", "RI-03 reconciliation with Chapter 4 v0.4 and Chapter 10 v0.6; RI-04 reconciliation with Chapter 4 v0.5, Chapter 7 v0.5 and Chapter 10 v0.7  ")
    history = "| 0.5 | 28 December 2026 | RI-03 working edition: seven additive decision-effectiveness dispositions, candidate criteria and comparative study directions; no empirical closure. |"
    text = replace_once(text, history, history + "\n| 0.6 | 28 December 2026 | RI-04 working edition: 14 performance-research dispositions and two conditional AI notes, with additive claim/source traces; no empirical closure. |")
    text = replace_once(text, "Current working directions are in the v0.5 CSV/JSON inventories (§18), which retain original fields and add dated RI-01, RI-02 and RI-03 dispositions.", "Current working directions are in the v0.6 CSV/JSON inventories (§18), which retain original fields and add dated RI-01, RI-02, RI-03 and RI-04 dispositions.")
    for suffix, (note, remaining, ids) in OPEN_NOTES.items():
        pattern = re.compile(r"(^#### OI-OPEN-IQ-" + suffix + r"\b[\s\S]*?)(?=^#{2,4} |\Z)", re.M)
        match = pattern.search(text)
        assert match, suffix
        appendix = f"\n\n**RI-04 working disposition, 28 December 2026. Empirical status remains open.** {note}\n\n**Still required:** {remaining}\n\n**Evidence trace:** {', '.join(ids)} in the v0.1 local Claim Ledger. See the [bounded review]({REVIEW}), [candidate specification]({SPEC}) and [proposed study]({STUDY}) for source access, report versions, sample dependencies and permitted inference.\n\n"
        text = text[:match.start()] + match.group(1).rstrip() + appendix + text[match.end():]
    old_inventory = "The current v0.5 working inventories contain 173 original source open items and 28 integrated questions. All original row fields and values are preserved. Additive fields carry the six RI-01 research directions, eight RI-02 working dispositions and seven RI-03 dispositions. Source wording, questions, prior status fields and minimum-evidence requirements remain unchanged. Blank RI-03 fields indicate no addition in that stream, not empirical resolution."
    new_inventory = "The current v0.6 working inventories contain 173 original source open items and 28 integrated questions. All earlier row fields and values are preserved. In addition to the RI-01, RI-02 and RI-03 fields, dated RI-04 fields carry 14 core dispositions and two conditional AI notes with local claim IDs, source records and remaining questions. Source wording, prior status fields and minimum-evidence requirements remain unchanged. Blank RI-04 fields mean no note in this update stream, not empirical resolution."
    text = replace_once(text, old_inventory, new_inventory)
    for name in ["Source-Open-Item-Register", "Integrated-Open-Question-Register", "Complete-Register"]:
        text = text.replace(f"Project-OI-BOK-OPEN-001-{name}-v0.5", f"Project-OI-BOK-OPEN-001-{name}-v0.6")
    (RESEARCH / open_md_path.name.replace("v0.5", "v0.6")).write_text(text)

    # PROP and TRACE: one set of dated qualifications shared across both narratives.
    trace_path = DOWNLOADS / "Project-OI-BOK-TRACE-001-Complete-Register-v0.4.json"
    old_trace = json.loads(trace_path.read_text())
    trace = copy.deepcopy(old_trace)
    update_metadata(trace, "0.4", "0.5")
    prop_fields = ["ri04_editorial_qualification", "ri04_evidence_role", "ri04_claim_ids", "ri04_source_records", "ri04_report_version_scope", "ri04_sample_lineage", "ri04_permitted_inference", "ri04_qualification_date", "ri04_review_route", "ri04_empirical_status"]
    version_scope = "RI-04 evidence package and Claim Ledger v0.1; publication narrative v0.2. Individual source versions and access depths remain as recorded in audit/appraisal-records.json; no access upgrade is implied."
    for row in trace["propositions"]:
        row.update({key: "" for key in prop_fields})
        if row["proposition_id"] in PROP_NOTES:
            note = PROP_NOTES[row["proposition_id"]]
            values = [note["qualification"], note["role"], "; ".join(note["claims"]), "; ".join(source_ids(note["claims"])), version_scope, note["lineage"], note["inference"], DATE, REVIEW, EMPIRICAL]
            row.update(dict(zip(prop_fields, values, strict=True)))
    trace["metadata"]["ri04_qualified_propositions"] = list(PROP_NOTES)
    trace_sets = [("integrated_stages", "Integrated-Stage-Register"), ("chapters", "Chapter-Trace-Register"), ("process_stages", "Process-Stage-Register"), ("transitions", "Transition-Register"), ("constructs", "Construct-Trace-Register"), ("propositions", "Proposition-Trace-Matrix")]
    for key, filename in trace_sets:
        preserve_rows(old_trace[key], trace[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-TRACE-001-{filename}-v0.4.csv", DOWNLOADS / f"Project-OI-BOK-TRACE-001-{filename}-v0.5.csv", trace[key])
    write_json(DOWNLOADS / trace_path.name.replace("v0.4", "v0.5"), trace)

    qualifications = """**RI-04 editorial qualification, 28 December 2026.** These notes supplement the preserved source propositions and RI-03 qualifications. Every original statement, evidence class, confidence entry, disposition and validation code remains unchanged. A citation or a technically consistent audit does not upgrade an evidence grade. Local RI04-CL identifiers refer to the review Claim Ledger and do not become permanent OIBOK propositions.

The evidence trace uses the v0.1 review package, now presented in the v0.2 publication narrative. Individual source versions and access depths remain those in the appraisal register. Full-text, abstract-only and working-paper evidence are not interchangeable; related reports, follow-ups and possibly overlapping samples are not independent replications.

"""
    for prop_id, note in PROP_NOTES.items():
        qualifications += f"**{prop_id}.** {note['qualification']}\n\n**Evidence role and claim trace:** {note['role']} Claims: {', '.join(note['claims'])}. Source records: {', '.join(source_ids(note['claims']))}.\n\n**Report/sample lineage:** {note['lineage']}\n\n**Permitted inference:** {note['inference']}\n\n"
    qualifications += f"Read the [RI-04 review]({REVIEW}), [performance specification]({SPEC}), [proposed study]({STUDY}) and [publication record]({RECORD}). The same qualifications, source IDs, version scope and lineage are carried in the [TRACE v0.5 proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.5.csv). No proposition is empirically validated by this integration.\n\n---\n\n"
    prop_md = RESEARCH / "Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.4.md"
    prop_old = prop_md.read_text()
    prop_current = """## RI-04 working-edition record

This full v0.5 working edition adds 11 dated performance-research qualifications in §9.9. All 182 source proposition rows and 87 original evidence anchors remain preserved, along with every stable identifier, statement, evidence class, confidence entry, disposition and validation code. Earlier RI-01 and RI-03 notes remain intact.

The [RI-04 review](/research/ri-04/review/) and [publication record](/research/ri-04/publication-record/) state the bounded evidence and accepted integration scope. The qualifications identify local review claims, source records, report-version limits, sample lineage and permitted inference. They are also present in additive TRACE v0.5 fields. They neither add a permanent proposition nor establish a general OIBOK effect, validated performance scale or empirical closure."""
    prop_text = header(prop_old, "0.4", "0.5", "## RI-03 working-edition record", prop_current)
    prop_text = replace_once(prop_text, "## 10. High-Priority Review Sets", "### 9.9 RI-04 Performance-Research Qualifications\n\n" + qualifications + "## 10. High-Priority Review Sets")
    rows = lambda value: re.findall(r"^\| OI-PROP-[A-Z]+-\d+ \|.*$", value, flags=re.M)
    assert len(rows(prop_old)) == 182 and rows(prop_old) == rows(prop_text)
    (RESEARCH / prop_md.name.replace("v0.4", "v0.5")).write_text(prop_text)

    trace_md = RESEARCH / "Project-OI-BOK-TRACE-001-Cross-Chapter-Traceability-Matrix-v0.4.md"
    trace_text = trace_md.read_text()
    trace_current = """## RI-04 working-edition record

This full v0.5 working edition adds 11 performance-research qualifications in §7.5 and matching additive fields in the proposition matrix. Existing source wording, stable identifiers, classifications, semantic mappings, validation codes and RI-03 notes remain unchanged. Counts stay at 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.

The [RI-04 review](/research/ri-04/review/), [candidate performance specification](/research/ri-04/performance-specification/), [study](/research/ri-04/study-design/) and [publication record](/research/ri-04/publication-record/) link each qualification to the bounded claim, report/access version and sample lineage. Preserving a causal or measurement question in the trace does not answer it. All historical editions and research release 1.0 remain available."""
    trace_text = header(trace_text, "0.4", "0.5", "## RI-03 working-edition record", trace_current)
    trace_text = replace_once(trace_text, "**Update disposition:** RI-03 editorial record; earlier updates and first-release gates remain historical context", "**Update disposition:** RI-04 editorial record; earlier updates and first-release gates remain historical context")
    trace_history = "| 0.4 | 28 December 2026 | RI-03 working edition: additive DEC-006/DEC-014 evidence-role and measurement qualifications; existing trace values retained. |"
    trace_text = replace_once(trace_text, trace_history, trace_history + "\n| 0.5 | 28 December 2026 | RI-04 working edition: 11 additive performance-research qualifications with claim, report-version and sample-lineage traces; existing trace values retained. |")
    trace_text = replace_once(trace_text, "## 8. Construct Trace", "### 7.5 RI-04 Performance-Research Qualifications\n\n" + qualifications + "## 8. Construct Trace")
    old_paragraph = "The current v0.4 working inventories retain all earlier fields, values and stable IDs. The chapter register retains the RI-02 family-provenance fields documented in §10.1. Additive RI-03 fields qualify DEC-006 and DEC-014 in the proposition matrix; blank RI-03 fields mean no note in this update stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces."
    new_paragraph = "The current v0.5 working inventories retain all earlier fields, values and stable IDs, including the RI-02 family provenance and RI-03 qualifications. Additive RI-04 fields qualify 11 existing propositions with the review claim, source records, report-version scope, sample lineage and permitted inference. Blank RI-04 fields mean no note in this update stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces."
    trace_text = replace_once(trace_text, old_paragraph, new_paragraph)
    # Only update the current inventory section; historical RI-03 links remain historical.
    start = trace_text.index("## 15. Machine-Readable Artefacts")
    end = trace_text.index("## 16. Historical First-Release Workflow")
    trace_text = trace_text[:start] + trace_text[start:end].replace("-v0.4.", "-v0.5.") + trace_text[end:]
    (RESEARCH / trace_md.name.replace("v0.4", "v0.5")).write_text(trace_text)

    # DIAG: role guidance and optional observation annotations, never filled outcomes.
    diag_path = DOWNLOADS / "Project-OI-BOK-DIAG-001-Complete-Register-v0.3.json"
    old_diag = json.loads(diag_path.read_text())
    diag = copy.deepcopy(old_diag)
    update_metadata(diag, "0.3", "0.4")
    annotation_name = "Project-OI-BOK-DIAG-001-RI04-Observation-Annotation-Template-v0.4.json"
    template = {
        "template_status": "Optional candidate annotation for one actual observation; not a completed assessment, validated scale or required survey",
        "template_version": "0.4",
        "date": DATE,
        "null_meaning": "Unspecified; not zero, success, absence, a failure or an empirical observation",
        "record": {
            "case_id": None, "observation_id": None, "source_indicator_id": None,
            "evidence_role": None, "performance_card_id_and_version": None,
            "intended_claim": None, "inference_level": None,
            "capability_criterion_overlap": None, "overlap_reason_and_permitted_inference": None,
            "source_and_assessor_overlap": None, "capability_observation_cutoff": None,
            "criterion_observation_horizon": None, "eligible_population_and_denominator": None,
            "missingness_state": None, "ascertainment_or_detection_change": None,
            "collection_implementation_and_maintenance_burden": None,
            "affected_parties_and_distribution": None, "later_opportunity_and_persistence": None,
            "provenance_and_owner": None,
        },
        "candidate_values": {
            "intended_claim": ["descriptive", "associational", "predictive", "causal", "normative"],
            "capability_criterion_overlap": ["absent on inspected evidence", "present", "unresolved"],
            "missingness_state": ["not applicable", "no opportunity", "horizon not matured", "not recorded", "unavailable", "unable to adjudicate", "withdrawn under study arrangements"],
        },
        "evidence_role_guidance": ROLE_GUIDANCE,
        "specification_route": SPEC,
        "interpretation": "Keep capability, outcome and risk evidence separate. Shared outcome content precludes independent validity claims until repaired. Attach only relevant fields to the existing case and outcome record; no overall score or automatic aggregation.",
    }
    for row in diag["indicators"]:
        row["ri04_optional_annotation_template"] = "/downloads/research/" + annotation_name
        row["ri04_performance_relationship_guidance"] = ROLE_GUIDANCE[row["evidence_role"]]
        row["ri04_guidance_date"] = DATE
        row["ri04_assessment_status"] = "Guidance only; no observation or criterion assessment supplied"
    diag["ri04_evidence_role_guidance"] = ROLE_GUIDANCE
    diag["ri04_optional_observation_annotation_template"] = template
    diag["metadata"]["ri04_annotation_policy"] = "Optional observation-level fields are blank in the separate template. Static source indicator rows carry guidance only; no capability/criterion overlap, level, outcome or burden has been assessed."
    diag_sets = [("failure_modes", "Failure-Mode-Register"), ("quality_dimensions", "Quality-Dimension-Register"), ("indicator_groups", "Indicator-Group-Register"), ("indicators", "Indicator-Register")]
    for key, filename in diag_sets:
        preserve_rows(old_diag[key], diag[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-DIAG-001-{filename}-v0.3.csv", DOWNLOADS / f"Project-OI-BOK-DIAG-001-{filename}-v0.4.csv", diag[key])
    write_json(DOWNLOADS / diag_path.name.replace("v0.3", "v0.4"), diag)
    write_json(DOWNLOADS / annotation_name, template)

    diag_md = RESEARCH / "Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.3.md"
    diag_text = diag_md.read_text()
    diag_current = """## RI-04 working-edition record

This full v0.4 working edition connects the eight existing evidence roles to the candidate RI-04 performance cards (§14.1). Optional observation annotations make capability/criterion overlap, inference level, timing, missingness and burden inspectable. They are a proposed recording aid, not a completed assessment, new indicator scale or compulsory additional survey.

All 437 failure modes, 205 quality dimensions, 97 indicator groups and 253 source-derived indicator statements remain unchanged, including stable IDs, exact source wording, classifications, proxy warnings and previous corrections. The current v0.4 exports (§20.4) add role guidance and a separate blank annotation template. No case outcome, overlap judgement or persistence result has been supplied.

Read the [RI-04 review](/research/ri-04/review/), [candidate performance specification](/research/ri-04/performance-specification/) and [publication record](/research/ri-04/publication-record/) for the evidence limits and integration scope. The distinction between capability, outcome and risk evidence remains intact; no overall OI or performance score is introduced."""
    diag_text = header(diag_text, "0.3", "0.4", "## RI-02 working-edition record", diag_current)
    diag_history = "| 0.3 | 28 December 2026 | Working research edition — RI-02 update. Reconciles current counts, family tables, Sense appendix and the existing Timeliness collision entry. |"
    diag_text = replace_once(diag_text, diag_history, diag_history + "\n| 0.4 | 28 December 2026 | RI-04 working edition: eight-role performance guidance and optional blank observation annotations; source inventory and classifications preserved. |")
    section = """### 14.1 RI-04 Performance Cards and Optional Observation Annotations

**Candidate recording guidance, 28 December 2026.** The four RI-04 performance domains organise operational performance, recipient and stakeholder results, adaptation and resilience, and economic or mission value. They do not replace the eight evidence roles or form subscales to sum. Costs, harms and distribution apply across every domain.

| Existing evidence role | Candidate use with a performance card |
| --- | --- |
"""
    names = {"DCE": "Direct capability-behaviour", "PCE": "Process, mechanism or control", "TCE": "Transition, handoff or connection", "ENC": "Enabling condition", "GVE": "Governance, authority or accountability", "OCE": "Outcome or consequence", "RSE": "Risk, weakness or failure signal", "LAE": "Learning, persistence or adaptation"}
    for key, guidance in ROLE_GUIDANCE.items():
        section += f"| {key}: {names[key]} | {guidance} |\n"
    section += f"""
Attach relevant annotations to an existing case, observation and outcome record. Preserve the same case identifier. Optional fields cover the performance-card version, intended claim, inference level, capability/criterion overlap and reason, source/assessor overlap, observation cutoff and outcome horizon, eligible denominator, missingness, changed detection, collection and maintenance burden, affected parties and later opportunities.

Classify substantive overlap as absent on inspected evidence, present or unresolved. Shared outcome content prevents an independent validity claim until the relationship is reconstructed without it; another assessor or outcome masking is insufficient. Keep not applicable, no opportunity, immature horizon, not recorded, unavailable, unable to adjudicate and withdrawn evidence distinct. Unknown outcomes are not successes or failures. More recorded failures may reflect improved observation.

The [blank annotation template](/downloads/research/{annotation_name}) uses null for unspecified fields and makes no assessment. Static indicator rows carry role guidance only. Users should select fields relevant to the intended decision, not collect every field or administer all 253 indicators. The [performance specification]({SPEC}) defines the proposed cards; the [study pathway]({STUDY}) retains pretesting, feasibility and validation as future work. This is a research-use convention, not a new product or API contract.

---

"""
    diag_text = replace_once(diag_text, "## 15. Weak Proxies That Should Not Be Treated as Proof of OI", section + "## 15. Weak Proxies That Should Not Be Treated as Proof of OI")
    diag_text = replace_once(diag_text, "### 20.4 RI-02 Working Inventories", "### 20.4 Current Working Inventories")
    old_inventory = "The following v0.3 files accompany this working edition. Their original CSV fields and stable IDs are retained. Only the existing Sense Timeliness record gains its missing `OI-QDC-024` collision membership; full JSON metadata identifies the edition and preserved baseline."
    new_inventory = "The following v0.4 files accompany this working edition. Every earlier row field and value is retained, including the RI-02 Sense Timeliness collision correction. The indicator CSV adds the guidance and optional template reference for its existing evidence role. The complete JSON supplies the same role guidance and blank observation template. These additions do not assess any organisation or reclassify a source indicator."
    diag_text = replace_once(diag_text, old_inventory, new_inventory)
    start = diag_text.index("### 20.4 Current Working Inventories")
    end = diag_text.index("## 21. Historical First-Release Workflow")
    inventory = diag_text[start:end].replace("-v0.3.", "-v0.4.")
    inventory = inventory.replace("\n---\n", f"\n- [{annotation_name}](/downloads/research/{annotation_name})\n\n---\n")
    diag_text = diag_text[:start] + inventory + diag_text[end:]
    (RESEARCH / diag_md.name.replace("v0.3", "v0.4")).write_text(diag_text)

    # Assertions are preservation and reconciliation gates, not validity claims.
    assert len(open_data["integrated_open_questions"]) == 28
    assert len(open_data["source_open_items"]) == 173
    assert sum(bool(row["ri04_working_disposition"]) for row in open_data["integrated_open_questions"]) == 16
    assert len(trace["propositions"]) == 182
    assert sum(bool(row["ri04_editorial_qualification"]) for row in trace["propositions"]) == 11
    assert [len(diag[key]) for key, _ in diag_sets] == [437, 205, 97, 253]
    assert all(value is None for value in template["record"].values())
    print(json.dumps({"status": "pass", "preserved_proposition_rows": 182, "open_source_rows": 173, "open_questions": 28, "ri04_core_dispositions": 14, "ri04_conditional_ai_notes": 2, "ri04_qualified_propositions": 11, "diag_counts": [437, 205, 97, 253], "all_previous_json_fields_and_csv_cells_preserved": True, "blank_observation_template": True}, indent=2))


if __name__ == "__main__":
    main()
