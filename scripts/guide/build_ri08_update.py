"""Build additive RI-08 practitioner editions 0.7.13 from issued 0.7.12.

Use CODEX_PRIMARY_RUNTIME_PYTHON. Preserve issued paragraphs, native tables,
figures and styles; record exact current-edition substitutions. --render uses
the existing two-pass document renderer and refreshes linked contents pages.
The three content Markdown files are the source deliverables. Download
Markdown mirrors are intentionally outside this builder's ownership scope.
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

import build_editorial_update as editorial
import build_ri04_update as renderer
import build_ri05_update as previous
import build_readability_update as base
from build_adaptation_update import new_nodes
from build_evidence_watch_update import format_added_tables

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.13"
PREVIOUS_VERSION = "0.7.12"
DATE = "31 December 2026"
EDITION = "Capability Awareness and Gap Classification"
BOOKS = dict(base.BOOKS)
QA_ROOT = ROOT.parent / "ri08" / "practitioner"
DEFAULT_RENDER_ROOT = QA_ROOT / "render"
SILVERGUM_HEADING = "11 Illustrative review: capability and its support"
GUIDE_HEADING = "Check the capability claim and the constraint"
COMPANION_HEADING = "Record an optional capability evidence review"

GUIDE_ADDITION = """### Check the capability claim and the constraint

