"""Build RI-06 working chapters, supporting glossary and additive registers.

Previous editions are read-only inputs. Original proposition wording, table
rows, JSON row values, CSV cells and permanent identifiers are preserved.
The script records publication integrity; it does not validate an ontology,
an assessment or the organisational effects of a representation.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
from pathlib import Path

from build_ri04_register_update import export_csv, preserve_rows, replace_once, write_json

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / "content/research"
KNOWLEDGE = ROOT / "content/knowledge"
DOWNLOADS = ROOT / "downloads/research"
OUT = DOWNLOADS / "ri06"
DATE = "2026-12-28"
REVIEW = "/research/ri-06/review/"
SPEC = "/research/ri-06/representation-specification/"
STUDY = "/research/ri-06/study-design/"
SOURCES = "/research/ri-06/sources/"
RECORD = "/research/ri-06/publication-record/"
TEMPLATE = "/downloads/research/ri06/OIBOK-RI06-Representation-Evaluation-Template-v0.1-2026-12-28.json"
EMPIRICAL = "Open - no empirical closure or independent OIBOK field validation established"
CLAIM_SOURCES = {
    "RI06-CL01": ["RI06-F01", "RI06-R01"],
    "RI06-CL02": ["RI06-F03"],
    "RI06-CL03": ["RI06-F05", "RI06-F07"],
    "RI06-CL04": ["RI06-F04", "RI06-F06", "RI06-F08"],
    "RI06-CL05": ["RI06-F02", "RI06-R02"],
    "RI06-CL10": ["RI06-F03", "RI06-F04", "RI06-F06"],
    "RI06-CL12": [],
}


def source_ids(claims):
    return list(dict.fromkeys(source for claim in claims for source in CLAIM_SOURCES[claim]))


def note(qualification, claims, inference, role="Conceptual or standards contribution and separately labelled OIBOK evaluation proposal"):
    return {"qualification": qualification, "claims": claims, "role": role, "inference": inference}


PROP_NOTES = {
    "OI-PROP-CTX-001": note(
        "A shared label is insufficient when the parties attach different applicability conditions, time references or consequences. State the work question and intended meaning, then check the relevant distinctions in actual or reserved cases. A conceptual vocabulary does not establish that participants interpret or enact it alike.",
        ["RI06-CL01", "RI06-CL05", "RI06-CL10"],
        "Specify a purpose-bound representation and inspect the remaining differences; no universal organisational ontology or demonstrated improvement follows."),
    "OI-PROP-CTX-005": note(
        "Keep the period when a rule or relationship applies separate from when its claim was recorded, inspected or superseded. Organisational membership, a policy version and a decision-time assertion can change independently. RI-06's time fields are candidate recording conventions, not evidence that historical truth has been recovered.",
        ["RI06-CL02", "RI06-CL04", "RI06-CL10", "RI06-CL12"],
        "Test whether current and historical cases select the appropriate evidence; do not infer continuing validity from an unchanged identifier."),
    "OI-PROP-CTX-006": note(
        "A provenance vocabulary can describe origins, derivations and responsible agents. The existence of a provenance relation does not establish source accuracy, trustworthy transformation or permission to reuse it. Preserve the inspected source, version, transformation and unresolved conflict alongside the assertion.",
        ["RI06-CL04", "RI06-CL10"],
        "Use provenance for traceability and review. Neither a standards-compliant record nor an implementation report validates the represented claim."),
    "OI-PROP-CTX-007": note(
        "An ontology makes selected concepts and relationships explicit for a declared purpose. Competency questions bound what it is intended to answer; they cannot certify complete situated understanding. Keep unknowns, exceptions and conditions requiring an experienced person visible.",
        ["RI06-CL01", "RI06-CL05", "RI06-CL12"],
        "Represent useful distinctions while testing where users need practice or expertise; no complete capture of tacit context is established."),
    "OI-PROP-CTX-009": note(
        "Represented membership, role, reporting line or a logical classification does not grant decision or action rights. The ORG vocabulary describes organisational structure and can be extended; it is not an operational authorisation mechanism. State the actual delegation, scope, time and conditions separately.",
        ["RI06-CL02", "RI06-CL03", "RI06-CL10"],
        "Use the representation to locate and check applicable authority; obtain permission from the authorised source rather than from graph reachability or a successful inference."),
    "OI-PROP-CTX-010": note(
        "Logical consistency, conformance to a validation shape and empirical accuracy answer different questions. A coherent graph can contain outdated, contested or unsupported assertions. Preserve competing accounts and the route for challenge instead of resolving every difference through an identity assertion.",
        ["RI06-CL03", "RI06-CL04", "RI06-CL10"],
        "Report the named technical check and remaining factual or normative disagreement separately; passing a check is not truth or acceptance."),
    "OI-PROP-CTX-013": note(
        "Mapping vocabularies can support exchange while preserving local distinctions. SKOS mapping relations have specified meanings; they are not interchangeable with entity identity or permission to act. Where differences involve interests or consequences, a mapping alone may not resolve the practical boundary.",
        ["RI06-CL04", "RI06-CL05"],
        "Test compatible interpretation and action at the selected boundary, including disputed cases; do not require universal vocabulary or infer consensus from a mapping."),
    "OI-PROP-CTX-014": note(
        "Reduced repeated discovery is an empirical benefit to test, not a result established by having more represented relationships. A fair comparison includes source preparation, modelling, mapping, checking, correction and later maintenance, as well as user effort and useful answers.",
        ["RI06-CL01", "RI06-CL12"],
        "Compare declared work questions against current practice and a credible simpler option. Technical query success alone cannot establish net organisational value.",
        "Purpose-bound design rationale and candidate comparative evaluation; no causal effect supplied"),
    "OI-PROP-KNW-001": note(
        "Accessible records, inspectable semantics, usable knowledge and sustained organisational capability require different observations. A representation can improve discoverability while leaving interpretation, authority, expert access or downstream action unresolved.",
        ["RI06-CL01", "RI06-CL05", "RI06-CL12"],
        "Observe who can answer the relevant question and use the answer under declared conditions; do not treat ontology coverage as available expertise."),
    "OI-PROP-KNW-005": note(
        "A model of organisational activities and roles remains a representation of selected commitments. Demonstrating that it contains the expected concepts or answers its development questions does not demonstrate that the organisation can perform the work repeatedly.",
        ["RI06-CL01", "RI06-CL02", "RI06-CL05", "RI06-CL12"],
        "Separate representational adequacy, task use and recurring work performance; require evidence at the level and horizon of the claimed capability."),
    "OI-PROP-KNW-006": note(
        "Formalisation should state its scope, deliberate omissions, disputed meanings and referral conditions. The Enterprise Ontology and boundary-knowledge literature inform representation and exchange; they do not establish that a model replaces local expertise or captures all organisational knowing.",
        ["RI06-CL01", "RI06-CL05"],
        "Retain access to expert practice and test consequences of omissions. Treat completeness as relative to declared questions and evidence, never to the whole organisation."),
    "OI-PROP-KNW-007": note(
        "Syntactically transferable records may retain different meanings, interests or consequences in the receiving context. Reuse and mapping need examination of the receiving work, not only agreement on a file format or shared term.",
        ["RI06-CL04", "RI06-CL05", "RI06-CL12"],
        "Assess receiving users' interpretation and accepted work with relevant local distinctions intact; no general causal benefit of standardisation is inferred."),
    "OI-PROP-KNW-011": note(
        "Query answers and inferred classifications are outputs of stated data, mappings and semantics. They can assist retrieval and checking while leaving factual verification, authority, uncertainty and judgement to additional processes. An absent graph assertion must be interpreted under the declared completeness assumptions.",
        ["RI06-CL03", "RI06-CL04", "RI06-CL12"],
        "Report correctness against independent source evidence and the intended use, including unanswered cases; do not turn a reasoner's answer into expert endorsement."),
    "OI-PROP-COO-008": note(
        "A shared representation needs clear meanings, applicable versions and accountable update arrangements at the handoff. Representing a work state is separate from receiving acceptance or current permission. Test behaviour after a relevant rule, owner or mapping changes.",
        ["RI06-CL02", "RI06-CL04", "RI06-CL10", "RI06-CL12"],
        "Observe reconstruction, correction and downstream use. Neither a single database nor a consistent graph establishes coordinated action."),
    "OI-PROP-COO-010": note(
        "Compatible views may preserve different disciplinary concepts while agreeing on what must pass across a boundary. Standardised mappings express chosen relationships; their adequacy for joint work requires checking with the people and evidence affected.",
        ["RI06-CL04", "RI06-CL05"],
        "Preserve local distinctions that matter and test their translation in contrasting cases; a mapping does not establish uniform interpretation or settled interests."),
    "OI-PROP-COO-011": note(
        "Where a boundary includes novelty, differing interests or consequential choices, adding a common syntax or ontology may leave the central coordination problem unresolved. Explicit representation can support inquiry and negotiation, but technical semantics do not determine legitimate commitments.",
        ["RI06-CL02", "RI06-CL05", "RI06-CL12"],
        "Compare representation changes with changes in practice, incentives, access or authority and disclose bundles. No ontology-only causal effect is established."),
}

OPEN_NOTES = {
    "004": ("RI-06 distinguishes technical interoperability, compatible interpretation and an accepted organisational transition. Formal relationships and common identifiers do not establish the distinctiveness or practical value of Connection Quality.", "Compare selected transition observations with established coordination and integration measures; test incremental usefulness without a universal score.", ["RI06-CL04", "RI06-CL05", "RI06-CL12"]),
    "011": ("A graph, ontology, vocabulary or passing competency question is an artefact or technical observation. It does not itself demonstrate enacted capability, legitimate authority, useful work or persistence.", "Specify separate artefact, task, transition, outcome and persistence observations and investigate whether simpler records explain the result sufficiently.", ["RI06-CL01", "RI06-CL03", "RI06-CL12"]),
    "014": ("RI-06's comparative design separates representational changes from simultaneous changes in sources, prompts, support or workflow. Technical correctness and user task gains do not automatically identify an ontology-specific causal effect or organisation-level benefit.", "Use credible simpler alternatives, prespecified independent criteria, appropriate allocation and analysis units, uncertainty, cost and later observation; label descriptive and causal claims separately.", ["RI06-CL01", "RI06-CL12"]),
    "016": ("A shared vocabulary can encode whose categories and interests are treated as authoritative. Formal consistency does not resolve contested meaning or determine whose consequences matter. RI-06 retains dissent and omissions as matters for review.", "Include affected users and recipients, record who may change definitions and mappings, and compare excluded perspectives and burdens in actual work.", ["RI06-CL04", "RI06-CL05", "RI06-CL10", "RI06-CL12"]),
    "017": ("Organisational roles and membership can be represented without establishing action authority. A shape, inference or mapping does not constitute permission, accountable review or an accepted commitment.", "Trace the actual delegation and enforceable controls, including scope, effective period, exceptions, appeal and correction; test separately whether the representation helps users locate them.", ["RI06-CL02", "RI06-CL03", "RI06-CL10", "RI06-CL12"]),
    "019": ("Purpose-bound competency questions make selected representation requirements explicit while leaving tacit, situated and contested aspects visible. The candidate specification describes a research aid; it is neither a complete organisational ontology nor evidence that expertise has been captured.", "Combine intended-user and domain review with reserved cases, observation of expert referral and inquiry into omissions. Compare simpler arrangements and investigate usefulness in changing contexts.", ["RI06-CL01", "RI06-CL05", "RI06-CL12"]),
    "020": ("Provenance can retain assertion origin and transformation, while current interpretations and reconstructed histories remain distinct from the earlier evidence. Recorded attribution does not establish factual accuracy or the neutrality of the official account.", "Preserve applicable and recording times, source versions, competing accounts and decision-time references; study how later users reconstruct and contest cases.", ["RI06-CL04", "RI06-CL10", "RI06-CL12"]),
    "021": ("A changed representation, a superseded source and changed practice are different events. Retiring a mapping or updating a graph does not establish that obsolete guidance stopped influencing work or that responsible historical access remains possible.", "Follow change impact across records, queries, instructions and affected work; observe migration, correction, later use and access to needed history while retaining the existing distinctions among deletion, supersession and unlearning.", ["RI06-CL04", "RI06-CL10", "RI06-CL12"]),
    "028": ("RI-06 contributes a staged representation-evaluation proposal within the existing empirical programme. Its scope, comparisons and blank record are proposed conventions, not observations or a validated assessment.", "Obtain independent review and intended-user pretesting, then conduct feasible comparisons with held-out work, full effort, affected groups, change and later use. Test OIBOK's added value against simpler alternatives before broader claims.", ["RI06-CL01", "RI06-CL05", "RI06-CL12"]),
}

ROLE_GUIDANCE = {
    "DCE": "Observe a person or organisational unit locating, interpreting, challenging and using relevant meaning in a declared case. A populated graph or fluent answer is not that behaviour.",
    "PCE": "Record the actual modelling, mapping, review, validation, correction and update processes. A documented process or technical pass does not establish its enactment or causal effect.",
    "TCE": "Check the meaning, applicable version, authority and acceptance carried across the boundary. Successful exchange of a record is not evidence that the receiver can continue correctly.",
    "ENC": "Record source access, vocabulary, ontology, schema, tools, expertise and maintenance capacity as enabling conditions. Distinguish availability from usable knowledge and sustained capability.",
    "GVE": "Locate the authorised owner of definitions, mappings and consequential action. Keep represented roles, actual delegation, affected interests and the route for contest separate.",
    "OCE": "Use independently specified task and recipient criteria, a credible simpler comparator, declared denominators and horizon. Include construction, checking, correction, migration and upkeep costs.",
    "RSE": "Retain incorrect mappings, unsupported or stale assertions, false completeness, excluded perspectives and unresolved contradictions. A constraint failure and a harmful action are different observations.",
    "LAE": "Observe whether corrections reach later work, changed rules and new users with the required support. A new ontology version, stored lesson or planned retest is not persistent learning.",
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def header(text, old, new, current, prior="RI-05"):
    text = replace_once(text, f"**Version:** {old}  ", f"**Version:** {new}  ")
    text = re.sub(r"^\*\*Status:\*\* .+$", "**Status:** Working research edition - RI-06 update  ", text, count=1, flags=re.M)
    marker = f"## {prior} working-edition record"
    return replace_once(text, marker, current + "\n\n---\n\n" + marker + " (preserved history)")


def history(text, old, new, description):
    matches = re.findall(r"^\| " + re.escape(old) + r" \| 28 December 2026 \|.*$", text, flags=re.M)
    assert len(matches) == 1, (old, len(matches))
    return replace_once(text, matches[0], matches[0] + f"\n| {new} | 28 December 2026 | {description} |")


def inventory(text, start, stop, old, new):
    a, b = text.index(start), text.index(stop)
    return text[:a] + text[a:b].replace(f"-v{old}.", f"-v{new}.") + text[b:]


def metadata(data, old, new):
    data["metadata"].update({"version": new, "previous_component_version": old, "publication_status": "Working research edition - RI-06 update", "date": DATE, "ri06_review_route": REVIEW, "ri06_specification_route": SPEC, "ri06_study_route": STUDY, "ri06_publication_record_route": RECORD, "ri06_evidence_package_version": "0.1", "ri06_field_policy": "All previous row fields and values remain unchanged. Additive qualifications and optional role guidance do not change evidence grades, establish a new core construct, validate an instrument or close an empirical question."})


def build_registers():
    old_open = json.loads((DOWNLOADS / "Project-OI-BOK-OPEN-001-Complete-Register-v0.7.json").read_text())
    opened = copy.deepcopy(old_open)
    metadata(opened, "0.7", "0.8")
    fields = ["ri06_working_disposition", "ri06_disposition_date", "ri06_remaining_question", "ri06_empirical_status", "ri06_claim_ids", "ri06_source_records", "ri06_review_route", "ri06_specification_route", "ri06_study_route"]
    for row in opened["integrated_open_questions"]:
        row.update({key: "" for key in fields})
        suffix = row["integrated_question_id"].rsplit("-", 1)[-1]
        if suffix in OPEN_NOTES:
            qualification, remaining, claims = OPEN_NOTES[suffix]
            row.update(dict(zip(fields, [qualification, DATE, remaining, EMPIRICAL, "; ".join(claims), "; ".join(source_ids(claims)), REVIEW, SPEC, STUDY], strict=True)))
    opened["metadata"]["ri06_disposition_ids"] = ["OI-OPEN-IQ-" + key for key in OPEN_NOTES]
    for key, filename in [("source_open_items", "Source-Open-Item-Register"), ("integrated_open_questions", "Integrated-Open-Question-Register")]:
        preserve_rows(old_open[key], opened[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-OPEN-001-{filename}-v0.7.csv", DOWNLOADS / f"Project-OI-BOK-OPEN-001-{filename}-v0.8.csv", opened[key])
    write_json(DOWNLOADS / "Project-OI-BOK-OPEN-001-Complete-Register-v0.8.json", opened)
    p = RESEARCH / "Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.7.md"
    text = header(p.read_text(), "0.7", "0.8", f"""## RI-06 working-edition record

