"""Build the 26 December adaptive arrangements and representation editions.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Issued 0.7.4 Word documents supply
the templates. Render the results, refresh their static contents with
build_editorial_update.py --toc, render again and inspect the final pages.
Earlier editions and completed fictional records remain unchanged.
"""
from __future__ import annotations

import argparse
import copy
import re
import shutil

from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt
from docx.table import Table

import build_editorial_update as editorial
import build_readability_update as base
from build_evidence_watch_update import format_added_tables
from build_outcomes_update import keep_decision_with_review, refine_source_notes

ROOT = base.ROOT
VERSION = "0.7.5"
PREVIOUS_VERSION = "0.7.4"
DATE = "26 December 2026"
EDITION = "Adaptive arrangements and knowledge representations"


def new_nodes(doc, block):
    """Retain the template's table design for comparison tables of any width."""
    if block["t"] != "Table":
        return editorial.new_nodes(doc, block)
    source_rows = editorial.rows(block)
    count = len(source_rows[0])
    template = next((t for t in doc.tables if len(t.columns) == count), doc.tables[0])
    node = copy.deepcopy(template._tbl)
    table = Table(node, doc._body)
    exemplars = [copy.deepcopy(template.rows[0]._tr),
                 copy.deepcopy(template.rows[-1]._tr)]
    for row in list(table.rows):
        node.remove(row._tr)
    grid = node.find(qn("w:tblGrid"))
    for child in list(grid):
        grid.remove(child)
    for _ in range(count):
        column = OxmlElement("w:gridCol")
        column.set(qn("w:w"), str(round(6.9 * 1440 / count)))
        grid.append(column)
    for i, source in enumerate(source_rows):
        exemplar = exemplars[0 if i == 0 else 1]
        tr = copy.deepcopy(exemplar)
        cells = [copy.deepcopy(c) for c in exemplar.findall(qn("w:tc"))]
        for cell in tr.findall(qn("w:tc")):
            tr.remove(cell)
        for j in range(count):
            cell = copy.deepcopy(cells[min(j, len(cells) - 1)])
            properties = cell.find(qn("w:tcPr"))
            if properties is not None:
                for span in list(properties.findall(qn("w:gridSpan"))):
                    properties.remove(span)
            tr.append(cell)
        node.append(tr)
        for cell, blocks in zip(table.rows[-1].cells, source):
            editorial.fill_cell(doc, cell, blocks, header=i == 0)
    return [node]


def update_furniture(doc):
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = re.sub(r"DRAFT \d+(?:\.\d+)*", "DRAFT " + VERSION, node.text)
                node.text = node.text.replace("18 December 2026", DATE)
    doc.core_properties.author = "OIBOK contributors"
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.keywords = f"OIBOK, organisational intelligence, practice, draft {VERSION}"


def size_comparison_tables(doc):
    for table in doc.tables:
        if len(table.columns) == 5 and table.cell(0, 0).text == "Observation":
            widths = (2.1, 1.1, 1.1, 1.1, 1.5)
        elif len(table.columns) == 2 and table.cell(0, 0).text == "Observation":
            widths = (3.35, 3.55)
        else:
            continue
        table.autofit = False
        for column, width in zip(table.columns, widths):
            column.width = Inches(width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)


def add_case_pack_contents(doc, book):
    """Give the new rehearsal the same linked contents entry as earlier sections."""
    if book != "Silvergum-Case-Pack":
        return
    label = "9 Proposed follow-up exercise: change the working arrangement"
    heading = next(p for p in doc.paragraphs if p.text == label)
    heading.paragraph_format.page_break_before = True
    anchor_name = "guide075_arrangement"
    bookmark_id = str(max(int(n.get(qn("w:id")))
                          for n in doc._element.iter(qn("w:bookmarkStart"))) + 1)
    start, end = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
    start.set(qn("w:id"), bookmark_id)
    start.set(qn("w:name"), anchor_name)
    end.set(qn("w:id"), bookmark_id)
    heading._p.insert(1, start)
    heading._p.append(end)
    contents = next(p for p in doc.paragraphs
                    if p.text.startswith("8 Proposed follow-up") and "\t" in p.text)
    node = copy.deepcopy(contents._p)
    link = node.find(qn("w:hyperlink"))
    link.set(qn("w:anchor"), anchor_name)
    for child in list(link):
        link.remove(child)
    run, text = OxmlElement("w:r"), OxmlElement("w:t")
    text.text = label
    run.append(text)
    link.append(run)
    contents._p.addnext(node)


def build_book(book):
    stem = base.BOOKS[book]
    source = ROOT / f"content/guide/{stem}-draft-{VERSION}.md"
    previous = ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md"
    template = ROOT / f"downloads/guide/OIBOK-{book}-Draft-{PREVIOUS_VERSION}.docx"
    target = ROOT / f"downloads/guide/OIBOK-{book}-Draft-{VERSION}.docx"
    old_md, new_md = previous.read_text(), source.read_text()
    original_new_nodes = base.new_nodes
    try:
        base.new_nodes = new_nodes
        doc = base.patch_edition(old_md, new_md, template, target)
    finally:
        base.new_nodes = original_new_nodes
    update_furniture(doc)
    format_added_tables(doc, old_md, new_md)
    size_comparison_tables(doc)
    add_case_pack_contents(doc, book)
    base.refine_pagination(doc, book)
    refine_source_notes(doc, book)
    if book == "Working-Companion":
        for paragraph in doc.paragraphs:
            if paragraph.text.startswith("Companion 0.6.3, 28 November 2026,"):
                paragraph.paragraph_format.page_break_before = False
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
