"""Build RI-06 practitioner editions 0.7.11 from issued 0.7.10 inputs.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Earlier sources and downloads are
read-only. Generate the narrow source additions, preserve existing Word
structure and fictional records, then optionally render both passes and
refresh the static contents. Inspect final pages before publication.
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt

import build_ri04_update as renderer
import build_ri05_update as previous
import build_readability_update as base
from build_adaptation_update import new_nodes
from build_evidence_watch_update import format_added_tables

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.11"
PREVIOUS_VERSION = "0.7.10"
DATE = "28 December 2026"
EDITION = "Testing organisational representations"
BOOKS = dict(base.BOOKS)
QA_ROOT = ROOT.parent / "ri06-work" / "practitioner"
DEFAULT_RENDER_ROOT = QA_ROOT / "render"

GUIDE_ADDITION = """### Name the question and distinguish the tests

Give the representation a named **competency question**: a question it must help answer in the selected work. For example, “Which scope may the scheduler use, and who can authorise an exception?” Record the expected answer or justified uncertainty, source identifier and version, effective period and applicable authority reference. Keep the state available at decision time separate from later corrections.

Report six findings separately:

- **Representation coverage:** can the relevant distinctions and relationships be expressed?
- **Logical consistency:** do the stated rules and relationships contradict one another?
- **Record conformance:** does this record meet the declared information requirements?
- **Meaning preserved in exchange:** do both sides interpret the same record as intended?
- **Bounded task and workflow utility:** does it support accurate action and accepted work within the agreed boundary?
- **Durable organisational capability and outcomes:** does a useful effect persist across later work, changed conditions or owners, at the stated organisational level?