This full v0.8 working edition adds nine dated representation and interoperability dispositions: IQ-004, 011, 014, 016, 017, 019, 020, 021 and 028. All 173 source items, 28 integrated questions, original wording, status, priorities, minimum-evidence requirements and prior dispositions remain preserved. Every empirical question remains open.

Read the [RI-06 review]({REVIEW}), [candidate representation specification]({SPEC}), [proposed study]({STUDY}) and [publication record]({RECORD}). Supporting technical vocabulary is scoped in the [working glossary](/knowledge/glossary/working/). It does not add to the 47 preserved TRACE constructs. Current v0.8 inventories add claim/source traces; references to earlier editions in preserved records retain their historical scope.""")
    text = history(text, "0.7", "0.8", "RI-06 working edition: nine additive representation dispositions; no empirical closure.")
    for suffix, (qualification, remaining, claims) in OPEN_NOTES.items():
        match = re.search(r"(^#### OI-OPEN-IQ-" + suffix + r"\b[\s\S]*?)(?=^#{2,4} |\Z)", text, re.M)
        assert match, suffix
        addition = f"\n\n**RI-06 working disposition, 28 December 2026. Empirical status remains open.** {qualification}\n\n**Still required:** {remaining}\n\n**Evidence trace:** {', '.join(claims)}. Source records: {', '.join(source_ids(claims)) or 'OIBOK evaluation proposal; no new empirical source'}. Source roles and access limits are in the [RI-06 review]({REVIEW}) and [source appraisals]({SOURCES}).\n\n"
        text = text[:match.start()] + match.group(1).rstrip() + addition + text[match.end():]
    text = text.replace("Current working directions are in the v0.7 CSV/JSON inventories (§18), which retain original fields and add dated RI-01 through RI-05 dispositions.", "Current working directions are in the v0.8 CSV/JSON inventories (§18), which retain original fields and add dated RI-01 through RI-06 dispositions.")
    text = replace_once(text, "The current v0.7 working inventories contain 173 original source open items and 28 integrated questions. Every earlier row field and value is preserved. Additive RI-05 fields carry four human-AI dispositions with local claim IDs, source records and remaining questions. Earlier RI-01 through RI-04 dispositions remain intact. Source wording, status fields and minimum-evidence requirements are unchanged. Blank RI-05 fields mean no note in this stream, not empirical resolution.", "The current v0.8 working inventories contain 173 original source open items and 28 integrated questions. Every earlier row field and value is preserved. Nine additive RI-06 dispositions carry local claim IDs, source records and remaining questions. Earlier RI-01 through RI-05 fields remain intact. Original wording, status and minimum-evidence requirements are unchanged. Blank RI-06 fields mean no note in this stream, not empirical resolution.")
    text = inventory(text, "## 18. Machine-Readable Artefacts", "## 19. Historical First-Release Workflow", "0.7", "0.8")
    p.with_name(p.name.replace("v0.7", "v0.8")).write_text(text)

    old_trace = json.loads((DOWNLOADS / "Project-OI-BOK-TRACE-001-Complete-Register-v0.6.json").read_text())
    trace = copy.deepcopy(old_trace)
    metadata(trace, "0.6", "0.7")
    fields = ["ri06_editorial_qualification", "ri06_evidence_role", "ri06_claim_ids", "ri06_source_records", "ri06_source_scope", "ri06_permitted_inference", "ri06_qualification_date", "ri06_review_route", "ri06_empirical_status"]
    scope = "RI-06 v0.1 conceptual and standards sources, with OIBOK's candidate evaluation design. Repeated sources are not independent samples. Source access and inference remain as appraised; no evidence-grade upgrade."
    for row in trace["propositions"]:
        row.update({key: "" for key in fields})
        if row["proposition_id"] in PROP_NOTES:
            item = PROP_NOTES[row["proposition_id"]]
            row.update(dict(zip(fields, [item["qualification"], item["role"], "; ".join(item["claims"]), "; ".join(source_ids(item["claims"])), scope, item["inference"], DATE, REVIEW, EMPIRICAL], strict=True)))
    trace["metadata"]["ri06_qualified_propositions"] = list(PROP_NOTES)
    trace_sets = [("integrated_stages", "Integrated-Stage-Register"), ("chapters", "Chapter-Trace-Register"), ("process_stages", "Process-Stage-Register"), ("transitions", "Transition-Register"), ("constructs", "Construct-Trace-Register"), ("propositions", "Proposition-Trace-Matrix")]
    for key, filename in trace_sets:
        preserve_rows(old_trace[key], trace[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-TRACE-001-{filename}-v0.6.csv", DOWNLOADS / f"Project-OI-BOK-TRACE-001-{filename}-v0.7.csv", trace[key])
    write_json(DOWNLOADS / "Project-OI-BOK-TRACE-001-Complete-Register-v0.7.json", trace)
    qualifications = """**RI-06 editorial qualifications, 28 December 2026.** These notes supplement preserved statements and earlier qualifications. Every original proposition, identifier, evidence class, confidence, disposition and validation code remains unchanged. RI06-CL identifiers are local review claims, not new permanent propositions.

