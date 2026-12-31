"""Build additive RI-07 practitioner editions 0.7.12 from issued 0.7.11 inputs.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Earlier editions are read-only.
Preserve native formatting, figures, tables and previous fictional records.
The additional Silvergum illustration is separate from those records.
--render refreshes contents and produces final PDFs for visual review.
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

import build_ri04_update as renderer
import build_ri05_update as previous
import build_readability_update as base
from build_adaptation_update import new_nodes
from build_evidence_watch_update import format_added_tables

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.12"
PREVIOUS_VERSION = "0.7.11"
DATE = "31 December 2026"
EDITION = "Organisational Sensemaking and Defensible Orientation"
BOOKS = dict(base.BOOKS)
QA_ROOT = ROOT.parent / "ri07" / "practitioner"
DEFAULT_RENDER_ROOT = QA_ROOT / "render"
SILVERGUM_HEADING = "10 Illustrative review: an ambiguous booking signal"

GUIDE_ADDITION = """### Review an interpretation that could change the work

Use this optional sensemaking review when an uncertain explanation could change a consequential action. It develops OIBOK's existing account of orientation: people need sufficiently compatible understandings to coordinate the relevant work, without reaching consensus on every explanation. What people do can also change what they notice and how they interpret it.

Keep four questions separate: **evidence adequacy**, whether the account is supported; **compatible understandings**, whether people can explain the distinctions needed for this work; **coordination**, whether responsibilities and dependencies are actually met; and **outcomes**, what happens to the work and its recipients. Agreement or coordinated action alone establishes neither a sound explanation nor a desirable outcome.

In the existing case record, identify what was observed, the interpretation being used, an alternative that could change the decision and the evidence needed to distinguish them. Retain consequential disagreement, including whose account could not be heard or checked. Name who has authority to act, the bounded next action and the evidence or changed condition that will trigger another review. Do not treat silence as agreement.

Use the Companion's optional prompts and [Outcome and Learning Record 0.4](https://oibok.org/tools/outcome-and-learning/) to follow what happens next, including effort, delay and adverse consequences. A worksheet preserves selected accounts; it cannot fully assess routine skilled and embodied work. These candidate prompts supply no score, validated effect or additional capability. The [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/) explain the source support and proposed application.

"""

COMPANION_ADDITION = """### Review a consequential interpretation