A record can meet its information requirements while containing an outdated assertion. A consistent model can omit the distinction the decision needs. Carry each finding, its evidence and its limits into the existing comparison. These questions are not a maturity scale, an automatic progression or an intelligence score. These proposed checks draw on the [RI-06 review](https://oibok.org/research/ri-06/review/). The [candidate representation specification](https://oibok.org/research/ri-06/representation-specification/) defines the fuller test record and its limits.

"""

COMPANION_ADDITION = """### Record an optional representation test

Use this short record when a disputed meaning or relationship could change the work. Keep the existing case identifier and link information already recorded in the Context and Knowledge Map. Agree the question and expected evidence before testing; leave observations blank until collected.

| Optional representation test | Local record |
| --- | --- |
| Case identifier and named competency question | |
| Representation version; source identifiers, versions and effective periods | |
| Applicable authority reference; unresolved meaning and its owner | |
| Expected answer or justified uncertainty; reserved case, simpler comparison and evaluator | |
| Test claimed: coverage, consistency, conformance, exchanged meaning, bounded utility or durable capability and outcomes | |
| Observed answer, error, effort and limit; correction owner and next review | |

Keep each test finding distinct. Passing a record check does not establish factual accuracy or an authorised action. These are proposed fields for review and testing, with no completed result or validated score. See the [RI-06 representation specification](https://oibok.org/research/ri-06/representation-specification/) and [review](https://oibok.org/research/ri-06/review/).

"""

GUIDE_HISTORY = """**Guide 0.7.11, 28 December 2026.** Testing organisational representations. Chapter 3 adds a named competency question, source and authority references, and six distinct findings from representation coverage to durable organisational capability and outcomes. The Companion adds a short optional blank test record. The [RI-06 review](https://oibok.org/research/ri-06/review/) and [candidate representation specification](https://oibok.org/research/ri-06/representation-specification/) distinguish source support from proposed practice. Existing comparisons, fictional cases, observations, decisions and pending checks are preserved. Independent review, intended-user testing and field evaluation remain pending; no validated ontology, intelligence score or new field result is introduced.

"""

COMPANION_HISTORY = """Companion 0.7.11, 28 December 2026, accompanies the Testing organisational representations edition. Section 3 adds an optional blank semantics and test record under the existing case identifier. The [RI-06 representation specification](https://oibok.org/research/ri-06/representation-specification/) and [review](https://oibok.org/research/ri-06/review/) separate six questions from representation coverage to durable organisational capability and outcomes. Existing tables, fictional excerpts, results and pending checks remain unchanged. AI assistance supported preparation and consistency checking; independent review, intended-user testing and field evaluation remain pending.

"""

SILVERGUM_HISTORY = """Case pack 0.7.11, 28 December 2026, is a preservation-only reissue accompanying Testing organisational representations. It updates current Guide and Companion references. Every fictional case body, evidence identifier, observation, decision, proposed exercise and pending check remains as recorded in 0.7.10. The optional RI-06 record supplies no retrospective test, ontology validation or completed follow-up for this case.

"""


def replace_once(text, before, after):
    if text.count(before) != 1:
        raise AssertionError(f"Expected one source anchor: {before[:100]}")
    return text.replace(before, after, 1)


def paths(book):
    stem = BOOKS[book]
    return (
        ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md",
        ROOT / f"content/guide/{stem}-draft-{VERSION}.md",
        ROOT / f"downloads/guide/OIBOK-{book}-Draft-{PREVIOUS_VERSION}.docx",
        ROOT / f"downloads/guide/OIBOK-{book}-Draft-{VERSION}.docx",
    )


def source_text(book, old):
    if book == "Guide":
        boundary = "### Guide version and contributions\n\n"
        front, history = old.split(boundary, 1)
        front = front.replace(PREVIOUS_VERSION, VERSION)
        front = replace_once(
            front,
            "This edition adds optional human-AI comparison prompts",
            "This edition adds a named work question and separate representation-test findings in Chapter 3, informed by the [RI-06 review](https://oibok.org/research/ri-06/review/) and [candidate representation specification](https://oibok.org/research/ri-06/representation-specification/). These additions are proposed practice and supply no ontology validation or field result. The preceding edition added optional human-AI comparison prompts",
        )
        front = replace_once(
            front,
            f"Guide {VERSION} adds optional comparisons of human-AI work arrangements to Chapters 5 and 6. The Companion and Outcome and Learning Record 0.4 provide matching prompts for the same case. Use them to examine the feasible alternative, actual use, oversight, effort and required later capability. Earlier performance, decision and assessment guidance remains.",
            f"Guide {VERSION} extends Chapter 3 with a named competency question and six separate findings, from representation coverage to durable organisational capability and outcomes. The Companion provides a short optional blank test record under the existing case identifier. Earlier human-AI comparisons in Chapters 5 and 6, and performance, decision and assessment guidance, remain.",
        )
        front = replace_once(front, "### Reserve work for an independent check\n\n", GUIDE_ADDITION + "### Reserve work for an independent check\n\n")
        source_note = "**RI06.** [Organisational intelligence and organisational ontologies](https://oibok.org/research/ri-06/review/), working evidence review, 28 December 2026. The [candidate representation specification](https://oibok.org/research/ri-06/representation-specification/) proposes question-led representation and separate technical, task and workflow tests. It informs the Chapter 3 addition and optional Companion record. The sources do not validate an OIBOK ontology or establish an organisational-intelligence effect. Independent review and field evaluation remain future work.\n\n"
        front = replace_once(front, "### Toolkit and project records\n\n", source_note + "### Toolkit and project records\n\n")
        front = replace_once(front, f"version {VERSION}, Comparing human-AI work arrangements,", f"version {VERSION}, {EDITION},")
        return front + boundary + GUIDE_HISTORY + history
    if book == "Working-Companion":
        boundary = "## 7 Sources and rights\n\n"
        front, history = old.split(boundary, 1)
        front = front.replace(PREVIOUS_VERSION, VERSION)
        front = replace_once(front, "### Design to evaluation\n\n", COMPANION_ADDITION + "### Design to evaluation\n\n")
        history = replace_once(history, f"OIBOK Working Companion {PREVIOUS_VERSION}, Comparing human-AI work arrangements,", f"OIBOK Working Companion {VERSION}, {EDITION},")
        return front + boundary + COMPANION_HISTORY + history
    boundary = "## Sources version and rights\n\n"
    front, history = old.split(boundary, 1)
    front = front.replace(PREVIOUS_VERSION, VERSION)
    history = replace_once(history, f"and accompanies Guide {PREVIOUS_VERSION}.", f"and accompanies Guide {VERSION}.")
    history = replace_once(history, f"Silvergum worked case pack, draft {PREVIOUS_VERSION},", f"Silvergum worked case pack, draft {VERSION},")
    return front + boundary + SILVERGUM_HISTORY + history


def configure_shared_renderer():
    renderer.ROOT = ROOT
    renderer.VERSION = VERSION
    renderer.PREVIOUS_VERSION = PREVIOUS_VERSION
    renderer.DATE = DATE
    renderer.EDITION = EDITION


def assert_preserved_records(book, old, new):
    if book != "Silvergum-Case-Pack":
        previous.assert_preserved_records(book, old, new)
        return
    old_tables = [t._tbl.xml for t in old.tables]
    assert old_tables == [t._tbl.xml for t in new.tables], "Silvergum tables changed"
    before = previous.span(old, "1 Case index and sequence", "Sources version and rights")
    after = previous.span(new, "1 Case index and sequence", "Sources version and rights")
    assert [x.replace(PREVIOUS_VERSION, VERSION) for x in before] == after, "Silvergum case body changed"
    assert len(old.sections) == len(new.sections), "Original sections changed"
    assert len(old.inline_shapes) == len(new.inline_shapes), "Original figures changed"


def refine_added_content(doc, book):
    for table in doc.tables:
        if table.cell(0, 0).text != "Optional representation test":
            continue
        widths = (3.55, 3.35)
        table.autofit = False
        for col, width in zip(table.columns, widths):
            col.width = Inches(width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(3)
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.05
    for p in doc.paragraphs:
        if p.text in ("Name the question and distinguish the tests", "Record an optional representation test"):
            p.paragraph_format.page_break_before = False
            p.paragraph_format.keep_with_next = True
        if p.text.startswith(("Guide 0.7.11, 28 December 2026.", "Companion 0.7.11, 28 December 2026,", "Case pack 0.7.11, 28 December 2026,")):
            p.paragraph_format.keep_together = True


def build_book(book):
    old_source, source, template, target = paths(book)
    inputs = {p: renderer.digest(p) for p in (old_source, template)}
    old_md = old_source.read_text()
    new_md = source_text(book, old_md)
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
    renderer.assert_source_text(doc, source)
    assert_preserved_records(book, original, doc)
    doc.save(target)
    shutil.copyfile(source, target.with_suffix(".md"))
    renderer.assert_preserved_parts(template, target)
    assert_preserved_records(book, original, Document(target))
    for p, digest in inputs.items():
        assert renderer.digest(p) == digest, f"Read-only input changed: {p}"
    result = {"book": book, "version": VERSION, "docx": str(target), "source": str(source), "original_tables": len(original.tables), "final_tables": len(doc.tables), "sections": len(doc.sections), "figures": len(doc.inline_shapes), "fictional_XML_preservation": "verified", "media_theme_styles": "byte-identical", "input_sha256": {str(p.relative_to(ROOT)): digest for p, digest in inputs.items()}}
    QA_ROOT.mkdir(parents=True, exist_ok=True)
    (QA_ROOT / (BOOKS[book] + "-preservation.json")).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False), flush=True)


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
            _, _, template, target = paths(book)
            assert_preserved_records(book, Document(template), Document(target))


if __name__ == "__main__":
    main()