These annotations use conceptual sources, technical standards and OIBOK's candidate evaluation design. They do not claim an independently estimated ontology effect. The same source can inform several notes without becoming several independent confirmations. Source findings, design choices and normative authority requirements retain separate roles.

"""
    for prop_id, item in PROP_NOTES.items():
        qualifications += f"**{prop_id}.** {item['qualification']}\n\n**Evidence role and trace:** {item['role']}. Claims: {', '.join(item['claims'])}. Sources: {', '.join(source_ids(item['claims']))}.\n\n**Permitted inference:** {item['inference']}\n\n"
    qualifications += f"Read the [review]({REVIEW}), [source appraisals]({SOURCES}), [candidate specification]({SPEC}), [proposed study]({STUDY}) and [publication record]({RECORD}). Matching annotations appear in the [TRACE 0.7 proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.7.csv). All questions about independent OIBOK validity remain open.\n\n---\n\n"
    p = RESEARCH / "Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.6.md"
    old_text = p.read_text()
    text = header(old_text, "0.6", "0.7", f"""## RI-06 working-edition record

This full v0.7 working edition adds 16 representation and interoperability qualifications in §9.11. The 182 original proposition rows, 87 evidence anchors, historical classifications, confidence, dispositions and validation codes remain unchanged. Prior research qualifications are preserved.