State what the team should be able to do, for whom, to what criterion and under which conditions. If an inventory is useful, name its purpose and counting unit: a licence, model, deployment and workflow are different entries. A resource count or completed map does not demonstrate the capability. The [RI-08 source appraisals](https://oibok.org/research/ri-08/sources/) explain these distinctions and their limits.

Follow actual work through the people, tools, routines, handoffs and support it requires. Manual checking or expert help can be part of the configuration. Make that contribution visible and assess its availability, burden and authority separately. Record what was observed, what was reported and what remains untested. Missing observations do not establish incapacity. For rare or reserve work, consider a bounded rehearsal and state what it can establish.

Compare the observed shortfall with the stated criterion before naming its cause. Data, knowledge, coordination, authority, oversight and resource constraints may overlap. Keep competing explanations and unknowns visible. A readiness judgement concerns a particular change; it does not establish that the intended work succeeds. Choose a remedy connected to the constraint, including a change to ordinary work or a non-AI option.

Compare the proposed arrangement with credible existing practice under relevant conditions. Follow quality, delay, recipient consequences and support effort, then check what remains usable as people, inputs or providers change. Name the continuing owner, review trigger and fallback or exit question. Repeated use, transfer and resilience provide different evidence; they are not universal tests of whether any capability exists.

Use only the needed prompts in the Companion's optional Capability Evidence Record, linked to the existing case and [Outcome and Learning Record 0.4](https://oibok.org/tools/outcome-and-learning/). The [candidate specification](https://oibok.org/research/ri-08/specification/) and [study design](https://oibok.org/research/ri-08/study-design/) describe the proposed use and comparison. The record supplies no validated score, new capability or demonstrated effect, and cannot replace observation of skilled work.

"""

COMPANION_ADDITION = """### Record an optional capability evidence review

Use these prompts when a capability claim or proposed remedy could change the work. Reuse the case identifier and link existing evidence; complete only the fields needed for the decision. This is a short form of the candidate [RI-08 Capability Evidence Record](https://oibok.org/research/ri-08/specification/).

| Optional capability evidence review | Case evidence, owner and next check |
| --- | --- |
| Work claim: team, recipients, conditions and criterion for adequate performance | |
| Inventory purpose and unit; linked resources, deployments or workflows; scope not examined | |
| People, tools, routines and support; manual or expert contribution; availability, burden and authority | |
| Observed or reported evidence; untested conditions; possible overlapping constraints and contrary evidence | |
| Proposed remedy and expected mechanism; existing-practice comparison; bounded test and decision owner | |
| Continuing support and cost; change trigger, fallback or exit question; next review and unresolved outcome | |

Keep ability, evidence, authorisation and sustainability distinct. A blank entry or no recent opportunity to observe the work is not a finding of incapacity. Expert or manual support can be part of the configuration; record it rather than assuming independent operation. Use a bounded test where appropriate for rare or reserve work.

Carry actual observations, burden, decisions and later evidence into [Outcome and Learning Record 0.4](https://oibok.org/tools/outcome-and-learning/). The [source appraisals](https://oibok.org/research/ri-08/sources/) and [study design](https://oibok.org/research/ri-08/study-design/) explain the limits and proposed comparison with existing practice. These optional prompts are unvalidated and supply no universal score or completed result.

"""

SILVERGUM_ADDITION = """## 11 Illustrative review: capability and its support

**Separate fictional vignette.** Imagine a further inquiry under SG-01, outside the completed trial history. This is a proposed review, not a completed trial. SG-E01 to SG-E08, OL-SG-01 and the earlier decision to defer AI design remain unchanged.

**Claim and criterion.** Imagine that the booking team proposes this claim: it can pass an authorised job to scheduling with the correct scope revision and an accepted owner, using its ordinary support. Before testing, the service owner would need to agree the relevant cases, required timeliness and acceptable checking effort. A claim that the process works without specialist assistance would require a different assessment.

**The configuration to examine.** Suppose the proposed arrangement includes a shared register, a scheduling service and an experienced coordinator who checks revisions. That manual review can be a real component of the configuration. The inquiry would examine when the coordinator is available, the effort required and the authority to resolve a discrepancy. It would not describe the arrangement as autonomous while concealing that contribution. No performance or sustainability result is supplied here.

**What to count.** For procurement, the inventory would identify the resources and contracts being purchased. For service continuity, it would link the booking workflow to its people, records, tools and dependencies. One resource may support several workflows, and one workflow may use several resources. The totals answer different questions. Neither total establishes how many organisational capabilities Silvergum has.

**Evidence and possible constraints.** Imagine that no case with an unavailable coordinator has been examined. Record that condition as untested, not as observed incapacity. If a future review finds a delay, check for outdated scope information, an unaccepted handoff, unclear decision authority and unavailable support before calling it a skills gap. More than one constraint may apply. The vignette contains no observation that establishes any of these explanations.

**Proposed remedy and continuing work.** A bounded comparison could examine clearer scope confirmation or an explicit acceptance step against the existing arrangement, with the relevant support disclosed in each. It would need authorised cases, a decision owner and observations of correctness, delay, customer consequences and effort. A non-live rehearsal could examine a fallback or changed provider without removing essential support from live work. The continuation question is what knowledge, records, access and people remain usable, and at what burden.

Record any later observations and decision in Outcome and Learning Record 0.4 under SG-01. Leave results unknown until work is performed and assessed. The [candidate specification](https://oibok.org/research/ri-08/specification/), [source appraisals](https://oibok.org/research/ri-08/sources/) and [study design](https://oibok.org/research/ri-08/study-design/) explain this proposed application; they supply no additional Silvergum result or validated method.

"""

HISTORIES = {
    "Guide": """**Guide 0.7.13, 31 December 2026.** Capability Awareness and Gap Classification. Adds optional guidance and a fictional illustration, informed by the [RI-08 source appraisals](https://oibok.org/research/ri-08/sources/), [specification](https://oibok.org/research/ri-08/specification/) and [study design](https://oibok.org/research/ri-08/study-design/). The proposed practice remains unvalidated.

""",
    "Working-Companion": """Companion 0.7.13, 31 December 2026, accompanies Capability Awareness and Gap Classification. Section 3 adds a proportionate optional Capability Evidence Record, reusing existing case identifiers and Outcome and Learning Record 0.4. The [candidate specification](https://oibok.org/research/ri-08/specification/), [source appraisals](https://oibok.org/research/ri-08/sources/) and [study design](https://oibok.org/research/ri-08/study-design/) retain unknowns, overlapping constraints and continuing obligations. Earlier tables and fictional observations remain. The record is an unvalidated candidate; independent review and empirical evaluation remain future work.

""",
    "Silvergum-Case-Pack": """Case pack 0.7.13, 31 December 2026, accompanies Capability Awareness and Gap Classification. Section 11 adds a separate fictional [RI-08](https://oibok.org/research/ri-08/) inquiry with unknown outcomes.

""",
}


def paths(book):
    stem = BOOKS[book]
    return (ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md",
            ROOT / f"content/guide/{stem}-draft-{VERSION}.md",
            ROOT / f"downloads/guide/OIBOK-{book}-Draft-{PREVIOUS_VERSION}.docx",
            ROOT / f"downloads/guide/OIBOK-{book}-Draft-{VERSION}.docx")


def source_text(book, old):
    text, operations = old, []

    def change(before, after, reason, kind="edition_metadata"):
        nonlocal text
        if text.count(before) != 1:
            raise AssertionError(f"Expected one {book} anchor: {before[:100]}")
        text = text.replace(before, after, 1)
        operations.append({"kind": kind, "reason": reason, "before": before, "after": after})

    def line(prefix, transform=None):
        matches = [s for s in text.splitlines() if s.startswith(prefix)]
        if len(matches) != 1:
            raise AssertionError(f"Expected one line: {prefix}")
        before = matches[0]
        after = (transform(before) if transform else before.replace(PREVIOUS_VERSION, VERSION))
        change(before, after, "Current edition label or current resource reference")

    if book == "Guide":
        for prefix in ("Guide 0.7.12 |", "**Publication status.** Guide 0.7.12",
                       "Use Working Companion 0.7.12's", "Working Companion 0.7.12 provides",
                       "Guide 0.7.12, Working Companion 0.7.12"):
            line(prefix)
        line("**Preparation.**", lambda s: s.replace(
            "This edition adds optional sensemaking prompts and a fictional illustration, informed by the [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/).",
            "This edition adds optional capability evidence prompts and a fictional vignette, informed by the [RI-08 review](https://oibok.org/research/ri-08/review/) and [candidate specification](https://oibok.org/research/ri-08/specification/).", 1))
        line("Guide 0.7.12 adds an optional sensemaking review", lambda s:
             "Guide 0.7.13 adds a short capability evidence review in Chapter 7. It connects a bounded work claim, the support actually used, overlapping constraints and a proportionate remedy. The Companion provides an optional case-linked record using Outcome and Learning Record 0.4. Silvergum adds a separate fictional vignette with unknown results. Earlier guidance and fictional records remain. The web and download editions contain the same Guide text.")
        line("Suggested credit:", lambda s: s.replace(PREVIOUS_VERSION, VERSION).replace(
            "Organisational Sensemaking and Defensible Orientation", EDITION))
        change("### Make the knowledge usable at the next decision\n\n",
               GUIDE_ADDITION + "### Make the knowledge usable at the next decision\n\n",
               "Add one short Chapter 7 subsection", "addition")
        boundary = "### Guide version and contributions\n\n"
    elif book == "Working-Companion":
        for prefix in ("Companion 0.7.12", "Use this companion with Guide 0.7.12",
                       "The illustrated guide and companion are edition 0.7.12",
                       "**Candidate assessment cross-reference (RI-02).** Guide 0.7.12"):
            if prefix == "Companion 0.7.12":
                change("\nCompanion 0.7.12\n", "\nCompanion 0.7.13\n", "Current cover version")
            else:
                line(prefix)
        line("Suggested credit:", lambda s: s.replace(PREVIOUS_VERSION, VERSION).replace(
            "Organisational Sensemaking and Defensible Orientation", EDITION))
        change("### Compare representation components separately\n\n",
               COMPANION_ADDITION + "### Compare representation components separately\n\n",
               "Add optional six-row case-linked record", "addition")
        boundary = "## 7 Sources and rights\n\n"
    else:
        for prefix in ("Case pack 0.7.12 |", "Follow one inquiry through completed records",
                       "Open the [blank Practice Review]", "This teaching pack expands Guide 0.4",
                       "Original publication content is licensed"):
            line(prefix)
        boundary = "## Sources version and rights\n\n"
        change(boundary, SILVERGUM_ADDITION + boundary,
               "Add separate fictional vignette without changing earlier case records", "addition")
    change(boundary, boundary + HISTORIES[book], "Prepend current edition history; retain earlier histories", "addition")

    # Reversing the exact, explicit operations must recover every original byte.
    recovered = text
    for operation in reversed(operations):
        if recovered.count(operation["after"]) != 1:
            raise AssertionError("Non-unique reverse preservation operation")
        recovered = recovered.replace(operation["after"], operation["before"], 1)
    assert recovered == old, "Original Markdown was not exactly recoverable"
    for addition in (GUIDE_ADDITION, COMPANION_ADDITION, SILVERGUM_ADDITION, *HISTORIES.values()):
        assert "\u2014" not in addition
    return text, operations


def configure_shared_renderer():
    renderer.ROOT, renderer.VERSION = ROOT, VERSION
    renderer.PREVIOUS_VERSION, renderer.DATE = PREVIOUS_VERSION, DATE
    renderer.EDITION = EDITION


def assert_preserved_records(book, original, doc, operations):
    allowed = set()
    for operation in operations:
        if operation["kind"] != "addition":
            for block in editorial.ast(operation["before"]):
                allowed.update(editorial.norm(s) for s in base.source_pieces(block))
    new_paragraphs = [p._p.xml for p in doc.paragraphs]
    cursor = preserved = metadata = contents = 0
    for p in original.paragraphs:
        if p._p.findall(qn("w:hyperlink")) and "\t" in p.text:
            contents += 1
            continue
        if editorial.norm(p.text) in allowed:
            metadata += 1
            continue
        while cursor < len(new_paragraphs) and new_paragraphs[cursor] != p._p.xml:
            cursor += 1
        if cursor == len(new_paragraphs):
            raise AssertionError(f"Original paragraph changed: {p.text[:180]}")
        cursor += 1
        preserved += 1
    old_tables = [t._tbl.xml for t in original.tables]
    new_tables = [t._tbl.xml for t in doc.tables]
    cursor = 0
    for table in old_tables:
        while cursor < len(new_tables) and new_tables[cursor] != table:
            cursor += 1
        if cursor == len(new_tables):
            raise AssertionError("An original native table changed or disappeared")
        cursor += 1
    assert len(doc.tables) == len(original.tables) + (book == "Working-Companion")
    assert [s._sectPr.xml for s in original.sections] == [s._sectPr.xml for s in doc.sections]
    assert len(original.inline_shapes) == len(doc.inline_shapes)
    if book in ("Guide", "Working-Companion"):
        previous.assert_preserved_records(book, original, doc)
    else:
        old = previous.span(original, "1 Case index and sequence", "Sources version and rights")
        new = previous.span(doc, "1 Case index and sequence", SILVERGUM_HEADING)
        assert [s.replace(PREVIOUS_VERSION, VERSION) for s in old] == new
    return {"unchanged_original_paragraphs_xml": preserved,
            "paragraphs_with_allowlisted_edition_updates": metadata,
            "original_contents_entries_with_refreshed_page_numbers": contents,
            "original_tables_preserved_xml": len(old_tables), "final_tables": len(new_tables),
            "sections_preserved_xml": len(doc.sections), "figures_preserved": len(doc.inline_shapes)}


def add_silvergum_contents(doc, book):
    if book != "Silvergum-Case-Pack":
        return
    heading = next(p for p in doc.paragraphs if p.text == SILVERGUM_HEADING)
    heading.paragraph_format.page_break_before = True
    bookmark_id = str(max(int(n.get(qn("w:id"))) for n in doc._element.iter(qn("w:bookmarkStart"))) + 1)
    start, end = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
    start.set(qn("w:id"), bookmark_id)
    start.set(qn("w:name"), "guide0713_capability")
    end.set(qn("w:id"), bookmark_id)
    heading._p.insert(1, start)
    heading._p.append(end)
    contents = next(p for p in doc.paragraphs if p.text.startswith("10 Illustrative review") and "\t" in p.text)
    node = copy.deepcopy(contents._p)
    link = node.find(qn("w:hyperlink"))
    link.set(qn("w:anchor"), "guide0713_capability")
    for child in list(link):
        link.remove(child)
    run, text = OxmlElement("w:r"), OxmlElement("w:t")
    text.text = SILVERGUM_HEADING
    run.append(text)
    link.append(run)
    contents._p.addnext(node)


def refine_added_content(doc, book):
    for table in doc.tables:
        if table.cell(0, 0).text != "Optional capability evidence review":
            continue
        widths = (3.55, 3.35)
        for column, width in zip(table.columns, widths):
            column.width = Inches(width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(3)
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.05
    for p in doc.paragraphs:
        if p.text in (GUIDE_HEADING, COMPANION_HEADING):
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.page_break_before = book == "Working-Companion"
        if p.text.startswith(("Guide 0.7.13,", "Companion 0.7.13,", "Case pack 0.7.13,")):
            p.paragraph_format.keep_together = True


def build_book(book):
    old_source, source, template, target = paths(book)
    inputs = [old_source, template, template.with_suffix(".pdf"), template.with_suffix(".md")]
    hashes = {p: renderer.digest(p) for p in inputs}
    old_md = old_source.read_text()
    new_md, operations = source_text(book, old_md)
    source.write_text(new_md)
    original = Document(template)
    saved = base.new_nodes
    try:
        base.new_nodes = new_nodes
        doc = base.patch_edition(old_md, new_md, template, target)
    finally:
        base.new_nodes = saved
    configure_shared_renderer()
    renderer.update_furniture(doc)
    format_added_tables(doc, old_md, new_md)
    refine_added_content(doc, book)
    add_silvergum_contents(doc, book)
    renderer.assert_source_text(doc, source)
    preserved = assert_preserved_records(book, original, doc, operations)
    doc.save(target)
    renderer.assert_preserved_parts(template, target)
    assert_preserved_records(book, original, Document(target), operations)
    for path, digest in hashes.items():
        assert renderer.digest(path) == digest, f"Read-only input changed: {path}"
    result = {"book": book, "version": VERSION, "source": str(source.relative_to(ROOT)),
              "docx": str(target.relative_to(ROOT)), **preserved,
              "markdown_reversal": "exact baseline recovered",
              "media_theme_styles": "byte-identical",
              "preservation_allowlist": operations,
              "other_allowed_updates": ["Running header/footer edition label", "Core document edition metadata", "Linked contents page numbers"] + (["One additional Silvergum contents entry"] if book == "Silvergum-Case-Pack" else []),
              "input_sha256": {str(p.relative_to(ROOT)): digest for p, digest in hashes.items()}}
    QA_ROOT.mkdir(parents=True, exist_ok=True)
    (QA_ROOT / (BOOKS[book] + "-preservation.json")).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("preservation_allowlist", "input_sha256")}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", choices=list(BOOKS), action="append")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--render", action="store_true")
    mode.add_argument("--render-only", action="store_true")
    parser.add_argument("--render-root", type=Path, default=DEFAULT_RENDER_ROOT)
    parser.add_argument("--renderer", type=Path, default=renderer.DEFAULT_RENDERER)
    args = parser.parse_args()
    configure_shared_renderer()
    for book in args.book or BOOKS:
        if not args.render_only:
            build_book(book)
        if args.render or args.render_only:
            renderer.render_book(book, args.render_root.resolve(), args.renderer.resolve())
            old_source, source, template, target = paths(book)
            _, operations = source_text(book, old_source.read_text())
            assert_preserved_records(book, Document(template), Document(target), operations)


if __name__ == "__main__":
    main()
