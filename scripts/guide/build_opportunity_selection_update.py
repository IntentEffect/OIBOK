"""Build additive practitioner editions 0.7.15 from issued 0.7.14.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Native tables, figures, sections and
styles are preserved. The source changes are reversible and the allowed
edition substitutions are recorded. --render refreshes the linked contents
and creates the final PDF and page images. Review every final page before
publication; rendering is not an independent practitioner review.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import json
import shutil
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt

import build_editorial_update as editorial
import build_readability_update as base
import build_ri04_update as renderer
from build_adaptation_update import new_nodes

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.15"
PREVIOUS_VERSION = "0.7.14"
DATE = "31 December 2026"
EDITION = "Selecting and Sequencing Improvement Opportunities"
BOOKS = dict(base.BOOKS)
QA_ROOT = ROOT.parent / "edition_qa"
DEFAULT_RENDER_ROOT = QA_ROOT / "render"
PAGINATION_PREFIXES = {
    "Working-Companion": (
        "Publication content is licensed under Creative Commons Attribution ShareAlike 4.0 International,",
    ),
}

GUIDE_ADDITION = """When several candidates compete for the same people or depend on one another, compare their commitments together. The [Companion's optional opportunity-selection view](https://oibok.org/guide/companion/#compare-and-sequence-several-opportunities) links existing proposals, shows shared capacity and overlapping benefits, and records the selected sequence and unresolved conditions. An incomplete enterprise inventory does not prevent a bounded, appropriately qualified decision.

"""

COMPANION_ADDITION = """### Compare and sequence several opportunities

When several proposals compete for people, funding or a receiving team's time, bring their existing records into one bounded comparison. State the decision, horizon, inclusion rule and what discovery has not covered. Retain existing proposal and case identifiers. Include relevant local arrangements found during the inquiry; visibility does not itself authorise use.

Keep each proposed change and credible alternative, expected benefit and evidence confidence, preparation effort and recurring burden, dependencies and current decision visible. Identify benefit recipients and people carrying additional work. Account for genuinely shared setup and overlapping benefits before combining estimates. A priority order alone does not establish a feasible commitment.

Use the existing artefact-and-decision prompts to record the versions considered, applicable criteria, actual allocation and sequence, accepted receiving responsibilities and unresolved conditions. Preserve the earlier comparison when assumptions change, and reconsider affected commitments explicitly. Carry later actions, independent outcomes and record-maintenance effort into the existing Outcome and Learning Record.

The optional [Selecting and sequencing improvement opportunities](https://oibok.org/tools/opportunity-selection/) draft provides a comparison view and fictional example, with [blank templates](https://oibok.org/tools/opportunity-selection/templates/) for use within existing records. Use only the detail needed for this decision. It is an untested application proposal, not a validated priority score or additional mandatory gate.

"""

HISTORIES = {
    "Guide": """**Guide 0.7.15, 31 December 2026.** Adds a Chapter 2 cross-reference to the optional [opportunity-selection application](https://oibok.org/tools/opportunity-selection/). Earlier guidance and fictional observations remain. Proposed practice is unvalidated.

""",
    "Working-Companion": """Companion 0.7.15, 31 December 2026, accompanies Selecting and Sequencing Improvement Opportunities. Section 3 adds an optional comparison across existing proposals, with a [fictional example](https://oibok.org/tools/opportunity-selection/) and [blank templates](https://oibok.org/tools/opportunity-selection/templates/). Earlier records remain. Independent practitioner review, usability testing and field evaluation are outstanding.

""",
    "Silvergum-Case-Pack": """Case pack 0.7.15, 31 December 2026. Updates current edition references to accompany Guide and Companion 0.7.15. All earlier fictional observations, records and prospective inquiries remain unchanged. No new case or empirical result is added.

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
            raise AssertionError(f"Expected one {book} anchor: {before[:120]}")
        text = text.replace(before, after, 1)
        operations.append({"kind": kind, "reason": reason,
                           "before": before, "after": after})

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
            "This edition adds optional artefact and decision prompts and a fictional vignette, informed by",
            "This edition links the optional [opportunity-selection application](https://oibok.org/tools/opportunity-selection/). The retained artefact and decision prompts and fictional vignette are informed by", 1))
        line(f"Guide {PREVIOUS_VERSION} adds a concise check", lambda s:
             "Guide 0.7.15 adds a Chapter 2 cross-reference for comparing and sequencing several opportunities. The Companion links existing proposals, shared capacity, overlapping benefits and the actual commitment. The optional application and templates provide a fictional example and reusable records. Earlier guidance and fictional observations, including Silvergum, remain. The web and download editions contain the same Guide text.")
        line("Suggested credit:", lambda s: s.replace(PREVIOUS_VERSION, VERSION).replace(
            "Decision-Enabling Artefacts and Receiving Acceptance", EDITION))
        change("### Assemble the people and records\n\n", GUIDE_ADDITION + "### Assemble the people and records\n\n",
               "Add the prepared Chapter 2 opportunity-selection cross-reference", "addition")
        boundary = "### Guide version and contributions\n\n"
    elif book == "Working-Companion":
        change(f"\nCompanion {PREVIOUS_VERSION}\n", f"\nCompanion {VERSION}\n", "Current cover version")
        for prefix in (f"Use this companion with Guide {PREVIOUS_VERSION}",
                       f"The illustrated guide and companion are edition {PREVIOUS_VERSION}",
                       f"**Candidate assessment cross-reference (RI-02).** Guide {PREVIOUS_VERSION}"):
            line(prefix)
        line("Suggested credit:", lambda s: s.replace(PREVIOUS_VERSION, VERSION).replace(
            "Decision-Enabling Artefacts and Receiving Acceptance", EDITION))
        change("### Compare representation components separately\n\n",
               COMPANION_ADDITION + "### Compare representation components separately\n\n",
               "Add the prepared optional comparison after the capability evidence review", "addition")
        boundary = "## 7 Sources and rights\n\n"
    else:
        for prefix in (f"Case pack {PREVIOUS_VERSION} |", "Follow one inquiry through completed records",
                       "Open the [blank Practice Review]", "This teaching pack expands Guide 0.4",
                       "Original publication content is licensed"):
            line(prefix)
        boundary = "## Sources version and rights\n\n"
    change(boundary, boundary + HISTORIES[book], "Prepend edition history; retain earlier histories", "addition")
    recovered = text
    for operation in reversed(operations):
        if recovered.count(operation["after"]) != 1:
            raise AssertionError("Non-unique reverse preservation operation")
        recovered = recovered.replace(operation["after"], operation["before"], 1)
    assert recovered == old, "Original Markdown was not exactly recoverable"
    for addition in (GUIDE_ADDITION, COMPANION_ADDITION, *HISTORIES.values()):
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
    cursor = preserved = metadata = contents = pagination = 0
    for p in original.paragraphs:
        if p._p.findall(qn("w:hyperlink")) and "\t" in p.text:
            contents += 1
            continue
        if editorial.norm(p.text) in allowed:
            metadata += 1
            continue
        if p.text.startswith(PAGINATION_PREFIXES.get(book, ())):
            matches = [new for new in doc.paragraphs if new.text == p.text]
            assert len(matches) == 1, "Pagination-only paragraph is not unique"
            copies = [deepcopy(item._p) for item in (p, matches[0])]
            for element in copies:
                for prop in element.findall(".//" + qn("w:keepLines")):
                    prop.getparent().remove(prop)
            assert copies[0].xml == copies[1].xml, "Pagination repair changed text or run XML"
            assert matches[0].paragraph_format.keep_together is True
            pagination += 1
            continue
        while cursor < len(new_paragraphs) and new_paragraphs[cursor] != p._p.xml:
            cursor += 1
        if cursor == len(new_paragraphs):
            raise AssertionError(f"Original paragraph changed: {p.text[:180]}")
        cursor += 1
        preserved += 1
    assert [t._tbl.xml for t in original.tables] == [t._tbl.xml for t in doc.tables], "Original native tables changed"
    assert [s._sectPr.xml for s in original.sections] == [s._sectPr.xml for s in doc.sections], "Original sections changed"
    assert len(original.inline_shapes) == len(doc.inline_shapes)
    return {"unchanged_original_paragraphs_xml": preserved,
            "original_paragraphs_with_pagination_only_update": pagination,
            "paragraphs_with_allowlisted_edition_updates": metadata,
            "original_contents_entries_with_refreshed_page_numbers": contents,
            "original_tables_preserved_xml": len(original.tables),
            "sections_preserved_xml": len(doc.sections), "figures_preserved": len(doc.inline_shapes)}


def refine_added_content(doc, book):
    for p in doc.paragraphs:
        if p.text.startswith(("Preparation. AI tools assisted with research", "This teaching pack expands Guide 0.4")):
            p.paragraph_format.keep_together = True
        if p.text.startswith(PAGINATION_PREFIXES.get(book, ())):
            p.paragraph_format.keep_together = True
        if p.text == "Compare and sequence several opportunities":
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_after = Pt(4)
        if p.text.startswith(("Guide 0.7.15,", "Companion 0.7.15,", "Case pack 0.7.15,")):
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
    refine_added_content(doc, book)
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
              "media_theme_styles": "byte-identical", "preservation_allowlist": operations,
              "other_allowed_updates": ["Running header/footer edition label", "Core document edition metadata", "Linked contents page numbers"] +
                  (["Keep Companion licensing paragraph together; text and run XML unchanged"] if book == "Working-Companion" else []),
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
