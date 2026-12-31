#!/usr/bin/env python3
"""Build the Practice Library readiness downloads from canonical Markdown.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Pandoc creates native document structure;
python-docx applies the publication's existing typography and table treatment.
Render and inspect every final page before publishing the generated documents.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "content/practice"
OUTPUT = ROOT / "downloads/practice/readiness"
PARTS = [
    ("readiness.md", "1. Use the playbook"),
    ("readiness-facilitation.md", "2. Prepare and facilitate the session"),
    ("readiness-worked-example.md", "3. Examine the worked example"),
    ("readiness-worksheet.md", "4. Record the decision and next check"),
]


def portable(text: str) -> str:
    return re.sub(r"\]\((/[^)]*)\)", r"](https://oibok.org\1)", text)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_font(style, size: float, bold=False):
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string("18212A")
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn("w:" + key), None)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn("w:" + key), "Times New Roman")


def add_page_field(paragraph):
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    paragraph._p.append(field)


def document_style(doc, name):
    for style in doc.styles:
        if style.name.casefold() == name.casefold():
            return style
    return doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)


def format_document(path: Path, title: str, pack: bool):
    doc = Document(path)
    doc.core_properties.title = title
    doc.core_properties.author = "OIBOK"
    doc.core_properties.subject = "Practice draft 0.1, 1 January 2027"
    doc.core_properties.comments = "Prepared with AI assistance. Independent practitioner review and field validation remain pending."
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11)
        section.top_margin = section.bottom_margin = Inches(0.8)
        section.left_margin = section.right_margin = Inches(0.8)
        section.header_distance = section.footer_distance = Inches(0.35)
        for container in (section.header, section.footer):
            for child in list(container._element):
                container._element.remove(child)
        hp = section.header.add_paragraph("OIBOK practice draft 0.1")
        hp.style = document_style(doc, "Header")
        fp = section.footer.add_paragraph("For practitioner review")
        fp.paragraph_format.tab_stops.add_tab_stop(Inches(6.9), WD_TAB_ALIGNMENT.RIGHT)
        fp.add_run("\t")
        add_page_field(fp)
        fp.style = document_style(doc, "Footer")
    for name in ("Normal", "Body Text", "First Paragraph", "Compact", "List Paragraph"):
        if name in doc.styles:
            st = doc.styles[name]
            set_font(st, 12)
            st.paragraph_format.line_spacing = 1.1
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.space_after = Pt(6)
            st.paragraph_format.widow_control = True
    for name, size in (("Title", 19), ("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 12)):
        st = document_style(doc, name)
        set_font(st, size, True)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.space_before = Pt(13)
        st.paragraph_format.space_after = Pt(6)
        for border in st.element.xpath("./w:pPr/w:pBdr/w:bottom"):
            border.set(qn("w:val"), "nil")
    for name in ("Header", "Footer"):
        set_font(document_style(doc, name), 9)
    if doc.paragraphs:
        doc.paragraphs[0].style = document_style(doc, "Title")
    for paragraph in doc.paragraphs:
        if pack and paragraph.style.name == "Heading 1":
            paragraph.paragraph_format.page_break_before = True
        for run in paragraph.runs:
            # Match plain metadata to the document's prose treatment.
            if " · " in run.text or " | " in run.text:
                run.text = run.text.replace(" · ", ", ").replace(" | ", ", ")
    usable = doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin
    for table in doc.tables:
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        table.autofit = False
        count = len(table.columns)
        weights = {2: [0.36, 0.64], 3: [0.25, 0.43, 0.32], 4: [0.18, 0.29, 0.28, 0.25], 5: [0.15, 0.25, 0.23, 0.20, 0.17]}.get(count, [1 / count] * count)
        for col, weight in zip(table.columns, weights):
            col.width = int(usable * weight)
        pr = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = OxmlElement("w:" + edge)
            for key, value in (("val", "single"), ("sz", "4"), ("color", "D9D9D9")):
                el.set(qn("w:" + key), value)
            borders.append(el)
        for old in list(pr.findall(qn("w:tblBorders"))):
            pr.remove(old)
        pr.append(borders)
        for ri, row in enumerate(table.rows):
            trpr = row._tr.get_or_add_trPr()
            trpr.append(OxmlElement("w:cantSplit"))
            if ri == 0 and trpr.find(qn("w:tblHeader")) is None:
                trpr.append(OxmlElement("w:tblHeader"))
            for ci, cell in enumerate(row.cells):
                cell.width = int(usable * weights[ci])
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
                cpr = cell._tc.get_or_add_tcPr()
                margins = OxmlElement("w:tcMar")
                for side, amount in (("top", "70"), ("bottom", "70"), ("left", "90"), ("right", "90")):
                    el = OxmlElement("w:" + side)
                    el.set(qn("w:w"), amount)
                    el.set(qn("w:type"), "dxa")
                    margins.append(el)
                cpr.append(margins)
                if ri == 0:
                    shade = OxmlElement("w:shd")
                    shade.set(qn("w:fill"), "E8EDF0")
                    cpr.append(shade)
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.05
                    p.paragraph_format.keep_with_next = ri == 0
                    for run in p.runs:
                        run.font.name = "Times New Roman"
                        run.font.size = Pt(10.5 if count < 5 else 10)
                        if ri == 0:
                            run.bold = True
                if not cell.text.strip() and ri > 0:
                    cell.paragraphs[0].paragraph_format.space_after = Pt(15)
    doc.save(path)


def build_doc(markdown: str, stem: str, title: str, pack: bool = False):
    destination = OUTPUT / (stem + ".docx")
    with tempfile.TemporaryDirectory(prefix="oibok-readiness-") as td:
        source = Path(td) / "document.md"
        source.write_text(markdown, encoding="utf-8")
        subprocess.run(["pandoc", str(source), "--from=gfm+footnotes", "--to=docx", "--output=" + str(destination)], check=True)
    format_document(destination, title, pack)
    return destination


def write_manifest():
    manifest = {
        "edition": "0.1", "date": "2027-01-01", "status": "draft-for-practitioner-review",
        "sources": [{"path": str(p.relative_to(ROOT)), "sha256": digest(p)} for p in sorted(SOURCE.glob("*.md"))],
        "generated": [{"path": str(p.relative_to(ROOT)), "sha256": digest(p)} for p in sorted(OUTPUT.glob("*")) if p.suffix in (".md", ".docx", ".pdf")],
        "pdf": "PDFs are rendered separately from the final DOCX and visually inspected before release. This manifest records file identity, not a validation result.",
        "limits": "Document generation is not independent practitioner review, usability evidence or field validation.",
    }
    (OUTPUT / "source-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest-only", action="store_true", help="Refresh hashes after PDF rendering or edits to non-pack pages, without rebuilding documents.")
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if args.manifest_only:
        write_manifest()
        print("Refreshed readiness source manifest.")
        return
    intro = """# Readiness practice pack

