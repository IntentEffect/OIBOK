"""Build additive RI-09 practitioner editions 0.7.14 from issued 0.7.13.

Use CODEX_PRIMARY_RUNTIME_PYTHON. Preserve issued paragraphs, native tables,
figures and styles; record exact current-edition substitutions. --render uses
the existing two-pass document renderer and refreshes linked contents pages.
Content Markdown and matching download Markdown, DOCX and PDF are deliverables.
Every final page still requires visual inspection before publication.
"""
from __future__ import annotations

import argparse
import copy
import json
import shutil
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
VERSION = "0.7.14"
PREVIOUS_VERSION = "0.7.13"
DATE = "31 December 2026"
EDITION = "Decision-Enabling Artefacts and Receiving Acceptance"
BOOKS = dict(base.BOOKS)
QA_ROOT = ROOT.parent / "ri09" / "practitioner"
DEFAULT_RENDER_ROOT = QA_ROOT / "render"
SILVERGUM_HEADING = "12 Illustrative review: a scheduling pack at a decision"
GUIDE_HEADING = "Connect the artefact to the decision"
COMPANION_HEADING = "Link an artefact to the next decision"

GUIDE_ADDITION = """### Connect the artefact to the decision

Use the [RI-09 specification](https://oibok.org/research/ri-09/specification/) when a brief, map or evidence pack is meant to support a decision. Exploration, reference and learning are also legitimate purposes; not every document needs an immediate decision link. One artefact may inform several decisions, and a decision may use several artefacts. Reuse existing links and records.

Name the decision, the person or body authorised to make it, and the limits of that authority. Identify the artefact version, material sources, uncertainty and contribution expected from it. Authorship, expertise and a completed document do not by themselves confer authority to commit the organisation.

Where feasible, agree the applicable criterion before the relevant judgement. Specify who judges it and what happens if evidence is missing or conditions are unmet. For urgent work, record the actual timing; do not present a later criterion as prospective. New information can justify revision; retain the original, the reason, authority for change, effective time and affected decisions. Keep acceptance conditions separate from the later outcome used to evaluate the arrangement.

Receipt, understanding, agreement, acceptance and permission to act answer different questions. Where relevant, distinguish accepting responsibility for future work from accepting an already delivered output against a criterion. These observations are not a required sequence, and not every case needs every observation or a formal readback. Distinguish the event time from any later record time. State the scope and conditions of any acceptance. For refused or returned work, retain an owner, the unresolved dependency and the next check. Acceptance of a bounded task does not prove that wider work is authorised or that the intended result occurred.

Use the existing Decision and Coordination Canvas or handoff record. Identify who updates the supporting material and which change, expiry or supersession requires reconsideration. Withdrawing a document does not discharge an earlier commitment. Compare preparation, checking, receiving and maintenance effort with the current arrangement. The [source appraisals](https://oibok.org/research/ri-09/sources/) and [study design](https://oibok.org/research/ri-09/study-design/) explain the proposed inquiry and its limits; these optional prompts are unvalidated.

"""

COMPANION_ADDITION = """### Link an artefact to the next decision

Use only the prompts that clarify a decision-enabling claim. Extend the existing Decision and Coordination Canvas or handoff record, keeping the case identifier and links to evidence. Several artefacts may support a decision, and one artefact may serve several decisions. Other records may support exploration, reference or learning without an immediate decision link.

| Optional artefact and decision check | Case evidence, owner and next check |
| --- | --- |
| Specific decision and authorised holder; scope, limits and unresolved authority | |
| Linked artefact versions, sources, uncertainty and expected contribution | |
| Criterion and actual timing; owner, applicable version and reasons for revision | |
| Relevant receipt, understanding, agreement, work acceptance and permission observations | |
| Accepted scope and conditions, or return/refusal; continuing owner and next check | |
| Later action and recipient result; separate observations, pending or missing evidence | |
| Review, expiry or supersession; affected commitments; preparation, receiving and upkeep effort | |

These distinctions are questions, not a required sequence or universal readback rule. Where relevant, distinguish accepting responsibility for future work from accepting an already delivered output against a criterion. Record only what matters, preserve unknowns, and distinguish the event time from any later record time. Acceptance covers the specified dependency; it does not establish permission for wider work or an improved outcome. A refusal or return does not remove the need to resolve continuing obligations.

Retain the earlier criterion and identify the authority, effective time and affected decisions for any revision. Record actual timing for urgent or iterative work; do not present a later criterion as prospective.

The [candidate specification](https://oibok.org/research/ri-09/specification/) links this optional check to existing records. Carry later observations and decisions into [Outcome and Learning Record 0.4](https://oibok.org/tools/outcome-and-learning/). The [source appraisals](https://oibok.org/research/ri-09/sources/) and [study design](https://oibok.org/research/ri-09/study-design/) retain the need to test usefulness and burden. No validated score or completed result is supplied.

"""