The [RI-06 review]({REVIEW}) and [publication decisions]({RECORD}) establish the bounded editorial scope. Matching TRACE 0.7 fields record known conceptual/standards sources, local claim IDs and permitted inference. Technical supporting definitions do not create a core capability, permanent proposition or empirical validation result.""")
    text = history(text, "0.6", "0.7", "RI-06 working edition: 16 additive representation qualifications; source propositions and grades preserved.")
    text = replace_once(text, "## 10. High-Priority Review Sets", "### 9.11 RI-06 Representation and Interoperability Qualifications\n\n" + qualifications + "## 10. High-Priority Review Sets")
    rows = lambda t: re.findall(r"^\| OI-PROP-[A-Z]+-\d+ \|.*$", t, re.M)
    assert len(rows(old_text)) == 182 and rows(old_text) == rows(text)
    p.with_name(p.name.replace("v0.6", "v0.7")).write_text(text)
    p = RESEARCH / "Project-OI-BOK-TRACE-001-Cross-Chapter-Traceability-Matrix-v0.6.md"
    text = header(p.read_text(), "0.6", "0.7", f"""## RI-06 working-edition record

This full v0.7 working edition adds 16 dated representation qualifications in §7.7 and matching fields in the proposition matrix. Every prior row field, source statement, semantic owner, classification, validation code and research annotation remains intact. Counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.

The [review]({REVIEW}), [candidate specification]({SPEC}) and [publication record]({RECORD}) retain the limits of technical and conceptual evidence. The [working glossary](/knowledge/glossary/working/) adds supporting vocabulary without extending the 47-row core construct inventory. No universal ontology, formal validation of the OIBOK architecture or field result is supplied.""")
    text = text.replace("**Update disposition:** RI-05 editorial record; earlier updates and first-release gates remain historical context", "**Update disposition:** RI-06 editorial record; earlier updates and first-release gates remain historical context")
    text = history(text, "0.6", "0.7", "RI-06 working edition: 16 additive representation qualifications and source traces; earlier values preserved.")
    text = replace_once(text, "## 8. Construct Trace", "### 7.7 RI-06 Representation and Interoperability Qualifications\n\n" + qualifications + "## 8. Construct Trace")
    text = replace_once(text, "The current v0.6 working inventories retain every earlier field, value and stable ID, including previous research qualifications and family provenance. Additive RI-05 fields qualify 13 existing propositions with claims, sources, report-version scope, sample lineage and permitted inference. Blank RI-05 fields mean no note in this stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.", "The current v0.7 working inventories retain every earlier field, value and stable ID, including prior research qualifications and family provenance. Additive RI-06 fields qualify 16 existing propositions with claims, known conceptual/standards sources and permitted inference. Blank RI-06 fields mean no note in this stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.")
    text = inventory(text, "## 15. Machine-Readable Artefacts", "## 16. Historical First-Release Workflow", "0.6", "0.7")
    p.with_name(p.name.replace("v0.6", "v0.7")).write_text(text)

    old_diag = json.loads((DOWNLOADS / "Project-OI-BOK-DIAG-001-Complete-Register-v0.5.json").read_text())
    diag = copy.deepcopy(old_diag)
    metadata(diag, "0.5", "0.6")
    for row in diag["indicators"]:
        row.update({"ri06_optional_representation_record": TEMPLATE, "ri06_representation_guidance": ROLE_GUIDANCE[row["evidence_role"]], "ri06_guidance_date": DATE, "ri06_claim_ids": "RI06-CL12", "ri06_assessment_status": "Optional guidance only; no observation, outcome, score or capability judgement supplied"})
    diag["ri06_evidence_role_guidance"] = ROLE_GUIDANCE
    diag["ri06_optional_representation_record"] = {"template_route": TEMPLATE, "template_version": "0.1", "status": "Candidate recording aid for review and pretesting; no field observations or validated scale", "reuse": "Use only relevant fields in the existing case, context/knowledge and evaluation records; no new case identifier or required questionnaire.", "specification_route": SPEC, "claim_ids": ["RI06-CL12"]}
    diag_sets = [("failure_modes", "Failure-Mode-Register"), ("quality_dimensions", "Quality-Dimension-Register"), ("indicator_groups", "Indicator-Group-Register"), ("indicators", "Indicator-Register")]
    for key, filename in diag_sets:
        preserve_rows(old_diag[key], diag[key])
        export_csv(DOWNLOADS / f"Project-OI-BOK-DIAG-001-{filename}-v0.5.csv", DOWNLOADS / f"Project-OI-BOK-DIAG-001-{filename}-v0.6.csv", diag[key])
    for key in old_diag:
        if key != "metadata" and key not in {k for k, _ in diag_sets}: assert diag[key] == old_diag[key], key
    write_json(DOWNLOADS / "Project-OI-BOK-DIAG-001-Complete-Register-v0.6.json", diag)
    p = RESEARCH / "Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.5.md"
    text = header(p.read_text(), "0.5", "0.6", f"""## RI-06 working-edition record