Assess a proposed change in the work it will affect.

Draft 0.1, 1 January 2027. For practitioner review.

Use this pack to reach a bounded next decision: investigate, prepare, trial within defined limits, change the proposal or retain current practice. Start with one real workflow and the people doing and receiving it. Keep the organisation's existing case and evidence records.

## Choose your starting point

| Need | Open |
| --- | --- |
| Understand and apply the method | Part 1, the playbook |
| Prepare or facilitate a session | Part 2, the facilitation guide |
| Examine a complete fictional application | Part 3, Wattle Service Centre |
| Record your own decision and next check | Part 4, the worksheet |

The Wattle Service Centre case is wholly fictional. Timings are suggested session plans. Independent practitioner review, usability findings and field outcomes remain pending.

[Open the Practice Library](https://oibok.org/practice/), [inspect the evidence and design choices](https://oibok.org/practice/readiness/evidence/) or [record a practitioner review](https://oibok.org/practice/review/).

Original OIBOK publication content is available under CC BY-SA 4.0, subject to the [licensing policy](https://oibok.org/licensing/). AI assistance supported drafting, source checking and document preparation.

"""
    sections = [intro]
    for filename, heading in PARTS:
        body = (SOURCE / filename).read_text(encoding="utf-8")
        body = re.sub(r"\A# [^\n]+\n", "# " + heading + "\n", body, count=1)
        sections.append(portable(body))
    merged = "\n\n".join(sections)
    (OUTPUT / "OIBOK-Readiness-Practice-Pack-v0.1.md").write_text(merged, encoding="utf-8")
    build_doc(merged, "OIBOK-Readiness-Practice-Pack-v0.1", "Readiness practice pack", True)
    for source_name, stem, title in [
        ("readiness-worksheet.md", "OIBOK-Readiness-Worksheet-v0.1", "Readiness worksheet"),
        ("review.md", "OIBOK-Practice-Review-Record-v0.1", "Practice review record"),
    ]:
        text = portable((SOURCE / source_name).read_text(encoding="utf-8"))
        (OUTPUT / (stem + ".md")).write_text(text, encoding="utf-8")
        if source_name == "readiness-worksheet.md":
            build_doc(text, stem, title)
    write_manifest()
    print(json.dumps({"output": str(OUTPUT), "generated": [p.name for p in sorted(OUTPUT.iterdir())]}, indent=2))


if __name__ == "__main__":
    main()
