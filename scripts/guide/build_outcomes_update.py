"""Build the 18 December AI contribution and recipient outcomes editions.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Issued 0.7.3 Word documents supply the
templates; their source files and downloads remain unchanged. Render all three
results, refresh static contents with build_editorial_update.py --toc, render
again and inspect every final page before copying the rendered PDFs into
downloads. No pilot or completed fictional record is changed by this builder.
"""
from __future__ import annotations

import argparse
import re
import shutil

from docx.oxml.ns import qn
from docx.shared import Inches, Pt

import build_readability_update as base
from build_evidence_watch_update import format_added_tables

ROOT = base.ROOT
VERSION = "0.7.4"
PREVIOUS_VERSION = "0.7.3"
DATE = "18 December 2026"
EDITION = "AI contribution and recipient outcomes"


def update_furniture(doc):
    """Change current running metadata, retaining historical body records."""
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = re.sub(r"DRAFT \d+(?:\.\d+)*", "DRAFT " + VERSION, node.text)
                node.text = node.text.replace("11 December 2026", DATE)
    doc.core_properties.author = "OIBOK contributors"
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.keywords = f"OIBOK, organisational intelligence, practice, draft {VERSION}"


def format_observation_record(doc):
    """Give the seven optional prompts and blank evidence column usable space."""
    for table in doc.tables:
        if len(table.columns) != 2 or table.cell(0, 0).text != "Observation":
            continue
        if not table.cell(0, 1).text.startswith("Evidence, time, responsible person"):
            continue
        widths = (3.35, 3.55)
        for column, width in zip(table.columns, widths):
            column.width = Inches(width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)


def refine_source_notes(doc, book):
    """Keep the Companion credit with its expanded version record."""
    if book != "Working-Companion":
        return
    selected = False
    for paragraph in doc.paragraphs:
        if paragraph.text == "7 Sources and rights":
            selected = True
        if selected and paragraph.style.name == "Normal" and paragraph.text.strip():
            paragraph.paragraph_format.space_after = Pt(3)
            paragraph.paragraph_format.line_spacing = 1.05


def keep_decision_with_review(doc, book):
    """Avoid a short review-question-only continuation after Chapter 6."""
    if book != "Guide":
        return
    matches = [p for p in doc.paragraphs
               if p.text.startswith("The service manager")
               and "decision was to adapt and extend the limited trial" in p.text]
    if len(matches) != 1:
        raise ValueError("Expected one Chapter 6 decision paragraph")
    matches[0].paragraph_format.keep_with_next = True


def build_book(book):
    stem = base.BOOKS[book]
    source = ROOT / f"content/guide/{stem}-draft-{VERSION}.md"
    previous = ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md"
    template = ROOT / f"downloads/guide/OIBOK-{book}-Draft-{PREVIOUS_VERSION}.docx"
    target = ROOT / f"downloads/guide/OIBOK-{book}-Draft-{VERSION}.docx"
    old_md, new_md = previous.read_text(), source.read_text()
    doc = base.patch_edition(old_md, new_md, template, target)
    update_furniture(doc)
    format_added_tables(doc, old_md, new_md)
    format_observation_record(doc)
    base.refine_pagination(doc, book)
    refine_source_notes(doc, book)
    keep_decision_with_review(doc, book)
    doc.core_properties.version = VERSION
    doc.core_properties.comments = EDITION + ". Proposed practice; independent review and field evaluation remain pending."
    doc.save(target)
    shutil.copyfile(source, target.with_suffix(".md"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", choices=list(base.BOOKS), action="append")
    args = parser.parse_args()
    for book in args.book or base.BOOKS:
        build_book(book)


if __name__ == "__main__":
    main()