This full v0.6 working edition links the eight existing evidence roles to an optional representation-evaluation record (§14.3). It distinguishes technical artefacts and checks from enacted interpretation, accepted handoffs, authority, outcomes and later use. The guidance is a candidate research convention, not a new questionnaire, assessment or score.

All 437 failure modes, 205 quality dimensions, 97 indicator groups and 253 semantic indicators retain their original identifiers, wording, classifications, proxy cautions and previous research annotations. Prior blank templates and comparison records remain preserved. No source indicator or organisation has been reassessed.

The [RI-06 review]({REVIEW}), [candidate specification]({SPEC}) and [publication record]({RECORD}) explain the evidence boundaries and future validation requirements.""")
    text = history(text, "0.5", "0.6", "RI-06 working edition: optional representation-evaluation guidance for eight existing evidence roles; all prior rows preserved.")
    section = """### 14.3 RI-06 Representation Evaluation and Existing Evidence Roles

**Candidate convention, 28 December 2026.** Use the representation record when its fields can change a declared work decision. Link the existing case, source, comparison and outcome records. The optional guidance below does not require every indicator to be administered or a second questionnaire to be completed.

| Existing evidence role | Representation-evaluation guidance |
| --- | --- |
"""
    for role, guidance in ROLE_GUIDANCE.items(): section += f"| {role} | {guidance} |\n"
    section += f"""
Keep parse success, logical consistency, constraint conformance, source accuracy, permission and task usefulness separate. A competency question defines an intended answer requirement; a passed development question is not independent task or organisational validation. Report incomplete data and unexamined requirements as such.

The [candidate specification]({SPEC}) links requirements and assertions to sources, scope, time, ownership, local meanings and a comparison plan. The [optional template]({TEMPLATE}) contains blank observations; null means unspecified, not zero, success, absence or failure. Existing RI-04 and RI-05 records remain available and can be referenced instead of duplicated.

The [proposed study]({STUDY}) calls for independent review, pretesting and proportionate evaluation against credible simpler options. Include source preparation, construction, checking, corrections and upkeep, then observe whether changes reach later work. Claim trace: RI06-CL12, an OIBOK design proposal informed by the separately appraised sources, not an empirical result.

---

"""
    text = replace_once(text, "## 15. Weak Proxies That Should Not Be Treated as Proof of OI", section + "## 15. Weak Proxies That Should Not Be Treated as Proof of OI")
    text = replace_once(text, "The following v0.5 files accompany this working edition. Every earlier row field and value is retained, including the RI-02 correction and RI-04 annotations. Additive RI-05 indicator fields supply guidance and a link to the optional human-AI comparison record for the existing evidence role. Complete JSON preserves the earlier blank observation template and records the new template reference. No organisation or source indicator has been reassessed.", "The following v0.6 files accompany this working edition. Every earlier row field and value is retained, including the RI-02 correction and RI-04/RI-05 annotations. Additive RI-06 indicator fields supply role guidance and a link to the optional representation-evaluation record. The complete JSON preserves prior templates and records. No organisation or source indicator has been reassessed.")
    text = inventory(text, "## 20. Machine-Readable Register Fields", "## 21. Historical First-Release Workflow", "0.5", "0.6")
    text = replace_once(text, "## 21. Historical First-Release Workflow", f"- [RI-06 optional representation-evaluation record]({TEMPLATE})\n\n## 21. Historical First-Release Workflow")
    p.with_name(p.name.replace("v0.5", "v0.6")).write_text(text)
    assert len(opened["source_open_items"]) == 173 and len(opened["integrated_open_questions"]) == 28
    assert sum(bool(r["ri06_working_disposition"]) for r in opened["integrated_open_questions"]) == 9
    assert [len(trace[k]) for k, _ in trace_sets] == [11, 9, 103, 14, 47, 182]
    assert sum(bool(r["ri06_editorial_qualification"]) for r in trace["propositions"]) == 16
    assert [len(diag[k]) for k, _ in diag_sets] == [437, 205, 97, 253]
    return {"source_open_items": 173, "integrated_questions": 28, "ri06_dispositions": 9, "trace_counts": [11, 9, 103, 14, 47, 182], "qualified_propositions": 16, "diagnostic_counts": [437, 205, 97, 253], "existing_json_row_fields_and_csv_cells_preserved": True, "original_proposition_table_rows_preserved": True, "previous_optional_templates_preserved": True}


def current_chapter(text, old, new):
    text = replace_once(text, f"**Version:** {old}  ", f"**Version:** {new}  ")
    text = re.sub(r"^\*\*Status:\*\* .+$", "**Status:** Working research edition - RI-06 update  ", text, count=1, flags=re.M)
    text = re.sub(r"^\*\*Date:\*\* .+$", "**Date:** 28 December 2026  ", text, count=1, flags=re.M)
    return text


def build_chapters():
    p = KNOWLEDGE / "Project-OI-BOK-002-Organisational-Context-v0.3.md"
    old = p.read_text()
    text = current_chapter(old, "0.3", "0.4")
    text = replace_once(text, "**Canonical status:** Candidate, not yet canonical", "**Canonical status:** Working research edition; research release 1.0 remains the preserved baseline")
    intro = f"""## RI-06 working-edition record

This full v0.4 working edition preserves the Chapter 2 v0.3 research text and adds §4.10 on representation distinctions and §22.1 on purpose-bound semantics. The original 14 propositions, taxonomy status and source references remain intact. The additions consolidate existing Guide comparisons and supply a clearer research account; they do not publish a universal or validated organisational ontology.

Read the [RI-06 review]({REVIEW}), [candidate representation specification]({SPEC}), [working glossary](/knowledge/glossary/working/) and [publication decisions]({RECORD}). Conceptual arguments, technical standards, empirical task findings and OIBOK design choices retain different evidential roles. Independent human review and field validation remain outstanding.

| Version | Date | Disposition |
| --- | --- | --- |
| 0.3 | 15 August 2026 | Preserved Chapter 2 component of the OIBOK 1.0 research baseline. |
| 0.4 | 28 December 2026 | RI-06 working edition: representation distinctions and purpose-bound semantic governance; no changed original propositions or evidence grades. |

---

"""
    text = replace_once(text, "## 1. Purpose", intro + "## 1. Purpose")
    section = f"""### 4.10 RI-06 Update: Organisational Representations and Their Claims

**28 December 2026.** Organisational context can be represented through several overlapping forms. A glossary explains terms; a taxonomy organises categories; a schema specifies the structure and constraints of records; an ontology states selected concepts, relationships and commitments to meaning. A knowledge graph contains linked descriptions or assertions and may use an ontology. The implementation form does not determine whether the content is current, accurate or useful.

