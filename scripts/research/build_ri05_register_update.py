"""Build additive RI-05 register editions from preserved RI-04 editions.

Only the OPEN, PROP, TRACE and DIAG working editions and their inventories
are written. Existing source rows, classifications and IDs are preserved.
The RI-05 claim ledger and blank comparison record are required inputs.
"""

from __future__ import annotations

import argparse
import copy
import json
import re
from pathlib import Path

from build_ri04_register_update import export_csv, preserve_rows, replace_once, write_json

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "content/research"
DOWNLOADS = ROOT / "downloads/research"
DATE = "2026-12-28"
REVIEW = "/research/ri-05/review/"
SPEC = "/research/ri-05/comparison-specification/"
STUDY = "/research/ri-05/study-design/"
RECORD = "/research/ri-05/publication-record/"
LEDGER_NAME = "OIBOK-RI05-Claim-Ledger-v0.1-2026-12-28.json"
TEMPLATE_NAME = "OIBOK-RI05-Human-AI-Comparison-Record-Template-v0.1-2026-12-28.json"
TEMPLATE_ROUTE = "/downloads/research/ri05/" + TEMPLATE_NAME
EMPIRICAL = "Open - no empirical closure or independent OIBOK field validation established"

# These qualifications are dated editorial interpretations, not new source text.
OPEN_NOTES = {
    "023": (
        "RI-05 distinguishes supported task performance, required human judgement, fallback and dependence. These observations do not establish that Borrowed Capability, Capability Opacity or Capability Sovereignty are distinct constructs, nor that a useful dependency is inherently undesirable.",
        "Compare the working terms with established dependence, outsourcing, resilience and autonomy explanations. Specify which judgement or recovery capability must remain available, why, under what support and at what cost; retain or remove terminology according to its demonstrated added usefulness.",
        ["RI05-CL04", "RI05-CL10", "RI05-CL11", "RI05-CL12"],
    ),
    "025": (
        "RI-05 preserves exact report, model, interface, workflow and observation versions. Earlier developer experiments, later selected follow-ups and self-reported productivity do not estimate the same effect. An official initiative announcement is not a completed standard, and a planning manual is not evidence of effectiveness.",
        "Record material changes, access limits, source lineage and review triggers. Reassess transport to the current task and support arrangement; no universal evidence-expiry period or automatic upgrade from a newer publication is established.",
        ["RI05-CL02", "RI05-CL10", "RI05-CL12"],
    ),
    "026": (
        "RI-05 separates oversight conditions and actual intervention from the presence of a reviewer. The role-framing experiment does not randomise real organisational adoption, developer interviews do not validate oversight effectiveness, and technical agent benchmarks do not establish workplace reliability. Authority and acceptable risk also require explicit normative decisions.",
        "Specify authorised scope, information and state access, accountable roles, feasible intervention, verification and recovery. Test selected arrangements against credible alternatives in context. Agent identity, security, memory and independent assurance requirements remain open beyond the bounded evidence inspected here.",
        ["RI05-CL07", "RI05-CL08", "RI05-CL09", "RI05-CL10", "RI05-CL12"],
    ),
    "027": (
        "Assisted output, later unaided performance, supported transfer and organisational persistence are different outcomes. RI-05 preserves positive, adverse, null and uncertain learning findings. Expertise and useful diversity effects vary by task and design; short experiments, observational use patterns and surveys do not establish inevitable long-term capability erosion.",
        "Define required judgement and later support conditions; observe actual practice, feedback, supervision, transfer, missing follow-up, distribution and recovery. Compare competing mechanisms and burdens without treating confidence, output quality or similarity alone as retained capability.",
        ["RI05-CL03", "RI05-CL04", "RI05-CL05", "RI05-CL06", "RI05-CL07", "RI05-CL12"],
    ),
}


def note(qualification: str, claims: list[str], role: str, lineage: str, inference: str) -> dict:
    return dict(qualification=qualification, claims=claims, role=role, lineage=lineage, inference=inference)


