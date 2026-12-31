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
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from docx.text.run import Run

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "content/practice"
OUTPUT = ROOT / "downloads/practice/readiness"
EDITION = "0.2"
INK = "232B2A"
RUST = "A3412C"
MUTED = "5B6461"
PAPER = "F6F5F0"
TINT = "E9ECE4"
RULE = "D6D8D0"
PARTS = [
    ("readiness.md", "1. Use the playbook"),
    ("readiness-facilitation.md", "2. Prepare and facilitate the session"),
    ("readiness-worked-example.md", "3. Examine the worked example"),
    ("readiness-worksheet.md", "4. Record the decision and next check"),
]


def portable(text: str, pack: bool = False) -> str:
    internal = {
        "/practice/readiness/": "1-use-the-playbook",
        "/practice/readiness/facilitation/": "2-prepare-and-facilitate-the-session",
        "/practice/readiness/worked-example/": "3-examine-the-worked-example",
        "/practice/readiness/worksheet/": "4-record-the-decision-and-next-check",
    }

    def target(match):
        path, _, fragment = match.group(1).partition("#")
        if pack and path in internal:
            return "](#" + (fragment or internal[path]) + ")"
        return "](https://oibok.org" + match.group(1) + ")"

    return re.sub(r"\]\((/[^)]*)\)", target, text)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def set_font(style, size: float, bold=False, name="Noto Serif", color=INK):
    style.font.name = name
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)
    fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
    for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn("w:" + key), None)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn("w:" + key), name)


def run_font(run, name: str, size: float, color=INK):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    fonts = run._r.get_or_add_rPr().get_or_add_rFonts()
    for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn("w:" + key), None)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn("w:" + key), name)


def paragraph_rule(paragraph, edge="bottom", color=RULE, size="5", space="7"):
    pr = paragraph._p.get_or_add_pPr()
    borders = pr.find(qn("w:pBdr"))
    if borders is None:
        borders = OxmlElement("w:pBdr")
        pr.append(borders)
    rule = OxmlElement("w:" + edge)
    for key, value in (("val", "single"), ("sz", size), ("color", color), ("space", space)):
        rule.set(qn("w:" + key), value)
    borders.append(rule)


def wordmark(paragraph, size: float):
    for text, color in (("OIBOK", INK), (".", RUST)):
        run = paragraph.add_run(text)
        run_font(run, "Liberation Sans", size, color)
        run.bold = True
        spacing = OxmlElement("w:spacing")
        spacing.set(qn("w:val"), "-12")
        run._r.get_or_add_rPr().append(spacing)