For RI-06, an **organisational ontology** is a purpose-bound explicit account of concepts and relationships relevant to organisational work, with enough definition and formalisation for its declared use. This supporting usage does not replace Organisational Context, Know, Shared State or the six operational capabilities. The chapter's 14 context dimensions remain a working taxonomy rather than a formally validated ontology.

Start from questions the work needs to answer. A competency question makes an intended requirement explicit, such as which policy applies to a case at a given time or which source establishes a role's delegated scope. Being able to answer the development questions establishes only the tested representational requirement. Reserved cases, independent evidence and observation of use are needed for stronger claims.

Keep three technical and epistemic checks distinct. Logical consistency concerns what can hold together under specified semantics. Data validation checks selected records against stated constraints and validation assumptions. Factual accuracy asks whether authoritative evidence supports a claim in the relevant case. An internally consistent and conforming representation can still be wrong or outdated. Missing data require an explicit interpretation; absence is not automatically evidence of falsity.

Source trace: RI06-CL01 (RI06-F01, RI06-R01) and RI06-CL03 (RI06-F05, RI06-F07). The [source appraisals]({SOURCES}) distinguish conceptual design, OWL semantics and SHACL validation from empirical organisational evaluation. The [candidate specification]({SPEC}) is OIBOK's proposed application, not a requirement to deploy RDF, OWL, SHACL or a graph database.

---

"""
    text = replace_once(text, "## 5. Context Changes Meaning", section + "## 5. Context Changes Meaning")
    section = f"""### 22.1 RI-06 Update: Meaning, Provenance and Authority in a Bounded View

**28 December 2026.** Shared meaning requires an account of what a statement concerns, the conditions under which it applies and the evidence that supports it. A representation can make those commitments inspectable without making every team use the same vocabulary or resolving every legitimate difference.

The [candidate representation specification]({SPEC}) proposes linking the case or work question, defined concepts, relevant relationships, source versions, applicable and recording times, interpretation status, accountable owner and unresolved disagreement. These fields are optional research conventions selected for the intended decision. Reuse controlled source references and existing case identifiers rather than creating a complete duplicate of organisational records.

Mapping two concepts can support exchange without establishing that their instances are identical. Record the meaning of the chosen mapping and the conditions under which users may rely on it. Provenance can describe an assertion's origin and transformation while leaving its truth, current applicability and permission unresolved. A membership or role in a structural model also does not grant action authority; that must come from the organisation's actual delegation and controls.

When a policy, role or source changes, trace the affected assertions, mappings and work questions. Keep a versioned correction and identify which later cases require retesting. Retain contested claims and local distinctions that affect action, and route unresolved interpretation to the relevant expertise or decision owner. Include the effort to create, inspect, repair and maintain this account in any comparison with simpler records.

This develops CTX-005, CTX-006, CTX-009, CTX-010 and CTX-013 as dated guidance without changing their original statements. Source trace: RI06-CL02 (RI06-F03), RI06-CL04 (RI06-F04, RI06-F06, RI06-F08), RI06-CL05 (RI06-F02, RI06-R02), RI06-CL10 and the OIBOK design claim RI06-CL12. The [review]({REVIEW}) and [proposed study]({STUDY}) retain the distinction between a technical representation and demonstrated organisational benefit.

---

"""
    text = replace_once(text, "## 23. SMB Context", section + "## 23. SMB Context")
    old_props = old[old.index("## 24. Project OI Propositions"):old.index("## 25. Observable Indicators")]
    assert old_props == text[text.index("## 24. Project OI Propositions"):text.index("## 25. Observable Indicators")]
    p.with_name(p.name.replace("v0.3", "v0.4")).write_text(text)

    p = KNOWLEDGE / "Project-OI-BOK-003-Knowledge-and-Expertise-v0.5.md"
    old = p.read_text()
    text = current_chapter(old, "0.5", "0.6")
    text = replace_once(text, "**Edition basis:** Full version 0.4 chapter with a targeted RI-05 addition in §18.7", "**Edition basis:** Full version 0.5 chapter with RI-06 additions in §16.1 and §16.2")
    text = replace_once(text, "This v0.5 edition retains", "## RI-05 edition basis (preserved history)\n\nThis v0.5 edition retains")
    intro = f"""## RI-06 working-edition record

This v0.6 working edition adds §16.1 on semantic interoperability in use and §16.2 on comparing what a representation contributes. It retains the earlier text, RI-01 and RI-05 additions, original 16 propositions and evidence classifications. The new material develops existing limits on codification, knowledge transfer and retrieval.

The [RI-06 review]({REVIEW}), [candidate representation specification]({SPEC}) and [publication record]({RECORD}) state the source roles and inference limits. Standards and conceptual models can inform technical choices without establishing the quality of later decisions or persistent organisational capability. Independent human methodological review and field evaluation remain outstanding.

---

"""
    text = replace_once(text, "## RI-05 edition basis (preserved history)", intro + "## RI-05 edition basis (preserved history)")
    section = f"""### 16.1 RI-06 Update: Semantic Interoperability in Use

**28 December 2026.** Exchanging a readable record, interpreting its meaning compatibly and continuing the receiving work are distinct achievements. A common vocabulary or formal mapping may help the first two while leaving expertise, interests, timing, power or legitimate authority unresolved.

The Enterprise Ontology provides a precedent for making enterprise concepts explicit for exchange. Carlile's account of knowledge boundaries explains why novelty and differences in meaning or interests can require more than transfer. Neither source supplies a universal vocabulary that makes every organisational boundary work. The practical question is which distinctions the particular handoff needs to preserve and how participants can identify and resolve the remaining gap.

Use a concrete case to examine the sender's claim, the receiver's interpretation, the authoritative source, relevant local meaning and the next permitted action. Preserve an unresolved difference when collapsing it would conceal a material consequence. A mapping is a recorded relationship with a stated meaning, not a declaration that all contexts, entities or interests are identical.

Source trace: RI06-CL04 (RI06-F04, RI06-F06, RI06-F08) and RI06-CL05 (RI06-F02, RI06-R02). The [review]({REVIEW}) separates source findings and concepts from OIBOK's proposed handoff observations. This qualification informs KNW-007 and COO-010/011 without changing their original evidence grades.

### 16.2 RI-06 Update: Compare What the Representation Contributes

**28 December 2026.** Define the consequential question and acceptable answer before increasing formalisation. Compare current records, a credible simpler vocabulary or schema and the proposed richer representation. Where a component claim matters, keep source access, instructions, output requirements, assistance and time comparable while varying that component. If several elements change together, attribute the result to the bundle unless the design supports a narrower conclusion.

Check technical conformance separately from source accuracy, applicable authority and usefulness. Reserve work cases that did not shape the model; include an important exception or changed rule where relevant. Ask a suitable user who did not build the representation to complete the intended work, with ordinary support specified. Record unanswered questions, incorrect or obsolete relationships, expert referrals, correction effort and the recipient's result. A case used for repair becomes development material for the next test.