SILVERGUM_ADDITION = """## 12 Illustrative review: a scheduling pack at a decision

**Separate fictional vignette.** Imagine a further inquiry under SG-01, outside the completed trial history. The situation and proposed checks below supply no new observations. SG-E01 to SG-E08, OL-SG-01 and the earlier decision to defer AI design remain unchanged.

**The proposed handoff.** Suppose a coordinator prepares scheduling pack version 1, then receives revised customer scope version 2 before scheduling considers the pack. The question is whether scheduling can accept responsibility for a specified booking task, using the applicable authorised scope. The inquiry would identify who may accept that task and who may authorise a scope change. Neither right follows from preparing the pack or agreeing with the customer.

**Before assessment.** For this exercise, the service owner and receiving lead would agree which scope confirmation, inputs and unresolved exceptions matter to that acceptance. These would be local criteria, recorded before the review, not a universal gate. If new information warrants a changed criterion, record its reason, owner and effective time while retaining the earlier version. Several records may inform this decision, and the same scope record may inform a later decision.

**Possible response.** The lead could acknowledge receiving pack 1 while returning it because its relationship to scope 2 remains unresolved. Receipt would not establish agreement, acceptance or permission to proceed. The group would name who retains the outstanding work and when it will be checked again. A later acceptance might cover preparing a revised schedule, subject to confirmed availability. That bounded commitment would not establish acceptance of the full service or successful delivery to the customer.

**Continuing obligations.** Replacing the pack would not itself revise an earlier customer promise or cancel accepted work. The responsible owner would reconcile those obligations and the authority for any change. Keep version 1 as historical where needed, identify which version now applies, and name the person who maintains the links. A common status label alone would not settle the scope or permission question.

**What to observe later.** Compare the proposed check with competent current practice using relevant cases and comparable information. Record the decision, unresolved work, actual follow-through and recipient result separately, alongside preparation, clarification, waiting and receiving effort. Leave outcomes unknown until work is performed and assessed. Use the existing decision and outcome records under SG-01; no compulsory additional form or readback sequence is proposed.

The [candidate specification](https://oibok.org/research/ri-09/specification/), [source appraisals](https://oibok.org/research/ri-09/sources/) and [study design](https://oibok.org/research/ri-09/study-design/) explain this proposed inquiry. It adds no validated method or completed Silvergum result.

"""