PROP_NOTES = {
    "OI-PROP-KNW-012": note(
        "Benefits by experience are task- and outcome-specific. Improved assisted output does not demonstrate that expertise has transferred, and selected novice gains do not establish that novices benefit in every task or that experienced workers cannot benefit.",
        ["RI05-CL03", "RI05-CL04", "RI05-CL05"],
        "Bounded workplace/task evidence and separately observed learning outcomes.",
        "The published customer-support report is the same report family used in earlier OIBOK research. Patent-drafting and other learning studies use different tasks, populations, support and follow-up; they are not interchangeable replications.",
        "Compare assisted outcomes and later required judgement by relevant experience; no universal expertise redistribution or organisation-level learning claim.",
    ),
    "OI-PROP-KNW-013": note(
        "Immediate assistance can coexist with weaker, unchanged or improved later independent performance. Preserve contrary findings, imprecise estimates and the difference between absence of improvement and decline. An observed prompting style or self-reported cognitive effort is not a randomised learning mechanism.",
        ["RI05-CL04", "RI05-CL05", "RI05-CL06"],
        "Conditional learning experiments, contrary results and limits of survey/proxy evidence.",
        "The learning reports differ in task, assistance bundle, assignment unit and horizon. Immediate withdrawal, one-week assessment and multi-month exposure do not measure one common long-term erosion effect.",
        "Test later specified capability with declared support, practice opportunities and missingness; neither universal deskilling nor universal benefit is established.",
    ),
    "OI-PROP-KNW-014": note(
        "Improvement over an unaided human baseline and superiority to the best feasible human, AI or mixed arrangement are different comparisons. Similar observed scores do not establish equivalence, and a positive subgroup estimate with an interval spanning zero does not establish synergy.",
        ["RI05-CL01", "RI05-CL03", "RI05-CL12"],
        "Comparator-sensitive synthesis and bounded arrangement comparisons.",
        "The meta-analysis includes heterogeneous older tasks; the product-development trial is one company and a short proposal task. Primary studies within a synthesis are not additional independent confirmations.",
        "Declare the comparison and estimand before evaluating useful work, effort, uncertainty and relevant alternatives; no universal optimal arrangement.",
    ),
    "OI-PROP-DEC-018": note(
        "Specify the information, expertise, time, authority and intervention opportunity available to a reviewer, then observe what review changes. Explanations and forcing interventions have task-dependent effects and costs. A human approver, a passing test or a reported heuristic is not proof of effective control.",
        ["RI05-CL07", "RI05-CL08", "RI05-CL12"],
        "Bounded interface experiments, qualitative practice evidence and proposed evaluation fields.",
        "Buçinca is reused from RI-01 EMP08. Vasconcelos Studies 1 and 2 share a condition sample. Dhanorkar's 17 interviews include 12 at the authors' employer; interview themes do not estimate intervention effectiveness.",
        "Evaluate correction, missed correct advice, intervention timing and burden locally; no validated universal oversight recipe.",
    ),
    "OI-PROP-COO-017": note(
        "An AI-assisted individual and an unaided pair can have similar proposal ratings in a particular study without being equivalent across coordination, authority, distribution or later capability. Cross-functional content is an outcome proxy, not proof that organisational teamwork has been replaced.",
        ["RI05-CL01", "RI05-CL03", "RI05-CL06"],
        "Bounded human-team comparison and conditional diversity evidence.",
        "The Cybernetic Teammate task uses one company and newly formed pairs. Story and dynamic-idea studies have different designs and directions of diversity effects; neither is a direct organisational replication.",
        "Compare feasible arrangements and separately assess contribution, useful diversity, total effort and later capability.",
    ),
    "OI-PROP-COO-019": note(
        "Additional agents can introduce role, state, communication and verification failures. Technical comparisons show setting- and model-dependent results, including mitigations that help particular configurations. Neither agent count nor communication volume establishes useful collective performance.",
        ["RI05-CL09", "RI05-CL12"],
        "Technical benchmark findings and a separately labelled concurrency position argument.",
        "MAST's expanded corpus is one report lineage, mostly labelled by a calibrated model judge. Worse Together's simulated scenarios are not human workplace observations. The concurrency paper reuses other technical evidence and is not another experimental sample.",
        "Test the complete formation on shared and per-recipient outcomes, costs and failure recovery; do not transfer benchmark rates directly to organisations.",
    ),
    "OI-PROP-EXE-020": note(
        "Assess the complete path to accepted work, including review, correction, waiting, coordination and effort moved to other people. Faster intermediate production, completed pull requests and reported time savings do not automatically establish final useful output or realised organisational value.",
        ["RI05-CL02", "RI05-CL03", "RI05-CL07"],
        "Workflow evidence, negative/uncertain task findings and oversight practice descriptions.",
        "Access effects, use-adjusted estimates, nonrandom adoption and self-reported multipliers answer different questions. Earlier developer experiments and later selected follow-ups should not be pooled as one current productivity estimate.",
        "Specify the estimand, full-work denominator, recipient result and distribution of effort; no universal productivity conversion.",
    ),
    "OI-PROP-EXE-022": note(
        "Distinguish an organisation's actual delegation from how a task describes the producer and from participants' perceived accountability. Explicit action scope, stop conditions and escalation remain governance commitments; a model's performance does not determine legitimate authority.",
        ["RI05-CL08", "RI05-CL09", "RI05-CL10"],
        "Bounded framing evidence, technical limits and separately normative authority requirements.",
        "Wiles randomises document-source framing, not real agent adoption. Its 813-person analysis differs from 1,261 registrations; org-chart status is a reported moderator, and later review quality is unobserved. The NIST initiative is an announcement.",
        "Keep assigned rights, perceived responsibility and completed intervention separate; no causal estimate of real organisational restructuring or final compliance assurance.",
    ),
    "OI-PROP-EXE-024": note(
        "Specialisation and parallel execution require assessment of dependencies, shared state, integration and verification. A successful local action may leave the shared task incomplete; selected coordinator or team-lead benefits do not establish universal centralisation.",
        ["RI05-CL09", "RI05-CL12"],
        "Technical coordination evidence and candidate contextual comparison.",
        "The same MAST and Worse Together report families support COO-019 and this note; repeated citation is not independent corroboration. Quantitative benchmark findings retain their model, harness and scenario boundaries.",
        "Use context-specific final outcomes and recovery scenarios, including distributions and costs, before claiming reliable organisational execution.",
    ),
    "OI-PROP-EVL-020": note(
        "Preserve distinctions among model tests, human-task comparisons, workflow outputs, retained capability and organisation-level outcomes. An improvement over one baseline does not establish superiority to the best feasible alternative, nor OIBOK's added contribution to the result.",
        ["RI05-CL01", "RI05-CL02", "RI05-CL04", "RI05-CL09", "RI05-CL11"],
        "Cross-lane inference boundaries and an open OIBOK validation question.",
        "Synthesis records, technical traces, individual participants, tasks and organisations are different denominators. Reused reports and overlapping study conditions remain linked rather than counted as new independent samples.",
        "Match each conclusion to its comparator, allocation/analysis unit, criterion and horizon; no overall OI score or demonstrated framework effect.",
    ),
    "OI-PROP-EVL-021": note(
        "Record the report, model/interface, workflow, support and observation versions, and review material changes. Later selected or self-reported evidence cannot silently replace a prior measured estimate; a newer document can change guidance without validating a deployment.",
        ["RI05-CL02", "RI05-CL10", "RI05-CL12"],
        "Version-sensitive evidence appraisal and evaluation-planning guidance.",
        "METR's early experiment, changed follow-up design and self-report study have different estimands and selection. NIST ARIA is a planning manual; the agent standards initiative is not a completed universal standard.",
        "Use declared review triggers and retain unresolved versions/access; no universal expiry period or automatic continuing assurance.",
    ),
    "OI-PROP-LRN-024": note(
        "Retained human judgement, supported transfer, succession and organisational persistence need different later observations. Stored traces, continued tool use or one improved assisted outcome cannot establish them. Continued dependence can be acceptable where the required alternative capability is explicitly defined.",
        ["RI05-CL04", "RI05-CL05", "RI05-CL12"],
        "Conditional retained-learning evidence and candidate follow-up specification.",
        "The RI-05 learning studies have different support, tasks and horizons and do not replace the earlier RI-04 persistence lineage. No combined long-term organisational effect is inferred.",
        "Reuse existing case/practice records and distinguish planned checks, actual opportunities, missing follow-up and observed results; future validation remains required.",
    ),
    "OI-PROP-ADP-023": note(
        "Some assistance arrangements improve particular tasks or contributions, while effects differ by experience, task difficulty and later assessment. Distribution of useful performance is distinct from independent retained capability and from adaptation of an organisation.",
        ["RI05-CL03", "RI05-CL04", "RI05-CL05", "RI05-CL11"],
        "Conditional human-task evidence and an open level-of-inference boundary.",
        "This qualification reuses report families already linked to KNW-012/013; they are not new replications for organisational adaptation. No reviewed comparison independently validates OIBOK-guided adaptation.",
        "Test specified arrangements, recipients and later required judgement; do not equate tool adoption or favourable task ratings with organisational reconfiguration.",
    ),
}

