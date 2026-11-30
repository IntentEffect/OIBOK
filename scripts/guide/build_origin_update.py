"""Build editorial edition 0.7.1 while preserving the issued 0.7 layout.

The Markdown additions explain the original AI-use question and its connection
to the broader organisational intelligence inquiry. Earlier editions remain
inputs. Render each DOCX with render_docx.py, update its static contents with
build_editorial_update.py --toc, then render and visually verify the final PDF.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx.oxml.ns import qn

import build_readability_update as base


ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.1"
PREVIOUS_VERSION = "0.7"
DATE = "30 November 2026"
EDITION = "AI origins and purpose clarification"

ORIGIN = (
    "OIBOK began with a practical question: how can organisations improve their "
    "ability to use AI effectively? This led to a broader investigation of "
    "organisational intelligence: how organisations use knowledge, exercise "
    "judgement, coordinate work and learn. OIBOK explores how strengthening these "
    "capabilities could help organisations gain lasting value from AI and improve "
    "how work gets done. The resulting body of knowledge also applies to work "
    "that does not involve AI."
)


def replace_once(text, before, after):
    if text.count(before) != 1:
        raise ValueError(f"Expected one source match: {before[:100]}")
    return text.replace(before, after, 1)


def current_version(text):
    return re.sub(r"(?<![\d.])0\.7(?!\d|\.\d)", VERSION, text)


def guide_source(text):
    current, history = text.split("### Editorial and evidence checks\n", 1)
    current = current_version(current)
    current = replace_once(current, "\n28 November 2026\n", f"\n{DATE}\n")
    current = replace_once(
        current, "## Purpose and publication status\n\n",
        "## Purpose and publication status\n\n" + ORIGIN + "\n\n")
    current = replace_once(
        current,
        "This edition rewrites Chapters 3–8 for practical use and incorporates the separate Chapter 6 review copy after editorial reconciliation. It retains the ",
        "This editorial edition clarifies the AI-use question that prompted OIBOK and its connection to the broader organisational intelligence inquiry. It retains Guide 0.7's practical wording and Chapter 6 editorial reconciliation, together with the ")
    current = replace_once(
        current,
        "Guide 0.7.1 is the Plain-language practice edition. Chapters 3–8 now follow the case, the decision and the next working record in more direct language. Chapter 6 incorporates its separate review draft and the complete fictional booking decision. The full reading view and downloads contain the same Guide text.",
        "Guide 0.7.1 clarifies why OIBOK began with effective organisational AI use and how that question led to the broader research. It retains the Plain-language practice edition's guidance through cases, decisions and working records, including the complete fictional booking decision in Chapter 6. The full reading view and downloads contain the same Guide text.")
    current = replace_once(
        current, "## 1 Understand organisational intelligence\n\n",
        "## 1 Understand organisational intelligence\n\n"
        "The question of effective organisational AI use draws attention to knowledge, judgement, coordination and learning. OIBOK investigates these capabilities through the broader concept of organisational intelligence. The working definition below supports that inquiry across work with and without AI.\n\n")
    current = replace_once(
        current,
        "version 0.7.1, Plain-language practice edition, 28 November 2026, oibok.org.",
        f"version {VERSION}, {EDITION}, {DATE}, oibok.org.")
    history = replace_once(
        history, "### Guide version and contributions\n\n",
        "### Guide version and contributions\n\n"
        f"**Guide {VERSION}, {DATE}.** {EDITION}. Makes the original question about effective organisational AI use explicit in the opening purpose and Chapter 1, and explains how it connects to the broader investigation of knowledge, judgement, coordination and learning. The Companion carries the same purpose; the Silvergum pack updates its edition references. The research remains exploratory and applicable to work with or without AI. This is an editorial clarification based on the founder's account of the research motivation, with Guide 0.7 as its baseline. It adds no field findings or validation claims and preserves the research definition, model, cases and existing guidance.\n\n")
    return current + "### Editorial and evidence checks\n" + history


def companion_source(text):
    current, history = text.split("## 7 Sources and rights\n", 1)
    current = current_version(current)
    current = replace_once(current, "\n28 November 2026\n", f"\n{DATE}\n")
    current = replace_once(
        current, "## Purpose and status\n\n",
        "## Purpose and status\n\n"
        "OIBOK began by asking how organisations can improve their ability to use AI effectively. Its broader investigation examines knowledge, judgement, coordination and learning, and how strengthening these capabilities could support lasting value from AI. This companion helps teams examine those questions in real work, including changes that do not involve AI.\n\n")
    current = replace_once(
        current,
        "Companion 0.7.1 is the Plain-language practice edition. It clarifies preparation and handoff instructions alongside the Guide’s revised Chapters 3–8.",
        "Companion 0.7.1 clarifies the AI-use question that prompted OIBOK and its connection to the broader research. It retains the preparation and handoff instructions from the Plain-language practice edition alongside the Guide’s Chapters 3–8.")
    history = replace_once(
        history, "Publication content is licensed under ",
        f"Companion {VERSION}, {DATE}, clarifies OIBOK's original AI-use question and connects it to the broader organisational intelligence inquiry. The working records, fictional excerpts and preparation guidance from Companion 0.7 are retained. This is an editorial clarification, with no new field evidence or independent validation.\n\n"
        "Publication content is licensed under ")
    history = replace_once(
        history,
        "Suggested credit: Organisation Intelligence Body of Knowledge, OIBOK Working Companion 0.7, Plain-language practice edition, 28 November 2026, oibok.org,",
        f"Suggested credit: Organisation Intelligence Body of Knowledge, OIBOK Working Companion {VERSION}, {EDITION}, {DATE}, oibok.org,")
    return current + "## 7 Sources and rights\n" + history


def case_pack_source(text):
    current, history = text.split("## Sources version and rights\n", 1)
    current = current_version(current)
    current = replace_once(current, f"Case pack {VERSION} | 28 November 2026", f"Case pack {VERSION} | {DATE}")
    history = (
        f"\nCase pack {VERSION}, {DATE}, accompanies the AI origins and purpose clarification in Guide {VERSION}. This is an edition-reference update. The fictional cases, figures, decisions and pending checks are unchanged from 0.7; no field observations or evaluation results are added.\n" + history
    )
    history = replace_once(
        history, "This teaching pack expands Guide 0.4 Appendix A4 and Chapter 8, and accompanies Guide 0.7.",
        f"This teaching pack expands Guide 0.4 Appendix A4 and Chapter 8, and accompanies Guide {VERSION}.")
    history = replace_once(
        history, "Silvergum worked case pack, draft 0.7, 28 November 2026, oibok.org.",
        f"Silvergum worked case pack, draft {VERSION}, {DATE}, oibok.org.")
    return current + "## Sources version and rights\n" + history


def update_furniture(doc):
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = re.sub(r"DRAFT \d+(?:\.\d+)*", "DRAFT " + VERSION, node.text)
                node.text = node.text.replace("28 November 2026", DATE)


def refine_pagination(doc, book):
    base_refine_pagination(doc, book)
    if book == "Guide":
        # The added purpose paragraph fills the opening page. Keep the rights
        # section together on the next page, before the retained contents page.
        next(p for p in doc.paragraphs if p.text == "Publication rights").paragraph_format.page_break_before = True
    elif book == "Working-Companion":
        # Keep the complete contents and its closing note together after the
        # expanded purpose page rather than orphaning the note on its own page.
        next(p for p in doc.paragraphs if p.text == "Contents").paragraph_format.page_break_before = True


base_refine_pagination = base.refine_pagination


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", choices=list(base.BOOKS), action="append")
    parser.add_argument("--sources-only", action="store_true")
    args = parser.parse_args()
    transform = {"Guide": guide_source, "Working-Companion": companion_source,
                 "Silvergum-Case-Pack": case_pack_source}
    base.VERSION, base.PREVIOUS_VERSION = VERSION, PREVIOUS_VERSION
    base.DATE, base.EDITION = DATE, EDITION
    base.update_furniture = update_furniture
    base.refine_pagination = refine_pagination
    for book in args.book or base.BOOKS:
        stem = base.BOOKS[book]
        previous = ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md"
        source = ROOT / f"content/guide/{stem}-draft-{VERSION}.md"
        source.write_text(transform[book](previous.read_text()))
        if not args.sources_only:
            base.build(book)


if __name__ == "__main__":
    main()