HISTORIES = {
    'Guide': """**Guide 0.7.14, 31 December 2026.** Adds optional [RI-09](https://oibok.org/research/ri-09/) decision and handoff prompts in Chapter 4. Proposed practice remains unvalidated.

""",
    'Working-Companion': """Companion 0.7.14, 31 December 2026, accompanies Decision-Enabling Artefacts and Receiving Acceptance. Section 3 adds an optional check within existing decision and handoff records. The [candidate specification](https://oibok.org/research/ri-09/specification/), [source appraisals](https://oibok.org/research/ri-09/sources/) and [study design](https://oibok.org/research/ri-09/study-design/) distinguish acceptance, authority and later results. Earlier records remain. Independent review and empirical evaluation are still required.

""",
    'Silvergum-Case-Pack': """Case pack 0.7.14, 31 December 2026. Section 12 adds a separate fictional [RI-09](https://oibok.org/research/ri-09/) inquiry with unknown outcomes.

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
        after = transform(before) if transform else before.replace(PREVIOUS_VERSION, VERSION)
        change(before, after, "Current edition label or current resource reference")

    if book == "Guide":
        for prefix in (f"Guide {PREVIOUS_VERSION} |", f"**Publication status.** Guide {PREVIOUS_VERSION}",
                       f"Use Working Companion {PREVIOUS_VERSION}'s", f"Working Companion {PREVIOUS_VERSION} provides",
                       f"Guide {PREVIOUS_VERSION}, Working Companion {PREVIOUS_VERSION}"):
            line(prefix)
        line("**Preparation.**", lambda s: s.replace(
            "This edition adds optional capability evidence prompts and a fictional vignette, informed by the [RI-08 review](https://oibok.org/research/ri-08/review/) and [candidate specification](https://oibok.org/research/ri-08/specification/).",
            "This edition adds optional artefact and decision prompts and a fictional vignette, informed by the [RI-09 source appraisals](https://oibok.org/research/ri-09/sources/) and [candidate specification](https://oibok.org/research/ri-09/specification/).", 1))
        line(f"Guide {PREVIOUS_VERSION} adds a short capability evidence review", lambda s:
             "Guide 0.7.14 adds a concise check in Chapter 4 for artefacts intended to support a decision. It connects relevant versions, criteria, authority, receiving scope and unresolved work. The Companion provides optional prompts within existing records. Silvergum adds a separate fictional vignette with unknown results. Earlier guidance and fictional records remain. The web and download editions contain the same Guide text.")
        line("Suggested credit:", lambda s: s.replace(PREVIOUS_VERSION, VERSION).replace(
            "Capability Awareness and Gap Classification", EDITION))
        change("### Return delegated work safely\n\n", GUIDE_ADDITION + "### Return delegated work safely\n\n",
               "Add one concise Chapter 4 inquiry within existing decision and handoff guidance", "addition")
        boundary = "### Guide version and contributions\n\n"
    elif book == "Working-Companion":
        change(f"\nCompanion {PREVIOUS_VERSION}\n", f"\nCompanion {VERSION}\n", "Current cover version")
        for prefix in (f"Use this companion with Guide {PREVIOUS_VERSION}",
                       f"The illustrated guide and companion are edition {PREVIOUS_VERSION}",
                       f"**Candidate assessment cross-reference (RI-02).** Guide {PREVIOUS_VERSION}"):
            line(prefix)
        line("Suggested credit:", lambda s: s.replace(PREVIOUS_VERSION, VERSION).replace(
            "Capability Awareness and Gap Classification", EDITION))
        change("### Record an optional capability evidence review\n\n",
               COMPANION_ADDITION + "### Record an optional capability evidence review\n\n",
               "Add seven optional prompts within existing case-linked records", "addition")
        boundary = "## 7 Sources and rights\n\n"
    else:
        for prefix in (f"Case pack {PREVIOUS_VERSION} |", "Follow one inquiry through completed records",
                       "Open the [blank Practice Review]", "This teaching pack expands Guide 0.4",
                       "Original publication content is licensed"):
            line(prefix)
        boundary = "## Sources version and rights\n\n"
        change(boundary, SILVERGUM_ADDITION + boundary,
               "Add a separate fictional prospective inquiry; preserve completed case history", "addition")
    change(boundary, boundary + HISTORIES[book], "Prepend current edition history; retain earlier histories", "addition")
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
    start.set(qn("w:name"), "guide0714_artefact")
    end.set(qn("w:id"), bookmark_id)
    heading._p.insert(1, start)
    heading._p.append(end)
    contents = next(p for p in doc.paragraphs if p.text.startswith("11 Illustrative review") and "\t" in p.text)
    node = copy.deepcopy(contents._p)
    link = node.find(qn("w:hyperlink"))
    link.set(qn("w:anchor"), "guide0714_artefact")
    for child in list(link):
        link.remove(child)
    run, text = OxmlElement("w:r"), OxmlElement("w:t")
    text.text = SILVERGUM_HEADING
    run.append(text)
    link.append(run)
    contents._p.addnext(node)


def refine_added_content(doc, book):
    for table in doc.tables:
        if table.cell(0, 0).text != "Optional artefact and decision check":
            continue
        widths = (3.55, 3.35)
        for column, width in zip(table.columns, widths):
            column.width = Inches(width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(1)
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.line_spacing = 1.05
    for p in doc.paragraphs:
        if p.text in (GUIDE_HEADING, COMPANION_HEADING):
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.page_break_before = book == "Working-Companion"
            if book == "Working-Companion":
                p.paragraph_format.space_after = Pt(4)
        if p.text.startswith(("Guide 0.7.14,", "Companion 0.7.14,", "Case pack 0.7.14,")):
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
    shutil.copyfile(source, target.with_suffix(".md"))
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