ROLE_GUIDANCE = {
    "DCE": "Observe the human or organisational behaviour under declared assistance and at its own cutoff. Assisted output does not establish later independent judgement.",
    "PCE": "Describe assignment, access, actual use, review and practice as separate processes. Their presence or association with success does not identify a causal mechanism.",
    "TCE": "Record what crosses a human/agent or workflow boundary, who accepts it and the downstream result; retain state, authority, delay and correction requirements.",
    "ENC": "Record model/tool versions, information, permissions, training, expertise, time and support as conditions. Availability is not use, useful output or retained capability.",
    "GVE": "Identify authorised scope, accountable owner, available information and actual power to constrain, interrupt or correct. Perceived responsibility and empirical outcomes do not settle legitimate authority.",
    "OCE": "Use independent criteria and a declared feasible comparator, denominator and horizon. Include total review/downstream effort and relevant distribution; no automatic overall score.",
    "RSE": "Preserve wrong advice, missed useful advice, state/coordination failures, exceptions and missing evidence. Benchmarks and observed signals do not establish local failure rates or universal thresholds.",
    "LAE": "Record practice, feedback and later required judgement with its permitted support, task difficulty and horizon. Keep retention, transfer, succession and fallback distinct; a scheduled check is not a result.",
}


def update_metadata(data: dict, old: str, new: str) -> None:
    data["metadata"].update({
        "version": new,
        "previous_component_version": old,
        "publication_status": "Working research edition - RI-05 update",
        "date": DATE,
        "ri05_review_route": REVIEW,
        "ri05_comparison_specification_route": SPEC,
        "ri05_study_route": STUDY,
        "ri05_editorial_disposition_route": RECORD,
        "ri05_evidence_package_version": "0.1",
        "ri05_claim_ledger_source": "downloads/research/ri05/" + LEDGER_NAME,
        "ri05_field_policy": "All previous source row fields and values remain unchanged. Additive RI-05 dispositions and guidance do not change evidence grades, validate an instrument or close an empirical question.",
    })