Include source preparation, construction, mapping, review, correction, migration and maintenance, as well as technology charges and effort transferred to colleagues. Observe whether a correction reaches later cases and whether a different user can still work effectively. If a simpler arrangement supports the selected work adequately at lower cost, the richer representation needs a further purpose-specific justification.

These are proposed research and practice conventions under RI06-CL12. They consolidate the Guide's earlier component and reserved-case comparisons. The [candidate specification]({SPEC}) and [proposed study]({STUDY}) specify stronger evaluation. No ontology benchmark, graph size or completed checklist establishes expertise, an ontology-specific causal effect or durable organisational intelligence.

---

"""
    text = replace_once(text, "## 17. AI Changes the Distribution of Expertise", section + "## 17. AI Changes the Distribution of Expertise")
    text = history(text, "0.5", "0.6", "RI-06 working edition: §16.1 semantic interoperability and §16.2 comparative representation utility; original propositions retained.")
    start, stop = "## 24. Project OI Propositions", "## 25. Observable Indicators"
    assert old[old.index(start):old.index(stop)] == text[text.index(start):text.index(stop)]
    p.with_name(p.name.replace("v0.5", "v0.6")).write_text(text)

    p = KNOWLEDGE / "Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.8.md"
    old = p.read_text()
    text = current_chapter(old, "0.8", "0.9")
    intro = f"""## RI-06 working-edition record

This full v0.9 working edition adds §29.9 on representation and interoperability research. It connects the new review and candidate specification to the existing comparative, measurement and longitudinal programme. It preserves all earlier research additions, the three transformations, six operational capabilities, Contextualise's connective status, OI-IP-001 through OI-IP-011 and OI-IP-010's normative ownership.

The [RI-06 review]({REVIEW}) distinguishes technical semantics, representational adequacy, task use and organisational outcomes. The [candidate specification]({SPEC}) and [proposed study]({STUDY}) give a testable research design without creating a universal ontology, new core capability or validated assessment. The [publication record]({RECORD}) identifies the accepted working changes. Independent human review and field validation remain outstanding.

---

"""
    text = replace_once(text, "## RI-05 working-edition record", intro + "## RI-05 working-edition record (preserved history)")
    text = history(text, "0.8", "0.9", "RI-06 working edition: §29.9 representation/interoperability comparisons, change and persistence; no new permanent propositions or evidence-grade changes.")
    section = f"""### 29.9 RI-06 Representation and Interoperability Studies

**28 December 2026.** Test the contribution of a representation to a declared organisational question, while keeping the level of inference explicit. A valid syntax, logically consistent ontology, conforming record or successful competency question demonstrates only its stated technical property. Useful work, accepted coordination, independent outcomes and persistent capability require additional evidence. The [RI-06 review]({REVIEW}) supplies the source appraisal; the [candidate specification]({SPEC}) is an OIBOK design proposal.

Begin with a purpose, organisational boundary, work question and reason the current arrangement is inadequate. State the represented concepts, source and mapping commitments, relevant time and authority, known omissions and who can challenge or change them. Compare a credible simpler arrangement before assuming that richer formalisation is required. Technical supporting terms in the [working glossary](/knowledge/glossary/working/) do not amend the six-capability architecture.

Separate four research tasks:

1. **Requirement and technical review.** Inspect definitions, competency questions, mappings, provenance and constraints. Record the semantics and validation assumptions used, including the treatment of missing facts. Check source accuracy, applicable time and authority separately.
2. **Reserved-case usefulness.** Evaluate cases not used for construction or tuning with declared output criteria, source evidence, assistance and user expertise. Include difficult, disputed and changed-rule cases. Record missing or wrong answers, correction and whole-work effort, not only query accuracy.
3. **Organisational comparison.** Use appropriate assignment and analysis units to compare accepted work, downstream consequences and costs. Avoid treating repeated questions from one user or case as independent organisational replications. A bundle that changes modelling, source quality, prompts and workflow does not isolate an ontology effect.
4. **Change and persistence.** Observe what happens when rules, owners, mappings or sources change and when another person continues the work. Include maintenance, migration, obsolete guidance, missed follow-up and affected groups. Continued access to a graph is not by itself evidence of learning or durable capability.

Retain the existing distinction between capability evidence and later outcomes. Normative requirements concerning legitimate authority, affected interests and contestability must not be inferred from a favourable technical result. A failure to demonstrate added value can justify simplifying or abandoning a representation for that purpose; it does not prove that ontologies are useless in every setting.

Use the [optional evaluation record]({TEMPLATE}) within existing case and evaluation records. The [study pathway]({STUDY}) keeps independent review, intended-user pretesting, feasibility, prospective comparison and replication as separate stages. The published design does not mean those stages have been conducted. Source trace: RI06-CL01 through CL05 and CL10, with RI06-CL12 for OIBOK's proposed evaluation; exact appraised source roles remain in the [source register]({SOURCES}).

---

"""
    match = re.search(r"^## 30\..+$", text, re.M)
    assert match
    text = text[:match.start()] + section + text[match.start():]
    a, b = "## 18. Integrated Higher-Order Proposition Architecture", "## 19. Evidence Architecture"
    assert old[old.index(a):old.index(b)] == text[text.index(a):text.index(b)]
    p.with_name(p.name.replace("v0.8", "v0.9")).write_text(text)
    return {"chapter_versions": {"2": "0.4", "3": "0.6", "10": "0.9"}, "chapter_2_and_3_original_proposition_sections_preserved": True, "chapter_10_integrated_proposition_section_preserved": True}


def build_glossary():
    p = RESEARCH / "Project-OI-BOK-GLO-001-Consolidated-Project-OI-Glossary-v0.2.md"
    old = p.read_text()
    text = current_chapter(old, "0.2", "0.3")
    text = replace_once(text, "**Entries:** 432", "**Entries:** 432 preserved research entries plus eight RI-06 supporting technical definitions (§17)")
    text = replace_once(text, "**Canonical status:** Candidate, not yet canonical", "**Canonical status:** Working research edition; original release 1.0 glossary remains preserved")
    text = replace_once(text, "**Finalisation gate:** OI-BOK-RELEASE-001", "**Baseline finalisation record:** OI-BOK-RELEASE-001; no complete OIBOK 1.1 release claimed")
    intro = f"""## RI-06 working-edition record

This full v0.3 working edition preserves the inherited glossary and adds eight supporting technical definitions in §17. These definitions clarify the RI-06 review and candidate specification; they are not eight new OIBOK core constructs or capabilities. The TRACE register's 47 original construct rows remain unchanged. Existing terms, definitions, semantic owners and status labels remain preserved.

The historical first-release wording below retains its original context. Current research remains a working synthesis with independent human review and field validation outstanding. The [RI-06 review]({REVIEW}), [source appraisals]({SOURCES}) and [publication record]({RECORD}) explain the new technical vocabulary and its scope.

| Version | Date | Disposition |
| --- | --- | --- |
| 0.2 | 15 August 2026 | Preserved glossary component of the OIBOK 1.0 research baseline; 432 entries. |
| 0.3 | 28 December 2026 | RI-06 working edition; eight explicitly supplemental technical definitions, without changes to inherited entries or core construct counts. |