Use these optional prompts within the existing Context and Knowledge Map when an uncertain explanation could change the next action. Reuse the case identifier and source references. Carry the action and subsequent observations into [Outcome and Learning Record 0.4](https://oibok.org/tools/outcome-and-learning/); a separate assessment form is unnecessary.

| Optional sensemaking review | Case evidence, owner and next action |
| --- | --- |
| Observed event or change; source, time and missing evidence | |
| Interpretation in use; credible alternative that could change the decision; distinguishing evidence | |
| People doing and receiving the work; consequential disagreement; absent or unheard accounts | |
| Meanings needed for the next action; specialist distinctions and unresolved differences to retain | |
| Decision owner and applicable authority; bounded action, limits and dependencies | |
| Revisit date or trigger; evidence that would challenge the account; responsible owner | |
| Later observations, effort, delay and adverse consequences; unresolved outcomes | |

Record evidence adequacy, compatible understandings, coordination and outcomes separately. Shared orientation does not require consensus, and silence does not establish agreement. State what remains unknown rather than filling a gap with an assumed explanation or successful result. If the prompts add burden or delay without helping the decision, record that finding too.

This record preserves selected explicit accounts. Routine skilled and embodied work needs observation in context and cannot be fully assessed through a worksheet. The [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/) support review and testing of these proposals. There is no scoring rule, demonstrated effect or new capability.

"""

SILVERGUM_ADDITION = """## 10 Illustrative review: an ambiguous booking signal

**Separate fictional illustration.** Under case SG-01, imagine the following situation outside the completed trial history. Its details do not amend SG-E01 to SG-E08 or OL-SG-01. No review or intervention has been performed in practice.

**Observation and ambiguity.** Imagine that a customer messages the coordinator, “Still waiting”, while a queue entry reads “approved”. These are the only initial observations in this illustration. The coordinator suspects that scheduling has overlooked an accepted job. The message does not establish what the customer expects, and the status does not establish scheduling acceptance.

**Interpretation and evidence.** Sales explains “approved” as customer agreement. Scheduling says it may still need the authorised scope revision. A further explanation is that the accepted job is waiting for a suitable crew. Check the customer-contact record, scope revision, receiver acceptance and crew roster before choosing between them. At this point, none has been checked in the illustration. The customer's understanding of the promised next step also remains unknown.

**Consequential disagreement.** Sales and scheduling can retain different explanations of the delay while recognising that customer agreement, receiver acceptance and a confirmed booking are different events. They still disagree about where this case stopped. Record both accounts and the evidence that would distinguish them. The coordinator cannot speak for the customer without checking their account.

**Bounded action and authority.** Within the existing fictional delegation, the service owner authorises a check of this single job. Sales is to verify the current scope; scheduling is to check acceptance and crew availability. The coordinator retains the customer promise and is to clarify the expected next step. No booking or scope amendment is authorised by the status label alone. This records an illustrative decision and intended responsibilities; it supplies no observation that they were carried out.

**Revisit and outcome.** Revisit when records arrive, a promised contact is due or a different scope revision appears. Record actual action, the customer's result, effort, delay and adverse consequences in Outcome and Learning Record 0.4 under the existing case identifier. Those observations are unknown here. Neither improved coordination nor a better outcome is established. Silvergum's earlier decision to defer AI design remains.

The [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/) explain this proposed application. Test its usefulness against the ordinary case record.

"""

GUIDE_HISTORY = """**Guide 0.7.12, 31 December 2026.** Organisational Sensemaking and Defensible Orientation. Chapter 3 adds a concise optional review of consequential interpretations, extending the existing treatment of orientation and compatible understanding. The Companion adds blank prompts within the existing inquiry; Silvergum adds a separate fictional illustration with unknown outcomes. The [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/) separate source findings from proposed practice. Earlier records, tables and figures are preserved. Outcome and Learning Record 0.4 remains the current tool. No additional capability, score, validated effect or completed field result is introduced. Independent review, intended-user testing and field evaluation remain pending.

"""

COMPANION_HISTORY = """Companion 0.7.12, 31 December 2026, accompanies Organisational Sensemaking and Defensible Orientation. Section 2 adds optional prompts for observed facts, interpretations, consequential disagreement, authority, bounded action and revisit triggers, reusing the case identifier and Outcome and Learning Record 0.4. The [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/) separate evidence adequacy, compatible understandings, coordination and outcomes. Earlier tables and fictional records are preserved. The prompts are candidates for review and testing, with no score or demonstrated effect. AI assistance supported preparation and consistency checking; independent review and field evaluation remain pending.

"""

SILVERGUM_HISTORY = """Case pack 0.7.12, 31 December 2026, accompanies Organisational Sensemaking and Defensible Orientation. Section 10 adds a separate fictional illustration of an ambiguous signal, competing explanations, an authorised bounded action and revisit triggers. Its action is illustrative and its outcome unknown. Earlier case bodies, evidence identifiers, observations, decisions and pending checks remain as recorded in 0.7.11, with current edition references updated. The [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/) do not validate the prompts or supply a field result.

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
        front = front.replace("\n28 December 2026\n", f"\n{DATE}\n", 1)
        front = replace_once(front, "This edition adds a named work question and separate representation-test findings in Chapter 3, informed by the [RI-06 review](https://oibok.org/research/ri-06/review/) and [candidate representation specification](https://oibok.org/research/ri-06/representation-specification/). These additions are proposed practice and supply no ontology validation or field result. The preceding edition added", "This edition adds optional sensemaking prompts and a fictional illustration, informed by the [RI-07 review](https://oibok.org/research/ri-07/review/) and [candidate specification](https://oibok.org/research/ri-07/specification/). These are proposals for review and testing, with no validated effect. Earlier representation checks remain, with their sources in Appendix D. An earlier edition added")
        before = f"Guide {VERSION} extends Chapter 3 with a named competency question and six separate findings, from representation coverage to durable organisational capability and outcomes. The Companion provides a short optional blank test record under the existing case identifier. Earlier human-AI comparisons in Chapters 5 and 6, and performance, decision and assessment guidance, remain. Silvergum is reissued with current edition references and unchanged fictional observations. The web and download editions contain the same Guide text."
        after = f"Guide {VERSION} adds an optional sensemaking review in Chapter 3, distinguishing evidence adequacy, compatible understandings, coordination and outcomes. The Companion provides matching prompts within the existing inquiry, using Outcome and Learning Record 0.4. Silvergum adds a separate fictional illustration with unknown outcomes. Earlier guidance and fictional records remain. The web and download editions contain the same Guide text."
        front = replace_once(front, before, after)
        front = replace_once(front, "### Choose which boundaries to preserve bridge or change\n\n", GUIDE_ADDITION + "### Choose which boundaries to preserve bridge or change\n\n")
        note = "**RI07.** [Organisational Sensemaking and Defensible Orientation](https://oibok.org/research/ri-07/), candidate working review, 31 December 2026. The [source register](https://oibok.org/research/ri-07/sources/) and [review](https://oibok.org/research/ri-07/review/) identify source support and limits. The [candidate specification](https://oibok.org/research/ri-07/specification/) proposes optional review prompts, without a validated measure or demonstrated OIBOK effect. It informs the Chapter 3 addition, Companion prompts and separate Silvergum illustration. Independent review and field evaluation remain future work.\n\n"
        front = replace_once(front, "### Toolkit and project records\n\n", note + "### Toolkit and project records\n\n")
        front = replace_once(front, f"version {VERSION}, Testing organisational representations, 28 December 2026,", f"version {VERSION}, {EDITION}, {DATE},")
        return front + boundary + GUIDE_HISTORY + history
    if book == "Working-Companion":
        boundary = "## 7 Sources and rights\n\n"
        front, history = old.split(boundary, 1)
        front = front.replace(PREVIOUS_VERSION, VERSION)
        front = front.replace("\n28 December 2026\n", f"\n{DATE}\n", 1)
        front = replace_once(front, "## 3 Carry the records forward\n\n", COMPANION_ADDITION + "## 3 Carry the records forward\n\n")
        history = replace_once(history, f"OIBOK Working Companion {PREVIOUS_VERSION}, Testing organisational representations, 28 December 2026,", f"OIBOK Working Companion {VERSION}, {EDITION}, {DATE},")
        return front + boundary + COMPANION_HISTORY + history
    boundary = "## Sources version and rights\n\n"
    front, history = old.split(boundary, 1)
    front = front.replace(PREVIOUS_VERSION, VERSION)
    front = replace_once(front, f"Case pack {VERSION} | 28 December 2026", f"Case pack {VERSION} | {DATE}")
    history = replace_once(history, f"and accompanies Guide {PREVIOUS_VERSION}.", f"and accompanies Guide {VERSION}.")
    history = replace_once(history, f"Silvergum worked case pack, draft {PREVIOUS_VERSION}, 28 December 2026,", f"Silvergum worked case pack, draft {VERSION}, {DATE},")
    return front + SILVERGUM_ADDITION + boundary + SILVERGUM_HISTORY + history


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
    assert [t._tbl.xml for t in old.tables] == [t._tbl.xml for t in new.tables], "Silvergum tables changed"
    before = previous.span(old, "1 Case index and sequence", "Sources version and rights")
    after = previous.span(new, "1 Case index and sequence", SILVERGUM_HEADING)
    assert [x.replace(PREVIOUS_VERSION, VERSION) for x in before] == after, "Earlier Silvergum case body changed"
    assert len(old.sections) == len(new.sections), "Original sections changed"
    assert len(old.inline_shapes) == len(new.inline_shapes), "Original figures changed"


def add_silvergum_contents(doc, book):
    if book != "Silvergum-Case-Pack":
        return
    heading = next(p for p in doc.paragraphs if p.text == SILVERGUM_HEADING)
    heading.paragraph_format.page_break_before = True
    anchor_name = "guide0712_sensemaking"
    bookmark_id = str(max(int(n.get(qn("w:id"))) for n in doc._element.iter(qn("w:bookmarkStart"))) + 1)
    start, end = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
    start.set(qn("w:id"), bookmark_id)
    start.set(qn("w:name"), anchor_name)
    end.set(qn("w:id"), bookmark_id)
    heading._p.insert(1, start)
    heading._p.append(end)
    contents = next(p for p in doc.paragraphs if p.text.startswith("9 Proposed follow-up") and "\t" in p.text)
    node = copy.deepcopy(contents._p)
    link = node.find(qn("w:hyperlink"))
    link.set(qn("w:anchor"), anchor_name)
    for child in list(link):
        link.remove(child)
    run, text = OxmlElement("w:r"), OxmlElement("w:t")
    text.text = SILVERGUM_HEADING
    run.append(text)
    link.append(run)
    contents._p.addnext(node)


def refine_added_content(doc, book):
    for table in doc.tables:
        if table.cell(0, 0).text != "Optional sensemaking review":
            continue
        widths = (3.55, 3.35)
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
        if p.text in ("Review an interpretation that could change the work", "Review a consequential interpretation"):
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.page_break_before = book == "Working-Companion"
        if p.text.startswith(("Guide 0.7.12, 31 December 2026.", "Companion 0.7.12, 31 December 2026,", "Case pack 0.7.12, 31 December 2026,")):
            p.paragraph_format.keep_together = True
    for part in doc.part.package.parts:
        if str(part.partname).startswith(("/word/header", "/word/footer")):
            for node in part.element.iter(qn("w:t")):
                if node.text:
                    node.text = node.text.replace("28 December 2026", DATE)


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
    add_silvergum_contents(doc, book)
    renderer.assert_source_text(doc, source)
    assert_preserved_records(book, original, doc)
    doc.save(target)
    shutil.copyfile(source, target.with_suffix(".md"))
    renderer.assert_preserved_parts(template, target)
    assert_preserved_records(book, original, Document(target))
    for p, digest in inputs.items():
        assert renderer.digest(p) == digest, f"Read-only input changed: {p}"
    result = {"book": book, "version": VERSION, "docx": str(target), "source": str(source), "original_tables": len(original.tables), "final_tables": len(doc.tables), "sections": len(doc.sections), "figures": len(doc.inline_shapes), "earlier_fictional_XML_preservation": "verified", "media_theme_styles": "byte-identical", "input_sha256": {str(p.relative_to(ROOT)): digest for p, digest in inputs.items()}}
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