def header(text: str, old: str, new: str, current: str) -> str:
    text = replace_once(text, f"**Version:** {old}  ", f"**Version:** {new}  ")
    text = re.sub(r"^\*\*Status:\*\* .+$", "**Status:** Working research edition - RI-05 update  ", text, count=1, flags=re.M)
    return replace_once(text, "## RI-04 working-edition record", current + "\n\n---\n\n## RI-04 working-edition record (preserved history)")


def history_row(text: str, previous_version: str, new_version: str, disposition: str) -> str:
    matches = re.findall(r"^\| " + re.escape(previous_version) + r" \| 28 December 2026 \|.*$", text, flags=re.M)
    if len(matches) != 1:
        raise ValueError(f"Expected one history row for {previous_version}, found {len(matches)}")
    return replace_once(text, matches[0], matches[0] + f"\n| {new_version} | 28 December 2026 | {disposition} |")


def update_inventory(text: str, start: str, end: str, old: str, new: str) -> str:
    a, b = text.index(start), text.index(end)
    return text[:a] + text[a:b].replace(f"-v{old}.", f"-v{new}.") + text[b:]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--review-inputs", type=Path, default=DOWNLOADS / "ri05")
    parser.add_argument("--comparison-template", type=Path)
    args = parser.parse_args()
    ledger = json.loads((args.review_inputs / LEDGER_NAME).read_text())
    claims = {row["claim_id"]: row for row in ledger["claims"]}
    template_path = args.comparison_template or args.review_inputs / TEMPLATE_NAME
    template = json.loads(template_path.read_text())
    leaves = [value for group in template["record"].values() for value in group.values()]
    assert len(leaves) == 25 and all(value is None for value in leaves)

    def source_ids(ids: list[str]) -> list[str]:
        result = []
        for claim_id in ids:
            row = claims[claim_id]
            source_key = "source_record_ids" if "source_record_ids" in row else "source_ids"
            result.extend(row[source_key])
        return list(dict.fromkeys(result))

    # Resolve every claim before writing any edition.
    for _, _, ids in OPEN_NOTES.values():
        source_ids(ids)
    for item in PROP_NOTES.values():
        source_ids(item["claims"])

    old_open = json.loads((DOWNLOADS / "Project-OI-BOK-OPEN-001-Complete-Register-v0.6.json").read_text())
    opened = copy.deepcopy(old_open)
    update_metadata(opened, "0.6", "0.7")
    open_fields = ["ri05_working_disposition", "ri05_disposition_date", "ri05_remaining_question", "ri05_empirical_status", "ri05_claim_ids", "ri05_source_records", "ri05_review_route", "ri05_specification_route", "ri05_study_route"]
    for row in opened["integrated_open_questions"]:
        row.update({key: "" for key in open_fields})
        suffix = row["integrated_question_id"].rsplit("-", 1)[-1]
        if suffix in OPEN_NOTES:
            qualification, remaining, ids = OPEN_NOTES[suffix]
            values = [qualification, DATE, remaining, EMPIRICAL, "; ".join(ids), "; ".join(source_ids(ids)), REVIEW, SPEC, STUDY]
            row.update(dict(zip(open_fields, values, strict=True)))
    opened["metadata"]["ri05_disposition_ids"] = ["OI-OPEN-IQ-" + key for key in OPEN_NOTES]
    opened["metadata"]["ri05_disposition_count"] = len(OPEN_NOTES)
    for key, filename in [("source_open_items", "Source-Open-Item-Register"), ("integrated_open_questions", "Integrated-Open-Question-Register")]:
        preserve_rows(old_open[key], opened[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-OPEN-001-{filename}-v0.6.csv", DOWNLOADS / f"Project-OI-BOK-OPEN-001-{filename}-v0.7.csv", opened[key])
    write_json(DOWNLOADS / "Project-OI-BOK-OPEN-001-Complete-Register-v0.7.json", opened)

    open_file = RESEARCH / "Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.6.md"
    text = header(open_file.read_text(), "0.6", "0.7", """## RI-05 working-edition record

This full v0.7 working edition adds four dated human-AI research dispositions: OI-OPEN-IQ-023 and OI-OPEN-IQ-025 through -027. All 173 source items, 28 integrated questions, existing priorities, wording, minimum-evidence requirements and earlier dispositions remain preserved. Every empirical question remains open.

Read the [RI-05 review](/research/ri-05/review/), [candidate comparison specification](/research/ri-05/comparison-specification/), [proposed study](/research/ri-05/study-design/) and [publication record](/research/ri-05/publication-record/). The v0.1 review package distinguishes assisted work, retained capability, oversight, authority and technical agent evidence. It does not validate the working terms, an OIBOK instrument or the architecture's independent contribution. The v0.7 inventories in §18 add local claim/source traces without changing prior row values.""")
    text = history_row(text, "0.6", "0.7", "RI-05 working edition: four additive human-AI dispositions with claim/source traces; no empirical closure.")
    text = replace_once(text, "RI-04 reconciliation with Chapter 4 v0.5, Chapter 7 v0.5 and Chapter 10 v0.7  ", "RI-04 reconciliation with Chapter 4 v0.5, Chapter 7 v0.5 and Chapter 10 v0.7; RI-05 reconciliation with Chapter 3 v0.5, Chapter 6 v0.4, Chapter 8 v0.4, Chapter 9 v0.4 and Chapter 10 v0.8  ")
    for suffix, (qualification, remaining, ids) in OPEN_NOTES.items():
        pattern = re.compile(r"(^#### OI-OPEN-IQ-" + suffix + r"\b[\s\S]*?)(?=^#{2,4} |\Z)", re.M)
        match = pattern.search(text)
        assert match, suffix
        addition = f"\n\n**RI-05 working disposition, 28 December 2026. Empirical status remains open.** {qualification}\n\n**Still required:** {remaining}\n\n**Evidence trace:** {', '.join(ids)}. Source records: {', '.join(source_ids(ids))}. See the [v0.1 bounded review]({REVIEW}) for exact source versions, access limits, report/sample overlap and permitted inference.\n\n"
        text = text[:match.start()] + match.group(1).rstrip() + addition + text[match.end():]
    text = replace_once(text, "Current working directions are in the v0.6 CSV/JSON inventories (§18), which retain original fields and add dated RI-01, RI-02, RI-03 and RI-04 dispositions.", "Current working directions are in the v0.7 CSV/JSON inventories (§18), which retain original fields and add dated RI-01 through RI-05 dispositions.")
    old_inventory = "The current v0.6 working inventories contain 173 original source open items and 28 integrated questions. All earlier row fields and values are preserved. In addition to the RI-01, RI-02 and RI-03 fields, dated RI-04 fields carry 14 core dispositions and two conditional AI notes with local claim IDs, source records and remaining questions. Source wording, prior status fields and minimum-evidence requirements remain unchanged. Blank RI-04 fields mean no note in this update stream, not empirical resolution."
    new_inventory = "The current v0.7 working inventories contain 173 original source open items and 28 integrated questions. Every earlier row field and value is preserved. Additive RI-05 fields carry four human-AI dispositions with local claim IDs, source records and remaining questions. Earlier RI-01 through RI-04 dispositions remain intact. Source wording, status fields and minimum-evidence requirements are unchanged. Blank RI-05 fields mean no note in this stream, not empirical resolution."
    text = replace_once(text, old_inventory, new_inventory)
    text = update_inventory(text, "## 18. Machine-Readable Artefacts", "## 19. Historical First-Release Workflow", "0.6", "0.7")
    (RESEARCH / open_file.name.replace("v0.6", "v0.7")).write_text(text)

    old_trace = json.loads((DOWNLOADS / "Project-OI-BOK-TRACE-001-Complete-Register-v0.5.json").read_text())
    trace = copy.deepcopy(old_trace)
    update_metadata(trace, "0.5", "0.6")
    assert set(PROP_NOTES) <= {row["proposition_id"] for row in trace["propositions"]}
    prop_fields = ["ri05_editorial_qualification", "ri05_evidence_role", "ri05_claim_ids", "ri05_source_records", "ri05_report_version_scope", "ri05_sample_lineage", "ri05_permitted_inference", "ri05_qualification_date", "ri05_review_route", "ri05_empirical_status"]
    version_scope = "RI-05 v0.1 review and Claim Ledger. Exact source versions, access depths, unresolved discrepancies and sample dependencies remain as appraised. An annotation does not upgrade source access or evidence grade."
    for row in trace["propositions"]:
        row.update({key: "" for key in prop_fields})
        if row["proposition_id"] in PROP_NOTES:
            item = PROP_NOTES[row["proposition_id"]]
            values = [item["qualification"], item["role"], "; ".join(item["claims"]), "; ".join(source_ids(item["claims"])), version_scope, item["lineage"], item["inference"], DATE, REVIEW, EMPIRICAL]
            row.update(dict(zip(prop_fields, values, strict=True)))
    trace["metadata"]["ri05_qualified_propositions"] = list(PROP_NOTES)
    trace_sets = [("integrated_stages", "Integrated-Stage-Register"), ("chapters", "Chapter-Trace-Register"), ("process_stages", "Process-Stage-Register"), ("transitions", "Transition-Register"), ("constructs", "Construct-Trace-Register"), ("propositions", "Proposition-Trace-Matrix")]
    for key, filename in trace_sets:
        preserve_rows(old_trace[key], trace[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-TRACE-001-{filename}-v0.5.csv", DOWNLOADS / f"Project-OI-BOK-TRACE-001-{filename}-v0.6.csv", trace[key])
    write_json(DOWNLOADS / "Project-OI-BOK-TRACE-001-Complete-Register-v0.6.json", trace)

    qualifications = """**RI-05 editorial qualification, 28 December 2026.** These dated notes supplement preserved propositions and earlier qualifications. Every original statement, evidence class, confidence, disposition and validation code remains unchanged. Local RI05-CL claim IDs are review references, not new permanent OIBOK propositions. No citation count or editorial check establishes a grade upgrade.

The v0.1 review separates empirical task/workflow findings, interview accounts, technical benchmarks, position arguments, official guidance and normative commitments. Exact report versions, access limits and shared samples remain explicit. Repeated citation and report versions are not independent replications. The candidate comparison fields are proposed recording conventions; independent human review, pretesting and field validation remain future work.

"""
    for prop_id, item in PROP_NOTES.items():
        qualifications += f"**{prop_id}.** {item['qualification']}\n\n**Evidence role and claim trace:** {item['role']} Claims: {', '.join(item['claims'])}. Source records: {', '.join(source_ids(item['claims']))}.\n\n**Report/sample lineage:** {item['lineage']}\n\n**Permitted inference:** {item['inference']}\n\n"
    qualifications += f"Read the [RI-05 review]({REVIEW}), [comparison specification]({SPEC}), [proposed study]({STUDY}) and [publication record]({RECORD}). Matching fields appear in the [TRACE v0.6 proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.6.csv). All questions about independent OIBOK validity remain open.\n\n---\n\n"

    prop_file = RESEARCH / "Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.5.md"
    prop_old = prop_file.read_text()
    prop_text = header(prop_old, "0.5", "0.6", f"""## RI-05 working-edition record

This full v0.6 working edition adds {len(PROP_NOTES)} dated human-AI qualifications in §9.10. All 182 original proposition rows and 87 evidence anchors remain preserved, with their exact statements, identifiers, classifications, confidence, dispositions and validation codes. All earlier qualifications remain historical and current evidence context.

The [RI-05 review]({REVIEW}) and [publication record]({RECORD}) explain the bounded integration. Matching TRACE v0.6 fields retain local claim/source links, source-version scope, sample lineage and permitted inference. The update creates no permanent proposition, validated scale, overall score or empirical closure.""")
    # The preserved v0.5 file records RI-04 in its heading/section but omitted
    # a version-table row. Supply that historical entry only in the new edition.
    if not re.search(r"^\| 0\.5 \| 28 December 2026 \|", prop_text, flags=re.M):
        prop_text = history_row(prop_text, "0.4", "0.5", "RI-04 working edition: 11 additive performance-research qualifications; all source proposition rows retained.")
    prop_text = history_row(prop_text, "0.5", "0.6", f"RI-05 working edition: {len(PROP_NOTES)} additive human-AI qualifications; original proposition rows and grades preserved.")
    prop_text = replace_once(prop_text, "## 10. High-Priority Review Sets", "### 9.10 RI-05 Human-AI Research Qualifications\n\n" + qualifications + "## 10. High-Priority Review Sets")
    rows = lambda value: re.findall(r"^\| OI-PROP-[A-Z]+-\d+ \|.*$", value, flags=re.M)
    assert len(rows(prop_old)) == 182 and rows(prop_old) == rows(prop_text)
    (RESEARCH / prop_file.name.replace("v0.5", "v0.6")).write_text(prop_text)

    trace_file = RESEARCH / "Project-OI-BOK-TRACE-001-Cross-Chapter-Traceability-Matrix-v0.5.md"
    text = header(trace_file.read_text(), "0.5", "0.6", f"""## RI-05 working-edition record

This full v0.6 working edition adds {len(PROP_NOTES)} human-AI qualifications in §7.6 and matching proposition-matrix fields. Existing source wording, identifiers, classifications, semantic mappings, validation codes and earlier research notes remain unchanged. Counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.

Read the [RI-05 review]({REVIEW}), [candidate comparison specification]({SPEC}), [study]({STUDY}) and [publication record]({RECORD}) for claims, source versions, sample lineage and empirical limits. Technical-agent evidence and official guidance do not establish organisational validation. Historical editions and research release 1.0 remain preserved.""")
    text = replace_once(text, "**Update disposition:** RI-04 editorial record; earlier updates and first-release gates remain historical context", "**Update disposition:** RI-05 editorial record; earlier updates and first-release gates remain historical context")
    text = history_row(text, "0.5", "0.6", f"RI-05 working edition: {len(PROP_NOTES)} additive human-AI qualifications and claim/source traces; earlier values preserved.")
    text = replace_once(text, "## 8. Construct Trace", "### 7.6 RI-05 Human-AI Research Qualifications\n\n" + qualifications + "## 8. Construct Trace")
    old_inventory = "The current v0.5 working inventories retain all earlier fields, values and stable IDs, including the RI-02 family provenance and RI-03 qualifications. Additive RI-04 fields qualify 11 existing propositions with the review claim, source records, report-version scope, sample lineage and permitted inference. Blank RI-04 fields mean no note in this update stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces."
    new_inventory = f"The current v0.6 working inventories retain every earlier field, value and stable ID, including previous research qualifications and family provenance. Additive RI-05 fields qualify {len(PROP_NOTES)} existing propositions with claims, sources, report-version scope, sample lineage and permitted inference. Blank RI-05 fields mean no note in this stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces."
    text = replace_once(text, old_inventory, new_inventory)
    text = update_inventory(text, "## 15. Machine-Readable Artefacts", "## 16. Historical First-Release Workflow", "0.5", "0.6")
    (RESEARCH / trace_file.name.replace("v0.5", "v0.6")).write_text(text)

    old_diag = json.loads((DOWNLOADS / "Project-OI-BOK-DIAG-001-Complete-Register-v0.4.json").read_text())
    diag = copy.deepcopy(old_diag)
    update_metadata(diag, "0.4", "0.5")
    for row in diag["indicators"]:
        row["ri05_optional_comparison_record"] = TEMPLATE_ROUTE
        row["ri05_human_ai_relationship_guidance"] = ROLE_GUIDANCE[row["evidence_role"]]
        row["ri05_guidance_date"] = DATE
        row["ri05_claim_ids"] = "RI05-CL12"
        row["ri05_assessment_status"] = "Optional guidance only; no observation, outcome or capability judgement supplied"
    diag["ri05_evidence_role_guidance"] = ROLE_GUIDANCE
    diag["ri05_optional_comparison_record"] = {
        "template_route": TEMPLATE_ROUTE,
        "template_version": "0.1",
        "optional_field_group_count": 25,
        "blank_template_verified": True,
        "status": "Proposed recording aid for review and pretesting; no field observations or validated scale",
        "reuse": "Link existing case, evaluation, outcome, practice and supervision records; do not re-enter every field or administer every indicator.",
        "specification_route": SPEC,
        "claim_ids": ["RI05-CL12"],
    }
    diag["metadata"]["ri05_annotation_policy"] = "Static indicator rows carry role guidance only. Select relevant optional comparison fields and retain existing identifiers/evidence-role distinctions. Null in the linked template means unspecified, not a result."
    diag_sets = [("failure_modes", "Failure-Mode-Register"), ("quality_dimensions", "Quality-Dimension-Register"), ("indicator_groups", "Indicator-Group-Register"), ("indicators", "Indicator-Register")]
    for key, filename in diag_sets:
        preserve_rows(old_diag[key], diag[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-DIAG-001-{filename}-v0.4.csv", DOWNLOADS / f"Project-OI-BOK-DIAG-001-{filename}-v0.5.csv", diag[key])
    assert diag["ri04_optional_observation_annotation_template"] == old_diag["ri04_optional_observation_annotation_template"]
    write_json(DOWNLOADS / "Project-OI-BOK-DIAG-001-Complete-Register-v0.5.json", diag)

    diag_file = RESEARCH / "Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.4.md"
    text = header(diag_file.read_text(), "0.4", "0.5", """## RI-05 working-edition record

This full v0.5 working edition connects the eight existing evidence roles to the RI-05 candidate human-AI comparison record (§14.2). Its 25 optional field groups link existing records and clarify work arrangements, total effort, oversight, later capability, distribution and evidence renewal. They are a proposed aid for review and pretesting, not a new required questionnaire or validated scale.

All 437 failure modes, 205 quality dimensions, 97 indicator groups and 253 source-derived indicator statements remain unchanged, including their stable IDs, source wording, classifications, proxy warnings, earlier corrections and RI-04 annotations. No observation, outcome, risk threshold or capability judgement is supplied.

The [RI-05 review](/research/ri-05/review/), [comparison specification](/research/ri-05/comparison-specification/) and [publication record](/research/ri-05/publication-record/) explain evidence and inference limits. Keep capability, process, outcome, risk and later learning evidence distinct. No overall OI score or automatic aggregation is created.""")
    text = history_row(text, "0.4", "0.5", "RI-05 working edition: optional human-AI comparison guidance for eight evidence roles; all earlier rows and classifications preserved.")
    section = """### 14.2 RI-05 Human-AI Comparison and Existing Evidence Roles

**Candidate convention, 28 December 2026.** The RI-05 comparison record helps specify a bounded decision about feasible work arrangements. Its 25 optional field groups consolidate references to existing case, evaluation, outcome, practice and supervision records. They are not 25 mandatory questions and do not require a second case identifier or a new assessment.

| Existing evidence role | Human-AI comparison guidance |
| --- | --- |
"""
    for key, guidance in ROLE_GUIDANCE.items():
        section += f"| {key} | {guidance} |\n"
    section += f"""
Use only fields that can affect the intended decision. Preserve the same case and observation identifiers. Distinguish the comparison of offering an arrangement from effects of actual use under stated assumptions, and improvement over one baseline from performance against the best feasible alternative. Include review, correction, waiting and downstream effort.

Keep an explanation, a named reviewer, an agent trace and an actual intervention separate. Later human judgement needs a specified task, support and horizon; retained capability is not inferred from assisted output. Report practical and distributional consequences without converting normative commitments into empirical facts.

The [blank comparison record]({TEMPLATE_ROUTE}) starts every observation field as null; descriptive metadata and candidate categories are separate. Null means unspecified, not zero, absence, success or failure. No static source indicator has been reassessed by adding this guidance. The existing RI-04 optional observation template remains preserved; use references to it where relevant instead of duplicating its content.

The [comparison specification]({SPEC}) and [proposed study]({STUDY}) retain independent review, intended-user pretesting, feasibility and validation as future work. Claim trace: RI05-CL12; supporting claims and their evidence roles are stated in the [v0.1 review]({REVIEW}). This is a research-use convention, not an operational approval or product contract.

---

"""
    text = replace_once(text, "## 15. Weak Proxies That Should Not Be Treated as Proof of OI", section + "## 15. Weak Proxies That Should Not Be Treated as Proof of OI")
    old_inventory = "The following v0.4 files accompany this working edition. Every earlier row field and value is retained, including the RI-02 Sense Timeliness collision correction. The indicator CSV adds the guidance and optional template reference for its existing evidence role. The complete JSON supplies the same role guidance and blank observation template. These additions do not assess any organisation or reclassify a source indicator."
    new_inventory = "The following v0.5 files accompany this working edition. Every earlier row field and value is retained, including the RI-02 correction and RI-04 annotations. Additive RI-05 indicator fields supply guidance and a link to the optional human-AI comparison record for the existing evidence role. Complete JSON preserves the earlier blank observation template and records the new template reference. No organisation or source indicator has been reassessed."
    text = replace_once(text, old_inventory, new_inventory)
    # The RI04 template remains v0.4; only the four current inventories and complete JSON advance.
    for _, filename in diag_sets:
        text = text.replace(f"Project-OI-BOK-DIAG-001-{filename}-v0.4", f"Project-OI-BOK-DIAG-001-{filename}-v0.5")
    text = text.replace("Project-OI-BOK-DIAG-001-Complete-Register-v0.4", "Project-OI-BOK-DIAG-001-Complete-Register-v0.5")
    marker = "## 21. Historical First-Release Workflow"
    text = replace_once(text, marker, f"- [RI-05 blank comparison record]({TEMPLATE_ROUTE})\n\n" + marker)
    (RESEARCH / diag_file.name.replace("v0.4", "v0.5")).write_text(text)

    assert len(opened["source_open_items"]) == 173 and len(opened["integrated_open_questions"]) == 28
    assert sum(bool(row["ri05_working_disposition"]) for row in opened["integrated_open_questions"]) == 4
    assert len(trace["propositions"]) == 182
    assert sum(bool(row["ri05_editorial_qualification"]) for row in trace["propositions"]) == len(PROP_NOTES)
    assert [len(diag[key]) for key, _ in diag_sets] == [437, 205, 97, 253]
    print(json.dumps({"status": "pass", "open_source_rows": 173, "open_questions": 28, "ri05_dispositions": 4, "proposition_rows": 182, "ri05_qualified_propositions": len(PROP_NOTES), "diag_counts": [437, 205, 97, 253], "comparison_optional_field_groups": len(leaves), "all_previous_json_row_fields_and_csv_cells_preserved": True, "original_proposition_table_rows_preserved": True, "prior_blank_annotation_template_preserved": True, "empirical_questions_remain_open": True}, indent=2))


if __name__ == "__main__":
    main()
