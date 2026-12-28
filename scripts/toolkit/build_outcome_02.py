"""Build Outcome and Learning Record 0.2 from its issued 0.1 Word template.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. The source Markdown provides the added
prompts and edition/source note. Existing styles, response spaces, tables and
the complete fictional example remain in the original template. Render the
result with the documents skill and inspect every page before release.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import re

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.text.paragraph import Paragraph


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.2.md"
TEMPLATE = ROOT / "downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.1.docx"
TARGET = ROOT / "downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.2.docx"
SITE = "https://oibok.org"


def one_paragraph(doc, text):
    matches = [p for p in doc.paragraphs if p.text == text]
    if len(matches) != 1:
        raise ValueError(f"Expected one paragraph: {text!r}, got {len(matches)}")
    return matches[0]


def replace_text(paragraph, old, new):
    """Change one text node without changing run or paragraph properties."""
    matches = [n for n in paragraph._p.iter(qn("w:t")) if n.text and old in n.text]
    if len(matches) != 1:
        raise ValueError(f"Expected one text-node match: {old!r}")
    matches[0].text = matches[0].text.replace(old, new, 1)


def md_section(markdown, heading, level=3):
    prefix = "#" * level + " " + heading + "\n\n"
    rest = markdown.split(prefix, 1)[1]
    return re.split(r"\n#{1," + str(level) + r"} ", rest, maxsplit=1)[0].strip()


def add_run(p, text, properties, bold=False, italic=False, link=None):
    r = OxmlElement("w:r")
    rpr = deepcopy(properties) if properties is not None else OxmlElement("w:rPr")
    for name, enabled in (("b", bold), ("i", italic)):
        if enabled:
            node = OxmlElement("w:" + name)
            rpr.append(node)
    if link:
        for node in list(rpr):
            if node.tag in (qn("w:color"), qn("w:u")):
                rpr.remove(node)
        color = OxmlElement("w:color")
        color.set(qn("w:val"), "194F6E")
        rpr.append(color)
        underline = OxmlElement("w:u")
        underline.set(qn("w:val"), "single")
        rpr.append(underline)
    r.append(rpr)
    node = OxmlElement("w:t")
    node.text = text
    node.set(qn("xml:space"), "preserve")
    r.append(node)
    if link:
        target = SITE + link if link.startswith("/") else link
        relation = p.part.relate_to(target, RT.HYPERLINK, is_external=True)
        hyperlink = OxmlElement("w:hyperlink")
        hyperlink.set(qn("r:id"), relation)
        hyperlink.append(r)
        p._p.append(hyperlink)
    else:
        p._p.append(r)


def patterned_paragraph(pattern, text, doc):
    """Clone template paragraph and character properties for new content."""
    element = deepcopy(pattern._p)
    properties = deepcopy(pattern.runs[0]._r.rPr) if pattern.runs else None
    for child in list(element):
        if child.tag != qn("w:pPr"):
            element.remove(child)
    p = Paragraph(element, doc._body)
    token = re.compile(r"(\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*|\*[^*]+\*)")
    for piece in token.split(text):
        if not piece:
            continue
        if piece.startswith("["):
            match = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", piece)
            add_run(p, match[1], properties, link=match[2])
        elif piece.startswith("**"):
            add_run(p, piece[2:-2], properties, bold=True)
        elif piece.startswith("*"):
            add_run(p, piece[1:-1], properties, italic=True)
        else:
            add_run(p, piece, properties)
    return p


def insert_before(anchor, paragraphs):
    for paragraph in paragraphs:
        anchor._p.addprevious(paragraph._p)


def main():
    original_hash = sha256(TEMPLATE.read_bytes()).hexdigest()
    md = SOURCE.read_text()
    doc = Document(TEMPLATE)
    normal = doc.paragraphs[3]
    heading1 = doc.paragraphs[2]
    heading2 = doc.paragraphs[19]
    prompt = doc.paragraphs[20]
    response_block = [deepcopy(p._p) for p in doc.paragraphs[21:24]]
    bullet = doc.paragraphs[7]
    pagebreak = deepcopy(doc.paragraphs[16]._p)
    original_tables = [deepcopy(t._tbl) for t in doc.tables]
    original_table_xml = [t._tbl.xml for t in doc.tables]
    fictional_start = one_paragraph(doc, "Harbour Services plan and results")._p
    fictional_xml = []
    current = fictional_start
    while current is not None and current.tag != qn("w:sectPr"):
        fictional_xml.append(bytes(current.xml, "utf-8"))
        current = current.getnext()

    replace_text(doc.paragraphs[1], "Practical toolkit version 0.1  |  22 November 2026",
                 "Outcome record version 0.2  |  28 December 2026")
    opening = md.split("## Using the outcome and learning record", 1)[0]
    status = next(p for p in opening.split("\n\n") if p.startswith("**Status:**"))
    explanation = next(p for p in opening.split("\n\n") if p.startswith("This edition adds"))
    word_link = next(p for p in opening.split("\n\n") if p.startswith("[Editable Word record"))
    insert_before(heading1, [patterned_paragraph(normal, p, doc)
                             for p in (status, explanation, word_link)])

    old_connection = one_paragraph(doc, next(p.text for p in doc.paragraphs
        if p.text.startswith("Primary chapters are 7 Outcomes")))
    new_connection = md_section(md, "OIBOK connection")
    replace_text(old_connection, old_connection.text, new_connection)

    def field(heading):
        body = md_section(md, heading).split("\n\n", 1)[0]
        return ([patterned_paragraph(heading2, heading, doc),
                 patterned_paragraph(prompt, body, doc)] +
                [Paragraph(deepcopy(p), doc._body) for p in response_block])

    measures = one_paragraph(doc, "Measures and decision rules")
    # Insert before the template's existing page break, retaining the plan page.
    plan_end = Paragraph(measures._p.getprevious(), doc._body)
    insert_before(plan_end, field("Assignment access and use"))
    insert_before(one_paragraph(doc, "Competing explanations and uncertainty"),
                  field("Exposure and effect interpretation"))

    # Append a new source page; never rewrite the illustrative case blocks.
    sect = doc._element.body.sectPr
    sect.addprevious(deepcopy(pagebreak))
    sect.addprevious(patterned_paragraph(heading1, "Source and edition notes", doc)._p)
    appendix = md_section(md, "Source and edition notes", level=2)
    chunks = appendix.split("\n\n")
    for chunk in chunks:
        if chunk.startswith("| Edition |"):
            rows = [line for line in chunk.splitlines() if not line.startswith("| ---")]
            values = [[cell.strip() for cell in line.strip("|").split("|")] for line in rows]
            tbl = deepcopy(original_tables[0])
            for row in list(tbl.tr_lst)[len(values):]:
                tbl.remove(row)
            for row, row_values in zip(tbl.tr_lst, values):
                for cell in list(row.tc_lst)[3:]:
                    row.remove(cell)
                for cell, value in zip(row.tc_lst, row_values):
                    nodes = list(cell.iter(qn("w:t")))
                    nodes[0].text = value
                    for node in nodes[1:]:
                        node.text = ""
            grid = tbl.tblGrid
            for child in list(grid)[3:]:
                grid.remove(child)
            widths = (0.65, 1.40, 4.95)
            for column, width in zip(grid.gridCol_lst, widths):
                column.set(qn("w:w"), str(round(width * 1440)))
            for row in tbl.tr_lst:
                for cell, width in zip(row.tc_lst, widths):
                    cell.tcPr.tcW.set(qn("w:w"), str(round(width * 1440)))
            sect.addprevious(tbl)
        elif chunk.startswith("- "):
            for item in chunk.split("\n- "):
                item = item.removeprefix("- ")
                sect.addprevious(patterned_paragraph(bullet, item, doc)._p)
        else:
            sect.addprevious(patterned_paragraph(normal, chunk, doc)._p)

    for section in doc.sections:
        for p in section.footer.paragraphs:
            for node in p._p.iter(qn("w:t")):
                if node.text and "Toolkit v0.1" in node.text:
                    node.text = node.text.replace("Toolkit v0.1", "Record v0.2")
    doc.core_properties.title = "Outcome and Learning Record"
    doc.core_properties.subject = "Published practice resource — RI-01 update; unvalidated"
    doc.core_properties.version = "0.2"
    doc.core_properties.modified = datetime(2026, 12, 28, tzinfo=timezone.utc)
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.comments = (
        "Version 0.2 adds assignment/access/use and exposure/effect prompts. "
        "It is not independently field-validated. Historical illustrative case unchanged."
    )
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    doc.save(TARGET)

    # Check the existing case and all four original tables are byte-for-byte
    # identical at XML-element level; final ZIP containers can differ.
    check = Document(TARGET)
    current = one_paragraph(check, "Harbour Services plan and results")._p
    for expected in fictional_xml:
        if bytes(current.xml, "utf-8") != expected:
            raise AssertionError("An original fictional example block changed")
        current = current.getnext()
    for before, after in zip(original_table_xml, check.tables[:4]):
        assert before == after._tbl.xml, "An original table changed"
    assert sha256(TEMPLATE.read_bytes()).hexdigest() == original_hash, "Template changed"
    all_text = "\n".join(p.text for p in check.paragraphs)
    for heading in ("Assignment access and use", "Exposure and effect interpretation"):
        assert md_section(md, heading).split("\n\n", 1)[0] in all_text
    assert "13 November 2025" in all_text and "24 August 2026" in all_text
    assert "453-person" in all_text and "444-person" in all_text
    print(f"Built {TARGET}")
    print(f"Template SHA256 unchanged: {original_hash}")
    print(f"Original example XML and {len(original_tables)} original tables preserved")


if __name__ == "__main__":
    main()
