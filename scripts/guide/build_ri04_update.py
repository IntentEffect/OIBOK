"""Build RI-04 Guide 0.7.9 downloads from the issued 0.7.8 Word templates.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Markdown sources and earlier editions are
read-only inputs. Existing covers, figures, styles, sections and fictional case
records are preserved. --render builds first and final renders, updates the
static contents from the first PDF, and copies the final PDF into downloads.
Every final page still requires visual inspection before publication.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

import build_editorial_update as editorial
import build_readability_update as base
from build_adaptation_update import new_nodes, size_comparison_tables
from build_evidence_watch_update import format_added_tables
from build_outcomes_update import keep_decision_with_review, refine_source_notes

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.9"
PREVIOUS_VERSION = "0.7.8"
DATE = "28 December 2026"
EDITION = "Performance across a population and period"
BOOKS = dict(base.BOOKS)
DEFAULT_RENDER_ROOT = ROOT.parent / "ri04-guide-work" / "guide079_render"
DEFAULT_RENDERER = Path(os.environ.get(
    "DOCUMENTS_SKILL_DIR", "/home/agent/.codex/skills/builtins/documents"
)) / "render_docx.py"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paths(book):
    stem = BOOKS[book]
    return (
        ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md",
        ROOT / f"content/guide/{stem}-draft-{VERSION}.md",
        ROOT / f"downloads/guide/OIBOK-{book}-Draft-{PREVIOUS_VERSION}.docx",
        ROOT / f"downloads/guide/OIBOK-{book}-Draft-{VERSION}.docx",
    )


def update_furniture(doc):
    """Update current edition metadata without rewriting historical body notes."""
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = re.sub(r"DRAFT \d+(?:\.\d+)*", "DRAFT " + VERSION, node.text)
                node.text = node.text.replace("26 December 2026", DATE)
    doc.core_properties.version = VERSION
    doc.core_properties.author = "OIBOK contributors"
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.keywords = (
        f"OIBOK, organisational intelligence, practice, draft {VERSION}"
    )
    doc.core_properties.comments = (
        EDITION + ". Proposed practice; independent review and field evaluation remain pending."
    )


def assert_preserved_parts(template, target):
    """Check unchanged style definitions and original embedded figure payloads."""
    with ZipFile(template) as old, ZipFile(target) as new:
        old_media = {n: old.read(n) for n in old.namelist()
                     if n.startswith("word/media/")}
        new_media = {n: new.read(n) for n in new.namelist()
                     if n.startswith("word/media/")}
        if old_media != new_media:
            raise AssertionError("An original embedded figure changed")
        for name in ("word/styles.xml", "word/theme/theme1.xml"):
            if name in old.namelist() and old.read(name) != new.read(name):
                raise AssertionError(f"Template formatting changed: {name}")


def assert_source_text(doc, source):
    text = editorial.norm(
        " ".join(p.text for p in doc.paragraphs) + " " +
        " ".join(cell.text for table in doc.tables
                 for row in table.rows for cell in row.cells)
    )
    for block in editorial.ast(source.read_text()):
        for piece in base.source_pieces(block):
            if editorial.norm(piece) not in text:
                raise AssertionError(f"Missing source text: {piece[:160]}")


def restart_practical_checks(doc):
    """Give the three practical checks their own native numbered sequence."""
    checks = [p for p in doc.paragraphs if p.text.startswith(
        ("Reuse: follow a later relevant case.",
         "Succession: ask another suitably prepared person",
         "Changed conditions: examine a relevant variation")
    )]
    if len(checks) != 3:
        raise AssertionError("Expected three practical checks")
    numbering = doc.part.numbering_part.element
    inherited_id = checks[0].style.element.pPr.numPr.numId.val
    definition = next(n for n in numbering.findall(qn("w:num"))
                      if int(n.get(qn("w:numId"))) == inherited_id)
    abstract_id = definition.find(qn("w:abstractNumId")).get(qn("w:val"))
    number_id = max(int(n.get(qn("w:numId"))) for n in
                    numbering.findall(qn("w:num"))) + 1
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(number_id))
    abstract = OxmlElement("w:abstractNumId")
    abstract.set(qn("w:val"), abstract_id)
    num.append(abstract)
    override = OxmlElement("w:lvlOverride")
    override.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:startOverride")
    start.set(qn("w:val"), "1")
    override.append(start)
    num.append(override)
    numbering.append(num)
    for paragraph in checks:
        properties = paragraph._p.get_or_add_pPr().get_or_add_numPr()
        properties.get_or_add_ilvl().val = 0
        properties.get_or_add_numId().val = number_id


def build_book(book):
    old_source, source, template, target = paths(book)
    inputs = {p: digest(p) for p in (old_source, source, template)}
    old_md, new_md = old_source.read_text(), source.read_text()
    original = Document(template)
    original_new_nodes = base.new_nodes
    try:
        # The adaptation helper copies a matching native table and supports
        # two-column records without imposing three-column widths.
        base.new_nodes = new_nodes
        doc = base.patch_edition(old_md, new_md, template, target)
    finally:
        base.new_nodes = original_new_nodes
    update_furniture(doc)
    format_added_tables(doc, old_md, new_md)
    size_comparison_tables(doc)
    base.refine_pagination(doc, book)
    refine_source_notes(doc, book)
    if book == "Working-Companion":
        # Compact only the added optional table's paragraph padding so that
        # the section does not end with a two-line continuation before a figure.
        for table in doc.tables:
            if table.cell(0, 0).text == "Optional observation":
                for row in table.rows:
                    for cell in row.cells:
                        for paragraph in cell.paragraphs:
                            paragraph.paragraph_format.space_before = Pt(2)
                            paragraph.paragraph_format.space_after = Pt(2)
        in_history = False
        for paragraph in doc.paragraphs:
            if paragraph.text.startswith("Companion 0.6.3, 28 November 2026,"):
                paragraph.paragraph_format.page_break_before = False
            elif paragraph.text == "Define an independent decision criterion":
                paragraph.paragraph_format.page_break_before = True
            elif paragraph.text == "Record performance across a population and period":
                paragraph.paragraph_format.page_break_before = False
            elif paragraph.text.startswith("Keep the observations, missing outcomes, limits, decision, corrective actions"):
                # Keep the complete closing handover instruction together
                # before the template's landscape figure section.
                paragraph.paragraph_format.keep_with_next = True
                paragraph.paragraph_format.keep_together = True
            elif paragraph.text.startswith("Before handing over, ask the receiving person"):
                paragraph.paragraph_format.keep_together = True
            if paragraph.text == "7 Sources and rights":
                in_history = True
            elif in_history and paragraph.style.name == "Normal":
                paragraph.paragraph_format.space_after = Pt(2)
                paragraph.paragraph_format.line_spacing = 1.0
    if book == "Silvergum-Case-Pack":
        # Keep the growing edition history and licence together without
        # changing the historical text, type size or template style definitions.
        in_history = False
        in_evaluation = False
        for paragraph in doc.paragraphs:
            if paragraph.text == "Sources version and rights":
                in_history = True
            elif paragraph.text == "4 Completed Outcome and Learning Record OL-SG-01":
                in_evaluation = True
            elif paragraph.text == "5 Completed exception and ownership records":
                in_evaluation = False
            elif (in_history or in_evaluation) and paragraph.style.name == "Normal":
                paragraph.paragraph_format.space_after = Pt(4)
                paragraph.paragraph_format.line_spacing = 1.05
    keep_decision_with_review(doc, book)
    if book in ("Guide", "Working-Companion"):
        # The expanded preparation note must not leave a two-line page before
        # the next front-matter section. Keep type sizes and wording intact.
        start = ("Purpose and publication status" if book == "Guide"
                 else "Purpose and status")
        end = "Publication rights" if book == "Guide" else "Contents"
        in_purpose = False
        for paragraph in doc.paragraphs:
            if paragraph.text == start:
                in_purpose = True
            elif in_purpose and paragraph.text == end:
                break
            elif in_purpose and paragraph.style.name == "Normal":
                paragraph.paragraph_format.space_after = Pt(2)
                paragraph.paragraph_format.line_spacing = 1.0
    if book == "Guide":
        restart_practical_checks(doc)
        # Retain the closing review question with its fictional worked example
        # using local spacing, without changing any observation or decision.
        in_booking_example = False
        for paragraph in doc.paragraphs:
            if paragraph.text == "Worked decision: a booking handoff":
                in_booking_example = True
            elif in_booking_example and paragraph.style.name == "Heading 1":
                break
            elif in_booking_example and paragraph.style.name == "Normal":
                paragraph.paragraph_format.space_after = Pt(4)
                paragraph.paragraph_format.line_spacing = 1.05
                if paragraph.text.startswith(("The service manager", "RI-03 interpretation of this example.")):
                    paragraph.paragraph_format.keep_with_next = True
                    paragraph.paragraph_format.keep_together = True
                elif paragraph.text.startswith("Review question."):
                    paragraph.paragraph_format.keep_together = True
        # Keep the O6 source note intact rather than stranding its final word
        # on the next page. This changes pagination only, not source content.
        source_notes = [p for p in doc.paragraphs if p.text.startswith(
            "O6. Execution and Operational Reliability."
        )]
        if len(source_notes) != 1:
            raise AssertionError("Expected one O6 source paragraph")
        source_notes[0].paragraph_format.keep_together = True
    if len(doc.sections) != len(original.sections):
        raise AssertionError("The template section structure changed")
    if len(doc.inline_shapes) != len(original.inline_shapes):
        raise AssertionError("The template figure count changed")
    assert_source_text(doc, source)
    target.parent.mkdir(parents=True, exist_ok=True)
    doc.save(target)
    shutil.copyfile(source, target.with_suffix(".md"))
    assert_preserved_parts(template, target)
    for p, before in inputs.items():
        if digest(p) != before:
            raise AssertionError(f"Read-only input changed: {p}")
    print(json.dumps({
        "book": book, "version": VERSION,
        "docx": str(target), "markdown": str(target.with_suffix(".md")),
        "sections": len(doc.sections), "figures": len(doc.inline_shapes),
        "source_sha256": inputs[source],
        "input_preservation": "verified",
    }), flush=True)
    return target


def toc_entries(path, pdf):
    """Verify the static page references against the final rendered headings."""
    import fitz

    doc = Document(path)
    headings = []
    with fitz.open(pdf) as pages:
        for number, page in enumerate(pages, 1):
            for block in page.get_text("dict")["blocks"]:
                if "lines" not in block:
                    continue
                lines = []
                for line in block["lines"]:
                    if max((s["size"] for s in line["spans"]), default=0) >= 16:
                        lines.append(editorial.norm(
                            "".join(s["text"] for s in line["spans"])
                        ))
                if lines:
                    headings.append((number, editorial.norm(" ".join(lines))))
    entries = []
    for paragraph in doc.paragraphs:
        if not paragraph._p.findall(qn("w:hyperlink")) or "\t" not in paragraph.text:
            continue
        label, value = paragraph.text.split("\t", 1)
        label, value = editorial.norm(label), editorial.norm(value)
        found = [number for number, text in headings
                 if text == label or text.replace("- ", "-") == label]
        if len(found) != 1 or value != str(found[0]):
            raise AssertionError(
                f"Final TOC mismatch for {label}: listed {value}, rendered {found}"
            )
        entries.append({"heading": label, "page": found[0]})
    return entries


def render_book(book, render_root, renderer):
    import fitz

    _, source, template, target = paths(book)
    if not target.exists():
        raise FileNotFoundError(f"Build the DOCX before rendering: {target}")
    if not renderer.exists():
        raise FileNotFoundError(f"Document renderer not found: {renderer}")
    template_hash = digest(template)
    source_hash = digest(source)
    book_root = render_root / BOOKS[book]
    first, final = book_root / "first", book_root / "final"
    for out in (first, final):
        out.mkdir(parents=True, exist_ok=True)
        # Remove only stale generated page images for this edition's render.
        for old_image in out.glob("page-*.png"):
            old_image.unlink()
    command = [sys.executable, str(renderer), str(target), "--emit_pdf"]
    subprocess.run(command + ["--output_dir", str(first)], check=True)
    editorial.update_toc(target, first / (target.stem + ".pdf"))
    subprocess.run(command + ["--output_dir", str(final)], check=True)
    final_pdf = final / (target.stem + ".pdf")
    entries = toc_entries(target, final_pdf)
    assert_source_text(Document(target), source)
    assert_preserved_parts(template, target)
    if digest(template) != template_hash or digest(source) != source_hash:
        raise AssertionError("A read-only render input changed")
    shutil.copyfile(final_pdf, target.with_suffix(".pdf"))
    with fitz.open(final_pdf) as pdf:
        page_count = len(pdf)
    image_count = len(list(final.glob("page-*.png")))
    if image_count != page_count:
        raise AssertionError(f"Rendered pages {page_count}, images {image_count}")
    result = {
        "book": book, "version": VERSION, "pages": page_count,
        "docx": str(target), "markdown": str(target.with_suffix(".md")),
        "pdf": str(target.with_suffix(".pdf")),
        "final_render": str(final), "toc_entries": entries,
        "visual_review": "required before publication",
    }
    (book_root / "render-summary.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    )
    print(json.dumps(result, ensure_ascii=False), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", choices=list(BOOKS), action="append")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--render", action="store_true",
                      help="Build and render, refresh contents, then render final PDFs")
    mode.add_argument("--render-only", action="store_true",
                      help="Render already built DOCX editions through both passes")
    parser.add_argument("--render-root", type=Path, default=DEFAULT_RENDER_ROOT)
    parser.add_argument("--renderer", type=Path, default=DEFAULT_RENDERER)
    args = parser.parse_args()
    for book in args.book or BOOKS:
        if not args.render_only:
            build_book(book)
        if args.render or args.render_only:
            render_book(book, args.render_root.resolve(), args.renderer.resolve())


if __name__ == "__main__":
    main()