def all_runs(paragraph):
    return [Run(element, paragraph) for element in paragraph._p.xpath(".//w:r")]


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
    doc.core_properties.subject = f"Practice draft {EDITION}, 1 January 2027"
    doc.core_properties.comments = "Prepared with AI assistance. Independent practitioner review and field validation remain pending."
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11)
        section.top_margin = Inches(0.77)
        section.bottom_margin = Inches(0.73)
        section.left_margin = section.right_margin = Inches(0.8)
        section.header_distance = section.footer_distance = Inches(0.35)
        section.different_first_page_header_footer = True
        for container in (section.header, section.footer, section.first_page_header, section.first_page_footer):
            for child in list(container._element):
                container._element.remove(child)
            container.add_paragraph()
        hp = section.header.paragraphs[0]
        hp.style = document_style(doc, "Header")
        wordmark(hp, 14)
        hp.paragraph_format.tab_stops.add_tab_stop(Inches(6.9), WD_TAB_ALIGNMENT.RIGHT)
        run_font(hp.add_run("\tREADINESS PRACTICE" if pack else "\tREADINESS RECORD"), "Liberation Sans", 7.5, MUTED)
        paragraph_rule(hp)
        for container in (section.footer, section.first_page_footer):
            fp = container.paragraphs[0]
            fp.style = document_style(doc, "Footer")
            fp.add_run(f"oibok.org  ·  Draft {EDITION}  ·  1 January 2027")
            fp.paragraph_format.tab_stops.add_tab_stop(Inches(6.9), WD_TAB_ALIGNMENT.RIGHT)
            fp.add_run("\t")
            add_page_field(fp)
    for name in ("Normal", "Body Text", "First Paragraph", "Compact", "List Paragraph"):
        if name in doc.styles:
            st = doc.styles[name]
            set_font(st, 11)
            st.paragraph_format.line_spacing = 1.1
            st.paragraph_format.space_before = Pt(0)
            st.paragraph_format.space_after = Pt(6)
            st.paragraph_format.widow_control = True
    for name, size in (("Title", 28), ("Heading 1", 20), ("Heading 2", 12.5), ("Heading 3", 11.5)):
        st = document_style(doc, name)
        set_font(st, size, True, "Noto Serif" if name == "Title" else "Noto Sans")
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.space_before = Pt(13)
        st.paragraph_format.space_after = Pt(6)
        for border in st.element.xpath("./w:pPr/w:pBdr/w:bottom"):
            border.set(qn("w:val"), "nil")
    for name in ("Header", "Footer"):
        set_font(document_style(doc, name), 8, name="Noto Sans", color=MUTED)
    for style in doc.styles:
        if style.name.casefold() == "hyperlink":
            style.font.color.rgb = RGBColor.from_string(RUST)
            style.font.underline = True
    if doc.paragraphs:
        first_title = doc.paragraphs[0]
        first_title.style = document_style(doc, "Title")
        first_title.alignment = WD_ALIGN_PARAGRAPH.LEFT
        first_title.paragraph_format.space_before = Pt(8)
        first_title.paragraph_format.space_after = Pt(6)
        if pack:
            for run in first_title.runs:
                run.text = run.text.replace("change into", "change\ninto")
        mark = first_title.insert_paragraph_before()
        mark.paragraph_format.space_after = Pt(4)
        mark.paragraph_format.keep_with_next = True
        wordmark(mark, 28)
        descriptor = first_title.insert_paragraph_before("ORGANISATION INTELLIGENCE BODY OF KNOWLEDGE")
        descriptor.paragraph_format.space_after = Pt(4)
        descriptor.paragraph_format.keep_with_next = True
        for run in descriptor.runs:
            run_font(run, "Liberation Sans", 7.5, MUTED)
            tracking = OxmlElement("w:spacing")
            tracking.set(qn("w:val"), "15")
            run._r.get_or_add_rPr().append(tracking)
    opening = pack
    orientation = False
    current_part = ""
    for paragraph in doc.paragraphs:
        style_name = paragraph.style.name.casefold()
        if pack and style_name == "heading 1":
            paragraph.paragraph_format.page_break_before = True
            orientation = False
            current_part = paragraph.text
        if current_part.startswith("2. Prepare") and not style_name.startswith("heading"):
            paragraph.paragraph_format.space_after = Pt(4)
            paragraph.paragraph_format.line_spacing = 1.06
        if paragraph.text == "Choose your review":
            paragraph.paragraph_format.page_break_before = True
            opening = False
            orientation = True
            for run in paragraph.runs:
                run_font(run, "Noto Serif", 23)
        elif orientation and not style_name.startswith("heading"):
            paragraph.paragraph_format.line_spacing = 1.08
            paragraph.paragraph_format.space_after = Pt(5)
            for run in all_runs(paragraph):
                is_link = run._r.getparent().tag == qn("w:hyperlink")
                run_font(run, "Noto Sans", 10.5, RUST if is_link else INK)
        if opening and paragraph._p not in (mark._p, descriptor._p, first_title._p):
            paragraph.paragraph_format.line_spacing = 1.08
            paragraph.paragraph_format.space_after = Pt(4)
            if style_name.startswith("heading"):
                paragraph.paragraph_format.space_before = Pt(9)
                for run in all_runs(paragraph):
                    run_font(run, "Noto Sans", 11.5)
            else:
                for run in all_runs(paragraph):
                    is_link = run._r.getparent().tag == qn("w:hyperlink")
                    run_font(run, "Noto Sans", 10.5, RUST if is_link else INK)
        if paragraph.text == "OIBOK readiness review":
            paragraph.paragraph_format.space_after = Pt(5)
            for run in paragraph.runs:
                run_font(run, "Noto Sans", 9, RUST)
                run.font.all_caps = True
        if paragraph.text.startswith("Decide what can proceed"):
            for run in paragraph.runs:
                run_font(run, "Noto Serif", 12, RUST)
                run.italic = True
        if paragraph.text.startswith("Practice draft") or paragraph.text.startswith("PA-02"):
            for run in paragraph.runs:
                run_font(run, "Noto Sans", 8.5, MUTED)
        if paragraph.text == "What you can expect to produce":
            paragraph_rule(paragraph, edge="top", color=RUST, size="8", space="5")
        if style_name == "heading 1":
            paragraph_rule(paragraph, color=RUST, size="8", space="7")
        for run in paragraph.runs:
            # Match plain metadata to the document's prose treatment.
            if " · " in run.text or " | " in run.text:
                run.text = run.text.replace(" · ", ", ").replace(" | ", ", ")
    usable = doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin
    for table in doc.tables:
        table.alignment = WD_TABLE_ALIGNMENT.LEFT
        table.autofit = False
        count = len(table.columns)
        weights = {2: [0.36, 0.64], 3: [0.25, 0.43, 0.32], 4: [0.20, 0.30, 0.25, 0.25], 5: [0.15, 0.25, 0.23, 0.20, 0.17]}.get(count, [1 / count] * count)
        if table.cell(0, 0).text == "Your situation":
            weights = [0.31, 0.41, 0.28]
        for col, weight in zip(table.columns, weights):
            col.width = int(usable * weight)
        pr = table._tbl.tblPr
        borders = OxmlElement("w:tblBorders")
        for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
            el = OxmlElement("w:" + edge)
            for key, value in (("val", "single"), ("sz", "4"), ("color", RULE)):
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
                for inherited_borders in list(cpr.findall(qn("w:tcBorders"))):
                    cpr.remove(inherited_borders)
                margins = OxmlElement("w:tcMar")
                for side, amount in (("top", "70"), ("bottom", "70"), ("left", "90"), ("right", "90")):
                    el = OxmlElement("w:" + side)
                    el.set(qn("w:w"), amount)
                    el.set(qn("w:type"), "dxa")
                    margins.append(el)
                cpr.append(margins)
                if ri == 0 or ri % 2 == 1:
                    shade = OxmlElement("w:shd")
                    shade.set(qn("w:fill"), TINT if ri == 0 else PAPER)
                    cpr.append(shade)
                for p in cell.paragraphs:
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.08
                    p.paragraph_format.keep_with_next = ri == 0
                    for run in all_runs(p):
                        is_link = run._r.getparent().tag == qn("w:hyperlink")
                        run_font(run, "Noto Sans", 9.5, RUST if is_link else INK)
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
        "edition": EDITION, "date": "2027-01-01", "status": "draft-for-practitioner-review",
        "sources": [{"path": str(p.relative_to(ROOT)), "sha256": digest(p)} for p in sorted(SOURCE.glob("*.md"))],
        "style_references": [{"path": str(p.relative_to(ROOT)), "sha256": digest(p)} for p in (ROOT / "website/styles.css", ROOT / "scripts/build_brand_assets.py")],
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
    intro = (SOURCE / "readiness-introduction.md").read_text(encoding="utf-8")
    sections = [intro]
    for filename, heading in PARTS:
        body = (SOURCE / filename).read_text(encoding="utf-8")
        body = re.sub(r"\A# [^\n]+\n", "# " + heading + "\n", body, count=1)
        sections.append(portable(body, pack=True))
    merged = "\n\n".join(sections)
    (OUTPUT / f"OIBOK-Readiness-Practice-Pack-v{EDITION}.md").write_text(merged, encoding="utf-8")
    build_doc(merged, f"OIBOK-Readiness-Practice-Pack-v{EDITION}", "Can we put this change into practice? | OIBOK readiness review", True)
    for source_name, stem, title in [
        ("readiness-worksheet.md", f"OIBOK-Readiness-Worksheet-v{EDITION}", "Readiness discussion record"),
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
