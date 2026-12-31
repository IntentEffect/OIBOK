"""Render RI-09 Markdown reports as readable A4 PDFs.

Uses the established RI-04 ReportLab design. The source Markdown remains the
publication authority. Every final PDF requires visual inspection.
"""
from __future__ import annotations
import argparse
import html
import json
import subprocess
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

EDITION = "Working publication edition 0.1"

def setup_fonts():
    base = Path("/usr/share/fonts/truetype/dejavu")
    for name, filename in (("RI09", "DejaVuSans.ttf"), ("RI09-Bold", "DejaVuSans-Bold.ttf"), ("RI09-Italic", "DejaVuSans-Oblique.ttf"), ("RI09-BoldItalic", "DejaVuSans-BoldOblique.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(base / filename)))
    pdfmetrics.registerFontFamily("RI09", normal="RI09", bold="RI09-Bold", italic="RI09-Italic", boldItalic="RI09-BoldItalic")


def inline(items):
    out = []
    for item in items:
        kind, value = item["t"], item.get("c")
        if kind == "Str":
            # Keep printable punctuation predictable without changing the source.
            value = value.translate(str.maketrans({"\u2011": "-", "\u2013": "-", "\u2014": "-"}))
            out.append(html.escape(value))
        elif kind in ("Space", "SoftBreak"):
            out.append(" ")
        elif kind == "LineBreak":
            out.append("<br/>")
        elif kind in ("Emph", "Strong"):
            tag = "i" if kind == "Emph" else "b"
            out.append(f"<{tag}>" + inline(value) + f"</{tag}>")
        elif kind == "Code":
            out.append(html.escape(value[1]))
        elif kind == "Link":
            target = value[2][0]
            if target.startswith("/"):
                target = "https://oibok.org" + target
            out.append('<a href="' + html.escape(target, quote=True) + '" color="#175479">' + inline(value[1]) + "</a>")
        elif kind == "Quoted":
            out.append("&quot;" + inline(value[1]) + "&quot;")
        elif kind in ("Superscript", "Subscript"):
            tag = "super" if kind == "Superscript" else "sub"
            out.append(f"<{tag}>" + inline(value) + f"</{tag}>")
        elif kind == "Span":
            out.append(inline(value[1]))
        elif kind == "Math":
            out.append(html.escape(value[1]))
        else:
            raise ValueError(f"Unsupported inline {kind}")
    return "".join(out)


def render_pdf(source):
    setup_fonts()
    is_template = "Decision-Artefact-Template" in source.name
    table_vertical_padding = 5 if is_template else 6
    table_space_after = 6 if is_template else 9
    ast = json.loads(subprocess.run(["pandoc", str(source), "--from=gfm", "--to=json"], check=True, text=True, capture_output=True).stdout)
    width, height = A4
    available = width - 100
    styles = {
        "body": ParagraphStyle("body", fontName="RI09", fontSize=9.4, leading=13.3, textColor=colors.HexColor("#253345"), spaceAfter=6, splitLongWords=True, allowWidows=0, allowOrphans=0),
        "cell": ParagraphStyle("cell", fontName="RI09", fontSize=8.35, leading=12, spaceAfter=2, splitLongWords=True),
        "headcell": ParagraphStyle("headcell", fontName="RI09-Bold", fontSize=8.35, leading=12, textColor=colors.HexColor("#18364d")),
        "h1": ParagraphStyle("h1", fontName="RI09-Bold", fontSize=21, leading=27, textColor=colors.HexColor("#173d55"), spaceAfter=16, keepWithNext=True),
        "h2": ParagraphStyle("h2", fontName="RI09-Bold", fontSize=13.4, leading=18, textColor=colors.HexColor("#173d55"), spaceBefore=12, spaceAfter=8, keepWithNext=True),
        "h3": ParagraphStyle("h3", fontName="RI09-Bold", fontSize=10.8, leading=15, textColor=colors.HexColor("#173d55"), spaceBefore=10, spaceAfter=6, keepWithNext=True),
    }
    if "Research-Protocol" in source.name:
        # Keep the short protocol together without a single closing paragraph
        # spilling onto an otherwise empty page.
        styles["body"].leading = 12.6
        styles["body"].spaceAfter = 5
    story = []

    def blocks(items, dest, cell=False):
        for block in items:
            kind, value = block["t"], block.get("c")
            if kind in ("Para", "Plain"):
                dest.append(Paragraph(inline(value), styles["cell" if cell else "body"]))
            elif kind == "Header":
                dest.append(Paragraph(inline(value[2]), styles["h" + str(min(3, value[0]))]))
            elif kind in ("BulletList", "OrderedList"):
                members = value if kind == "BulletList" else value[1]
                for index, member in enumerate(members):
                    prefix = "- " if kind == "BulletList" else f"{index + 1}. "
                    for offset, piece in enumerate(member):
                        if piece["t"] in ("Para", "Plain"):
                            dest.append(Paragraph((prefix if offset == 0 else "") + inline(piece["c"]), styles["cell" if cell else "body"]))
                        else:
                            blocks([piece], dest, cell)
            elif kind == "Table":
                heads = value[3][1]
                rows = list(heads)
                for body in value[4]:
                    rows += body[2] + body[3]
                rows += value[5][1]
                data = []
                for index, row in enumerate(rows):
                    cells = []
                    for item in row[1]:
                        content = []
                        blocks(item[4], content, True)
                        if index < len(heads):
                            for p in content:
                                if isinstance(p, Paragraph):
                                    p.style = styles["headcell"]
                        cells.append(content)
                    data.append(cells)
                columns = len(data[0])
                proportions = {2: [0.38, 0.62], 3: [0.27, 0.40, 0.33], 4: [0.21, 0.25, 0.27, 0.27]}.get(columns, [1 / columns] * columns)
                # The printed blank record needs usable handwriting space.
                # The source remains a normal Markdown table for online use.
                minimum_heights = None
                if is_template:
                    minimum_heights = [0] * len(data)
                    for row_index, row in enumerate(data[len(heads):], len(heads)):
                        if any(not cell for cell in row):
                            minimum_heights[row_index] = 42 if columns < 4 else 54
                table = Table(data, colWidths=[available * x for x in proportions],
                              minRowHeights=minimum_heights,
                              repeatRows=len(heads), hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("BACKGROUND", (0, 0), (-1, len(heads)-1), colors.HexColor("#e8eff3")),
                    ("ROWBACKGROUNDS", (0, len(heads)), (-1, -1), [colors.white, colors.HexColor("#f7f9fb")]),
                    ("LINEBELOW", (0, 0), (-1, 0), 0.7, colors.HexColor("#9aafbc")),
                    ("LINEBELOW", (0, 1), (-1, -1), 0.3, colors.HexColor("#d7e0e5")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                    ("TOPPADDING", (0, 0), (-1, -1), table_vertical_padding), ("BOTTOMPADDING", (0, 0), (-1, -1), table_vertical_padding),
                ]))
                if is_template:
                    table.setStyle(TableStyle([
                        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#d7e0e5")),
                        ("BOX", (0, 0), (-1, -1), 0.3, colors.HexColor("#d7e0e5")),
                    ]))
                dest.extend([table, Spacer(1, table_space_after)])
            elif kind == "BlockQuote":
                blocks(value, dest, cell)
            elif kind == "HorizontalRule":
                dest.append(Spacer(1, 8))
            elif kind == "CodeBlock":
                dest.append(Paragraph(html.escape(value[1]).replace("\n", "<br/>"), styles["body"]))
            else:
                raise ValueError(f"Unsupported block {kind}")

    blocks(ast["blocks"], story)
    # A final table spacer must not create a page containing only furniture.
    while story and isinstance(story[-1], Spacer):
        story.pop()
    target = source.with_suffix(".pdf")
    def furniture(canvas, document):
        canvas.saveState()
        canvas.setFont("RI09-Bold", 8)
        canvas.setFillColor(colors.HexColor("#375b72"))
        canvas.drawString(44, height - 29, "OIBOK  /  RESEARCH INITIATIVE 09")
        canvas.setStrokeColor(colors.HexColor("#c5d4de"))
        canvas.line(44, height - 37, width - 44, height - 37)
        canvas.setFont("RI09", 7.5)
        canvas.drawString(44, 25, EDITION + "  |  31 December 2026")
        canvas.drawRightString(width - 44, 25, str(document.page))
        canvas.restoreState()
    document = SimpleDocTemplate(str(target), pagesize=A4, leftMargin=44, rightMargin=44, topMargin=54, bottomMargin=43, title=source.stem.replace("-", " "), author="OIBOK contributors")
    document.build(story, onFirstPage=furniture, onLaterPages=furniture)
    return target


def main():
    global EDITION
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", type=Path, nargs="+")
    parser.add_argument("--edition", default=EDITION)
    args = parser.parse_args()
    EDITION = args.edition
    for source in args.sources:
        print(render_pdf(source.resolve()))

if __name__ == "__main__":
    main()
