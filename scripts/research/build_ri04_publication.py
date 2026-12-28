"""Prepare RI-04 publication 0.2 from the frozen review package 0.1.

The evidence, audit, original protocol and historical archives are preserved.
This script updates publication language, records accepted editorial decisions,
and produces readable PDFs from the matching Markdown. Run with the bundled
CODEX_PRIMARY_RUNTIME_PYTHON; Pandoc and ReportLab are required.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import shutil
import subprocess
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-12-28"
BASELINE = "2642622747ec5834ccf19371d1524fbf15b5f2ba"
OUT = ROOT / "downloads/research/ri04"
CONTENT = ROOT / "content/research/ri04-review-2026-12-28"
NARRATIVES = ("Critical-Review", "Performance-Specification", "Study-and-Integration-Plan")


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise AssertionError(f"Expected one publication edit: {old[:100]}")
    return text.replace(old, new, 1)


def verify_manifest(root, manifest_name="MANIFEST-SHA256.json"):
    records = json.loads((root / manifest_name).read_text())["files"]
    for entry in records:
        path = root / entry["path"]
        if path.stat().st_size != entry["bytes"]:
            raise AssertionError(f"Size changed: {path}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            raise AssertionError(f"Digest changed: {path}")
    return len(records)


def prepare(review, initiation):
    verified = verify_manifest(review)
    baseline = json.loads((review / "audit/frozen_inputs/OIBOK-RI04-Baseline-Manifest-v0.1-2026-12-28.json").read_text())
    for document in baseline["documents"]:
        path = ROOT / document["repository_path"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != document["sha256"]:
            raise AssertionError(f"Pinned baseline changed: {path}")
    OUT.mkdir(parents=True, exist_ok=True)
    CONTENT.mkdir(parents=True, exist_ok=True)
    shutil.copytree(review / "audit", OUT / "audit", dirs_exist_ok=True)
    shutil.copytree(initiation, OUT / "protocol-baseline", dirs_exist_ok=True)
    history = OUT / "preparation/0-1"
    history.mkdir(parents=True, exist_ok=True)
    for name in ("OIBOK-RI04-Review-Package-v0.1-2026-12-28.zip", "OIBOK-RI04-Initiation-Package-v0.1-2026-12-28.zip"):
        shutil.copyfile(review.parent / name, history / name)
    for extension in ("json", "csv"):
        name = f"OIBOK-RI04-Claim-Ledger-v0.1-{DATE}.{extension}"
        shutil.copyfile(review / name, OUT / name)
    shutil.copyfile(review / f"OIBOK-RI04-Performance-Card-Template-v0.1-{DATE}.json", OUT / f"OIBOK-RI04-Performance-Card-Template-v0.1-{DATE}.json")

    for kind in NARRATIVES:
        original = review / f"OIBOK-RI04-{kind}-v0.1-{DATE}.md"
        text = replace_once(original.read_text(), "**Version:** 0.1", "**Version:** 0.2, working publication edition")
        if kind == "Critical-Review":
            text = replace_once(text,
                "**Status:** Completed bounded critical review and candidate research outputs. Some potentially eligible reports remain unappraised or access-limited. No new field study, independent human methodological review or OIBOK site publication is reported.",
                "**Status:** Published bounded critical review and candidate research outputs. Some potentially eligible reports remain unappraised or access-limited. The [publication record](https://oibok.org/research/ri-04/publication-record/) identifies the accepted working integration. No new field study or independent human methodological review is reported.")
            text = replace_once(text,
                "Publication of this review can communicate the bounded findings and candidate specification. It must preserve their research status.",
                "This publication communicates the bounded findings and candidate specification while retaining their research status.")
            text = replace_once(text,
                "RI-04 warrants an evidence-qualified extension of the existing research programme. The companion integration plan identifies the precise baseline documents and proposed changes. These are recommendations in this package; the repository and public site have not been changed by this phase.",
                "RI-04 provides an evidence-qualified extension of the existing research programme. The companion Study and Integration Plan and [publication record](https://oibok.org/research/ri-04/publication-record/) identify the accepted changes and working component versions. The research findings and executed audit are unchanged from review 0.1; publication 0.2 records their editorial integration.")
            text = replace_once(text,
                "A useful explanatory passage would connect **observed practices, decision/work processes and independently specified outcomes**, while keeping alternative pathways and feedback visible. It should include a failure case:",
                "The integrated explanatory passages connect **observed practices, decision/work processes and independently specified outcomes**, while keeping alternative pathways and feedback visible. A necessary counterexample is a case where")
        elif kind == "Performance-Specification":
            text = replace_once(text,
                "**Status:** Proposed specification for review and pretesting.",
                "**Status:** Candidate specification published for review and pretesting.")
            text += "\n## Publication edition\n\nEdition 0.2 retains the criteria and evidence boundaries of preparation 0.1. The [publication record](https://oibok.org/research/ri-04/publication-record/) records the accepted chapter, register and optional practitioner-record integration. The [blank performance card](https://oibok.org/downloads/research/ri04/OIBOK-RI04-Performance-Card-Template-v0.2-2026-12-28.json) has no measured values. Publication does not establish validity, participant recruitment or completed field observations.\n"
        else:
            text = replace_once(text,
                "# RI-04: proposed evaluation pathway and OIBOK integration",
                "# RI-04: proposed evaluation pathway and accepted OIBOK integration")
            text = replace_once(text,
                "**Status:** Proposed evaluation pathway and editorial integration plan. These are research and integration proposals. No organisation has been selected, no participants have been recruited, no field observations have been collected, and no publication or repository changes are made by this draft. Human methodological review, study-specific access and participant arrangements remain future work.",
                "**Status:** Published proposed evaluation pathway and accepted editorial integration. Sections 1-5 remain research proposals. Section 6 records the working integration adopted for this publication. No organisation has been selected, no participants have been recruited and no field observations have been collected. Human methodological review, study-specific access and participant arrangements remain future work.")
            text = replace_once(text,
                "The bounded review can support publication of that distinction, its claim-level appraisals and candidate measurement requirements.",
                "The bounded review publishes that distinction, its claim-level appraisals and candidate measurement requirements.")
            text = replace_once(text, "## 6. Proposed changes to the pinned OIBOK baseline", "## 6. Accepted changes to the pinned OIBOK baseline")
            text = replace_once(text,
                "These are scoped editorial proposals, not instructions to change every source chapter or upgrade evidence grades. Use dated RI-04 additions and distinguish source findings, review interpretations, normative commitments and future research. Question numbers below refer to the existing `OI-OPEN-IQ` identifiers, not new records. The six capability positions and the connective role of Contextualise remain the inherited candidate framework.",
                "These scoped editorial changes are accepted in working publication edition 0.2. Dated RI-04 additions distinguish source findings, review interpretations, normative commitments and future research. They preserve the original proposition wording, evidence grades and validation codes. Question numbers below refer to the existing `OI-OPEN-IQ` identifiers. The six capability positions and the connective role of Contextualise remain the inherited candidate framework.")
            start = text.index("| Destination | Proposed integration |")
            end = text.index("\nThe baseline already provides", start)
            text = text[:start] + INTEGRATION_TABLE + text[end:]
            text = replace_once(text,
                "The baseline already provides these ownership and separation principles; RI-04 should make their application more concrete.",
                "The baseline already provides these ownership and separation principles; RI-04 makes their application more concrete.")
            text = replace_once(text,
                "Before integration, reconcile the Markdown and machine-readable companions, verify cross-links and retain amendment provenance. Editorial publication can make the bounded findings and proposals available for criticism. It should not close empirical questions, imply independent human screening, confer field-study approval, or announce evidence that has not been collected.",
                "The [publication record](https://oibok.org/research/ri-04/publication-record/) documents the component versions, preserved history and consistency checks. Editorial publication makes the bounded findings and proposals available for criticism. It does not close empirical questions, imply independent human screening, confer field-study approval or announce evidence that has not been collected.")
        name = f"OIBOK-RI04-{kind}-v0.2-{DATE}.md"
        (OUT / name).write_text(text)
        (CONTENT / name).write_text(text)

    ledger = json.loads((review / f"OIBOK-RI04-Claim-Ledger-v0.1-{DATE}.json").read_text())
    ledger["version"] = "0.2"
    ledger["publication_note"] = "Claims retain their substantive findings and limits from review 0.1. This edition records publication and accepted integration, not new evidence or field validation."
    ledger["publication_record"] = "https://oibok.org/research/ri-04/publication-record/"
    claim = next(c for c in ledger["claims"] if c["claim_id"] == "RI04-CL12")
    claim["qualification"] = "Consistent with the frozen RI04 protocol and pinned Chapter 10; no field study or recruitment. Editorial integration is recorded in publication edition 0.2."
    (OUT / f"OIBOK-RI04-Claim-Ledger-v0.2-{DATE}.json").write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n")
    with (OUT / f"OIBOK-RI04-Claim-Ledger-v0.2-{DATE}.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(ledger["claims"][0]))
        writer.writeheader()
        for row in ledger["claims"]:
            writer.writerow({key: json.dumps(value, ensure_ascii=False) if isinstance(value, (list, dict)) else value for key, value in row.items()})
    card = json.loads((review / f"OIBOK-RI04-Performance-Card-Template-v0.1-{DATE}.json").read_text())
    card["version"] = "0.2"
    card["publication_note"] = "Published candidate record, with fields unchanged from 0.1; all outcome values remain blank."
    (OUT / f"OIBOK-RI04-Performance-Card-Template-v0.2-{DATE}.json").write_text(json.dumps(card, ensure_ascii=False, indent=2) + "\n")

    for kind in ("Research-Protocol", "Evidence-Search-Plan"):
        name = f"OIBOK-RI04-{kind}-v0.1-{DATE}.md"
        original = (initiation / name).read_text()
        heading, rest = original.split("\n", 1)
        notice = "\n\n> **Historical preparation record.** The original protocol text below is retained. The [published RI-04 review](/research/ri-04/review/) and [executed audit](/research/ri-04/audit/) describe what was completed and amended, including A01. Its future-tense preparation labels do not describe the current publication status.\n"
        (CONTENT / name).write_text(heading + notice + rest)
    print(json.dumps({"original_package_files_verified": verified, "baseline_documents_verified": len(baseline["documents"]), "publication_directory": str(OUT)}))


INTEGRATION_TABLE = """| Destination | Accepted working integration |
| --- | --- |
| RI-04 publication 0.2 | Publish the bounded review, candidate performance specification and proposed study alongside the unchanged executed audit, access/citation queues, A01 and original protocol. Field validation remains outstanding. |
| Chapter 7 working 0.5 | Extend sections 9, 10 and 17 with independent criteria, stakeholder distributions, denominators, observation changes and resource cost. Keep outcome, improvement and causal attribution distinct. |
| Chapter 10 working 0.7 | Extend the claim boundary in section 7.4 and empirical programme in section 29.4 with aggregation and prospective-comparison requirements. Retain the no-universal-score position in section 9.6. |
| Chapter 4 working 0.5 | Link decision effectiveness to later implementation and performance without judging decision-time reasonableness solely by eventual success. Chapters 5, 6, 8 and 9 remain pathway references where documented. |
| OPEN 0.6 | Add dated notes to IQ-001, 004-011, 013-016 and 028, with conditional AI notes on IQ-025/027. All remain open; the RI-05 programme is not absorbed into RI-04. |
| PROP and TRACE 0.5 | Append qualifications linking review claims, source/report status, sample lineage and permitted inference. Preserve original wording, stable IDs, historical evidence classes and validation codes. |
| DIAG 0.4 | Connect candidate outcome cards to the existing eight evidence roles. Offer optional overlap, inference-level, timing, missingness and burden annotations. Preserve capability, outcome and risk evidence as distinct. |
| Guide and Companion 0.7.9; Outcome and Learning Record 0.3 | Add optional organisation-period, comparator, denominator, resource-cost and persistence fields within the existing practitioner flow and case identifier. No compulsory extra instrument is created. |
| Fictional cases and historical releases | Issue a preservation-only Silvergum 0.7.9 with current edition references; retain completed observations and pending checks. Preserve Harbour results, release 1.0 and all previous issued editions. |
"""


def setup_fonts():
    base = Path("/usr/share/fonts/truetype/dejavu")
    for name, filename in (("RI04", "DejaVuSans.ttf"), ("RI04-Bold", "DejaVuSans-Bold.ttf"), ("RI04-Italic", "DejaVuSans-Oblique.ttf"), ("RI04-BoldItalic", "DejaVuSans-BoldOblique.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(base / filename)))
    pdfmetrics.registerFontFamily("RI04", normal="RI04", bold="RI04-Bold", italic="RI04-Italic", boldItalic="RI04-BoldItalic")


def inline(items):
    out = []
    for item in items:
        kind, value = item["t"], item.get("c")
        if kind == "Str":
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
    ast = json.loads(subprocess.run(["pandoc", str(source), "--from=gfm", "--to=json"], check=True, text=True, capture_output=True).stdout)
    width, height = A4
    available = width - 88
    styles = {
        "body": ParagraphStyle("body", fontName="RI04", fontSize=9.4, leading=14, textColor=colors.HexColor("#253345"), spaceAfter=7.5, splitLongWords=True, allowWidows=0, allowOrphans=0),
        "cell": ParagraphStyle("cell", fontName="RI04", fontSize=8.35, leading=12, spaceAfter=2, splitLongWords=True),
        "headcell": ParagraphStyle("headcell", fontName="RI04-Bold", fontSize=8.35, leading=12, textColor=colors.HexColor("#18364d")),
        "h1": ParagraphStyle("h1", fontName="RI04-Bold", fontSize=21, leading=27, textColor=colors.HexColor("#173d55"), spaceAfter=16, keepWithNext=True),
        "h2": ParagraphStyle("h2", fontName="RI04-Bold", fontSize=13.4, leading=18, textColor=colors.HexColor("#173d55"), spaceBefore=14, spaceAfter=8, keepWithNext=True),
        "h3": ParagraphStyle("h3", fontName="RI04-Bold", fontSize=10.8, leading=15, textColor=colors.HexColor("#173d55"), spaceBefore=10, spaceAfter=6, keepWithNext=True),
    }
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
                table = Table(data, colWidths=[available * x for x in proportions], repeatRows=len(heads), hAlign="LEFT")
                table.setStyle(TableStyle([
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("BACKGROUND", (0, 0), (-1, len(heads)-1), colors.HexColor("#e8eff3")),
                    ("ROWBACKGROUNDS", (0, len(heads)), (-1, -1), [colors.white, colors.HexColor("#f7f9fb")]),
                    ("LINEBELOW", (0, 0), (-1, 0), 0.7, colors.HexColor("#9aafbc")),
                    ("LINEBELOW", (0, 1), (-1, -1), 0.3, colors.HexColor("#d7e0e5")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                    ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ]))
                dest.extend([table, Spacer(1, 9)])
            elif kind == "BlockQuote":
                blocks(value, dest, cell)
            elif kind == "HorizontalRule":
                dest.append(Spacer(1, 8))
            elif kind == "CodeBlock":
                dest.append(Paragraph(html.escape(value[1]).replace("\n", "<br/>"), styles["body"]))
            else:
                raise ValueError(f"Unsupported block {kind}")

    blocks(ast["blocks"], story)
    target = source.with_suffix(".pdf")
    def furniture(canvas, document):
        canvas.saveState()
        canvas.setFont("RI04-Bold", 8)
        canvas.setFillColor(colors.HexColor("#375b72"))
        canvas.drawString(44, height - 29, "OIBOK  /  RESEARCH INITIATIVE 04")
        canvas.setStrokeColor(colors.HexColor("#c5d4de"))
        canvas.line(44, height - 37, width - 44, height - 37)
        canvas.setFont("RI04", 7.5)
        canvas.drawString(44, 25, "Working publication edition 0.2  |  28 December 2026")
        canvas.drawRightString(width - 44, 25, str(document.page))
        canvas.restoreState()
    document = SimpleDocTemplate(str(target), pagesize=A4, leftMargin=44, rightMargin=44, topMargin=54, bottomMargin=43, title=source.stem.replace("-", " "), author="OIBOK contributors")
    document.build(story, onFirstPage=furniture, onLaterPages=furniture)
    return target


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--review", type=Path)
    parser.add_argument("--initiation", type=Path)
    parser.add_argument("--render", action="store_true")
    parser.add_argument("--render-only", nargs="*", type=Path)
    args = parser.parse_args()
    if args.review and args.initiation:
        prepare(args.review.resolve(), args.initiation.resolve())
    if args.render or args.render_only is not None:
        sources = args.render_only or [OUT / f"OIBOK-RI04-{kind}-v0.2-{DATE}.md" for kind in NARRATIVES]
        for source in sources:
            print(render_pdf(source))


if __name__ == "__main__":
    main()
