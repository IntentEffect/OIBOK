"""Build the 11 December learning and changed-conditions practice editions.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Issued 0.7.2 Word documents supply the
Guide templates; their source files and downloads remain unchanged. The two
pilot documents use the existing branded pilot builder. Render all results,
refresh static contents with build_editorial_update.py --toc, render again and
inspect every final page before copying the rendered PDFs into downloads.
"""
from __future__ import annotations

import argparse
import re
import shutil

from docx import Document
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

import build_readability_update as base
import build_workforce_update as pilot
from build_evidence_watch_update import format_added_tables

ROOT = base.ROOT
VERSION = "0.7.3"
PREVIOUS_VERSION = "0.7.2"
PILOT_VERSION = "0.2"
DATE = "11 December 2026"
EDITION = "Learning and changed conditions"


def update_furniture(doc):
    """Change current running metadata, retaining historical body records."""
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = re.sub(r"DRAFT \d+(?:\.\d+)*", "DRAFT " + VERSION, node.text)
                node.text = node.text.replace("10 December 2026", DATE)
    doc.core_properties.author = "OIBOK contributors"
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.keywords = f"OIBOK, organisational intelligence, practice, draft {VERSION}"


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
    base.refine_pagination(doc, book)
    doc.core_properties.version = VERSION
    doc.core_properties.comments = EDITION + ". Proposed practice; independent review and field evaluation remain pending."
    doc.save(target)
    shutil.copyfile(source, target.with_suffix(".md"))


def build_pilot(source, stem, title, subtitle, summary, records=False):
    target = ROOT / f"downloads/pilots/{stem}-{PILOT_VERSION}.docx"
    pilot.DATE = DATE
    pilot.build_pilot(source, str(target.relative_to(ROOT)), title, subtitle, summary, records)
    doc = Document(target)
    pilot.replace_paragraph(doc.paragraphs[4], f"Pilot {PILOT_VERSION} | DRAFT · Prepared for use")
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = node.text.replace("PILOT 0.1", "PILOT " + PILOT_VERSION)
    doc.core_properties.version = PILOT_VERSION
    doc.core_properties.author = "OIBOK contributors"
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.comments = "Prepared practice materials. Access to practice, feedback and later judgement; no participant data or field results."
    # The original Guide template carries figures removed from these pilot
    # documents. Drop only unreferenced image relationships, preserving every
    # image actually used by the body and the separate header/footer parts.
    used = {value for element in doc.element.iter() for key, value in element.attrib.items()
            if key.startswith("{" + "http://schemas.openxmlformats.org/officeDocument/2006/relationships" + "}")}
    for rid, relationship in list(doc.part.rels.items()):
        if relationship.reltype == RT.IMAGE and rid not in used:
            doc.part.drop_rel(rid)
    doc.save(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", choices=list(base.BOOKS), action="append")
    parser.add_argument("--pilots-only", action="store_true")
    args = parser.parse_args()
    if not args.pilots_only:
        for book in args.book or base.BOOKS:
            build_book(book)
    if not args.book:
        build_pilot("content/research/workforce-development-pilot.md",
                    "OIBOK-Workforce-Development-Pilot", "Work and expertise pilot",
                    "Test a work change and the review that informs it",
                    "Plan a bounded inquiry into workflow outcomes, access to practice, required judgement and the contribution of OIBOK.")
        build_pilot("content/tools/workforce-development-review.md",
                    "OIBOK-Workforce-Development-Records", "Work and learning records",
                    "Record the comparison practice and later evidence",
                    "Seven editable records for a local pilot. Keep completed case information in your authorised workspace.", records=True)


if __name__ == "__main__":
    main()