---

"""
    text = replace_once(text, "## 1. Purpose", intro + "## 1. Purpose")
    additions = f"""

---

## 17. RI-06 Supporting Technical Vocabulary

**Status:** Supporting technical usage for the RI-06 working review, 28 December 2026. These are scoped definitions for reading and evaluation, not validated organisational constructs, a data schema, an implementation contract or a requirement to use a particular technology. Existing research glossary entries remain above. OIBOK's local usage is distinguished from the formal meanings of individual standards.

### Organisational Ontology

**Definition:** A purpose-bound explicit account of concepts and relationships relevant to organisational work, with enough definition and formalisation for its declared use. It can identify roles, activities, resources, states or commitments without representing all tacit knowledge or determining actual action authority.

**Semantic owner for this supporting usage:** OI-BOK-002, with OI-BOK-003 for use across knowledge boundaries. **Source trace:** RI06-CL01 (RI06-F01, RI06-R01) and RI06-CL05 (RI06-F02, RI06-R02). A local vocabulary may be useful without becoming a formally axiomatised ontology; the review states which meaning and implementation are being evaluated.

### Taxonomy

**Definition:** An organisation of categories, commonly through broader and narrower relationships, for a declared classification purpose. A taxonomy can be part of an ontology, but a category list or hierarchy alone does not supply all relationship semantics, constraints or intended uses.

**Semantic owner for this supporting usage:** OI-BOK-002. **Source trace:** RI06-CL01 and RI06-CL04. Chapter 2's context dimensions retain their status as a working taxonomy, not a validated ontology or mutually exclusive measurement model.

### Schema

**Definition:** A specification of how records or data are structured and constrained in a particular representation or system. A schema can express semantic choices, while its existence or conformance checks do not establish that real-world claims are accurate or that a proposed action is authorised.

**Semantic owner for this supporting usage:** OI-BOK-002. **Source trace:** RI06-CL03 and RI06-CL12. The term here is broader than one language or database's schema facility; technical validation rules must be identified explicitly.

### Knowledge Graph

**Definition:** A graph-based representation of linked descriptions or assertions about entities, concepts or relationships. It may use one or more ontologies and may contain uncertain, inferred, disputed or outdated claims. Calling it a knowledge graph does not establish knowledge quality or organisational capability.

**Semantic owner for this supporting usage:** OI-BOK-002, with OI-BOK-003 for organisational use. **Source trace:** RI06-CL03, RI06-CL04 and RI06-CL12. This is an OIBOK supporting convention for the review, not a universal technical definition or a preferred storage architecture.

### Competency Question

**Definition:** A question expressing something a representation is intended to be able to answer, used to make scope and requirements inspectable. It may be refined into formal queries and expected answers under stated data and assumptions.

**Semantic owner for this supporting usage:** OI-BOK-002. **Source trace:** RI06-CL01 (RI06-F01). A passed development question demonstrates the checked requirement only. It is separate from independent factual verification, useful action, outcome and field validation.

### Semantic Interoperability

**Definition:** The ability to exchange and interpret relevant meaning sufficiently compatibly for a declared use across people, groups or systems. This supporting usage distinguishes technical exchange, compatible interpretation and the receiving work's successful continuation. It permits legitimate local differences.

**Semantic owner for this supporting usage:** OI-BOK-003, with OI-BOK-005 for coordinated action. **Source trace:** RI06-CL04 (RI06-F04) and RI06-CL05 (RI06-F02, RI06-R02). A vocabulary mapping or accepted file format does not itself establish this organisational use condition.

### Logical Consistency

**Definition:** Whether represented statements can hold together under the stated formal semantics. What a consistency check establishes depends on the language, axioms, data and reasoning procedure examined.

**Semantic owner for this supporting usage:** OI-BOK-002. **Source trace:** RI06-CL03 (RI06-F05). Consistency does not establish empirical truth, source currentness, data completeness, legitimate authority or utility. Do not use the term as a general synonym for those claims.

### Data Validation

**Definition:** Checking selected data against specified requirements or constraints under an identified validation procedure. The result is relative to those requirements, the data included and the validation assumptions.

**Semantic owner for this supporting usage:** OI-BOK-002. **Source trace:** RI06-CL03 (RI06-F07). Conformance to a SHACL shape, for example, is distinct from OWL entailment, factual accuracy and organisational outcome validation. A passing result cannot certify requirements that were not tested.

### Application and distinction record

Use the terms above only when their distinction changes the inquiry. An ontology, schema and graph can overlap in implementation, so record the actual artefact, semantics, assertions and checks instead of assuming that a label identifies them. Provenance, source currentness, uncertainty, authority and contestability remain governed by their existing glossary meanings and owning chapters.

The [candidate specification]({SPEC}) links these distinctions to a bounded work question and optional record. The [proposed study]({STUDY}) separates technical checks, independent task use, organisational outcomes and later persistence. Definitions in this supplement do not close IQ-004, IQ-011, IQ-014, IQ-016, IQ-017, IQ-019, IQ-020, IQ-021 or IQ-028.
"""
    text += additions
    # The entire inherited glossary body, including its original 432 entries,
    # remains exact after the inserted working-edition record.
    assert old[old.index("## 1. Purpose"):] in text
    assert len(re.findall(r"^### (?:Organisational Ontology|Taxonomy|Schema|Knowledge Graph|Competency Question|Semantic Interoperability|Logical Consistency|Data Validation)$", text, re.M)) == 8
    p.with_name(p.name.replace("v0.2", "v0.3")).write_text(text)
    return {"glossary_version": "0.3", "inherited_glossary_body_preserved": True, "inherited_entries": 432, "supplemental_technical_definitions": 8, "new_core_constructs": 0}


def main():
    inputs = [KNOWLEDGE / n for n in ["Project-OI-BOK-002-Organisational-Context-v0.3.md", "Project-OI-BOK-003-Knowledge-and-Expertise-v0.5.md", "Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.8.md"]]
    for stem, version in [("OPEN", "0.7"), ("TRACE", "0.6"), ("DIAG", "0.5")]:
        inputs.extend(DOWNLOADS.glob(f"Project-OI-BOK-{stem}-001-*-v{version}.*"))
    for stem, version in [("OPEN", "0.7"), ("TRACE", "0.6"), ("DIAG", "0.5"), ("PROP", "0.6"), ("GLO", "0.2")]:
        inputs.extend(RESEARCH.glob(f"Project-OI-BOK-{stem}-001-*-v{version}.md"))
    before = {p: digest(p) for p in inputs}
    result = {"status": "pass", "date": DATE, "scope": "RI-06 chapter, glossary and additive-register publication integrity; no empirical validation"}
    result.update(build_registers())
    result.update(build_chapters())
    result.update(build_glossary())
    for p, value in before.items(): assert digest(p) == value, f"Read-only input changed: {p}"
    result["unchanged_input_files"] = len(before)
    result["source_claim_trace"] = CLAIM_SOURCES
    (OUT / "audit").mkdir(parents=True, exist_ok=True)
    write_json(OUT / "audit/ri06-integration-preservation.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
