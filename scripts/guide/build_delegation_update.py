"""Build Guide 0.7.2 from the issued 0.7.1 sources and Word editions.

Preserve prior editions, covers, figures, styles and historical version notes.
Render each DOCX with the document skill renderer, refresh static contents with
build_editorial_update.py --toc, then render again and inspect the final pages.
The verified render supplies the published PDF. No field results are added.
"""
from __future__ import annotations

import argparse
import copy
import re
from pathlib import Path

from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

import build_readability_update as base

ROOT = Path(__file__).resolve().parents[2]
VERSION = "0.7.2"
PREVIOUS_VERSION = "0.7.1"
DATE = "10 December 2026"
EDITION = "Delegation, representation and evaluation edition"
WATCH = "https://oibok.org/research/evidence-watch-2026-12-10/"


def replace_once(text, before, after):
    if text.count(before) != 1:
        raise ValueError(f"Expected one source match: {before[:100]}")
    return text.replace(before, after, 1)


def current_edition(text):
    return text.replace(PREVIOUS_VERSION, VERSION).replace("30 November 2026", DATE)


def guide_source(text):
    current, history = text.split("### Editorial and evidence checks\n", 1)
    current = current_edition(current)
    current = replace_once(
        current,
        "This editorial edition clarifies the AI-use question that prompted OIBOK and its connection to the broader organisational intelligence inquiry. It retains Guide 0.7's practical wording and Chapter 6 editorial reconciliation, together with the [27 November evidence-watch applications](https://oibok.org/research/evidence-watch-2026-11-27/) and their source limits.",
        f"This edition adds proposed checks for ending delegation, testing knowledge representations on reserved work, comparing total effort and rehearsing agent coordination. The [10 December evidence watch]({WATCH}) records their source rationale and limits. Earlier practical guidance, fictional results and the research model are retained.")
    current = replace_once(
        current,
        "Guide 0.7.2 clarifies why OIBOK began with effective organisational AI use and how that question led to the broader research. It retains the Plain-language practice edition's guidance through cases, decisions and working records, including the complete fictional booking decision in Chapter 6. The full reading view and downloads contain the same Guide text.",
        "Guide 0.7.2 extends the existing knowledge, authority, coordination and evaluation guidance with focused questions to test in practice. It retains the original AI-use purpose and the complete fictional booking decision in Chapter 6. The full reading view and downloads contain the same Guide text.")

    before = "## 4 Clarify decisions coordination and execution\n"
    addition = f"""### Reserve work for an independent check

Before refining a knowledge map or ontology, reserve representative cases that its authors will not use to build or tune it. Include ordinary work, an exception and a changed rule where these matter. Agree the task, acceptable outcome and who can judge accuracy and authority before revealing the cases. Use authorised, appropriately protected records.

Ask someone other than the representation's author to work through the reserved cases. Compare current source access or simpler search with the proposed representation, allowing comparable time, tools and expert help. Record what the person did, which source supported the answer, mistakes, unanswered questions and effort. A clear diagram or fluent explanation is insufficient evidence of correct action.

Keep this test set separate from development examples. If a case is used to repair the representation, mark it as a development case and use another suitable case for the next independent check. Retest affected work after a rule or source changes. These are proposed evaluation steps, with no completed OIBOK field result. [Source rationale and limits]({WATCH}#ew-1210-03).

"""
    current = replace_once(current, before, addition + before)

    before = "### Treat a handoff as an accepted dependency\n"
    addition = f"""### Return delegated work safely

Before delegation begins, name the person who can narrow, suspend or end it and the person who will receive unfinished work. Review the arrangement when the task, consequences, sources, permissions or receiving team changes, or when the agreed review capacity is no longer available. A scheduled review does not replace an immediate response to a breached limit.

When delegation ends, distinguish three records:

- **Future permission:** which further actions are no longer authorised, when that change takes effect and how access or queued work will be controlled.
- **Actions already underway:** what was requested, what completed and what remains uncertain. Check the external state before repeating, cancelling or correcting an action.
- **Continuing obligations:** promises, accepted dependencies and consequences that still need an owner, including communication with affected people.

Ending permission does not erase an earlier customer commitment or reverse an action already completed. Some effects cannot be reversed. The decision owner must identify the available correction, recovery or escalation and its authority. The incoming person needs current evidence, access, skills, time and capacity to continue; their name in a record is not enough.

In a fictional booking rehearsal, suspend an assistant while a booking update is unresolved. The scheduler checks the booking system before another attempt, the coordinator retains the customer promise, and the authorised manager decides any correction. Record acceptance of the remaining work and the customer communication separately. This is an original practice proposal, not a completed trial. [Source rationale and limits]({WATCH}#ew-1210-01).

"""
    current = replace_once(current, before, addition + before)

    before = "### Specify completion exceptions and recovery\n"
    addition = f"""### Rehearse how shared plans are revised

Where several AI agents may revise a shared plan, use a safe, isolated comparison to test the timing of those revisions. Compare simultaneous updates with updates that refresh the shared state between decisions. Keep the task, information, resources and outcome criteria comparable, and record whether agents are told how many others may act at once. Observe overshooting, withdrawal, duplicate commitments and time spent correcting the plan.

This is a proposed computational rehearsal. Its results would apply to the tested arrangement; they would not establish how human teams should schedule meetings or make every decision. Test the failure mechanism relevant to the work before changing operating practice. Preserve existing authority and approvals throughout. [Source rationale and limits]({WATCH}#ew-1210-05).

"""
    current = replace_once(current, before, addition + before)

    before = "### Design meaningful human work\n"
    addition = "Before allowing an AI system to pass work to another agent, specify what may be delegated onward, which context and restrictions must travel with it and who remains responsible for the result. Apply the same review, handback and recovery conditions to the resulting work. The number of agents does not expand the original permission.\n\n"
    current = replace_once(current, before, addition + before)

    before = "Write down competing explanations before choosing one."
    addition = f"""For a proposed agent team, include a simpler arrangement with a realistic opportunity for human clarification or correction. Agree comparable limits on cost and elapsed time before comparing results. Record computing charges alongside the person's time spent explaining the request, inspecting results, directing corrections, resolving disagreements and accepting the final work. A reduction in visible errors does not establish a reduction in all human work.

Keep output checking and direction of the task distinguishable in the record. If human inspection time or downstream effort is unmeasured, name that gap before making a total-effort claim. The comparison should inform the local decision; it does not assume that either one agent or several will always be preferable. [Source rationale and limits]({WATCH}#ew-1210-04).

"""
    current = replace_once(current, before, addition + before)
    current = replace_once(
        current, "### Further methodological reading and licence source\n",
        f"**EW10.** [Evidence watch: delegation, representations and coordination]({WATCH}), 10 December 2026. Source appraisals and limits supporting the proposed checks in Chapters 3 to 6. The Guide's procedures and fictional rehearsals are editorial applications, with no claim that these studies validate OIBOK or the proposed interventions.\n\n### Further methodological reading and licence source\n")
    current = replace_once(current, "version 0.7.2, AI origins and purpose clarification, 10 December 2026", f"version {VERSION}, {EDITION}, {DATE}")
    history = replace_once(
        history, "### Guide version and contributions\n\n",
        "### Guide version and contributions\n\n"
        f"**Guide {VERSION}, {DATE}.** {EDITION}. Adds proposed checks for return of delegated work, reserved-case representation evaluation, comparable-resource evaluation of agent arrangements and coordination timing in a safe computational rehearsal. The Companion adds corresponding prompts; the Silvergum pack adds a clearly separate proposed follow-up exercise. The existing fictional observations, OIBOK research release 1.0 and Practical Toolkit 0.1 remain unchanged. Source findings and limits are appraised in the [10 December evidence watch]({WATCH}); independent practitioner review and field validation remain pending.\n\n")
    return current + "### Editorial and evidence checks\n" + history


def companion_source(text):
    current, history = text.split("## 7 Sources and rights\n", 1)
    current = current_edition(current)
    current = replace_once(
        current,
        "Companion 0.7.2 clarifies the AI-use question that prompted OIBOK and its connection to the broader research. It retains the preparation and handoff instructions from the Plain-language practice edition alongside the Guide’s Chapters 3–8.",
        "Companion 0.7.2 adds focused prompts for reserved-case evaluation, total human effort and safe return of delegated work. They extend the existing records and remain proposed practice alongside the Guide's Chapters 3 to 8.")
    current = replace_once(current,
        "| Task to compare, current arrangement, simpler alternative and agreed outcome | |",
        "| Task to compare, current arrangement, simpler alternative and agreed outcome | |\n| Reserved cases not used to build or tune the representation; independent user, permitted help and acceptance criteria | |\n| Source or rule change, affected cases and evidence required before relying on the revised representation | |")
    current = replace_once(current,
        "### Results to continuing practice\n",
        f"For an agent arrangement, record the simpler alternative, permitted human feedback, comparable cost and time limits, and final acceptance criteria. Count time spent stating the task, checking, correcting, coordinating and accepting work, including receiving teams. Identify any unmeasured effort. If testing shared-plan revisions, record the isolated rehearsal conditions, state-refresh timing and observed failure; do not present a simulation as a workplace result. [Evidence and limits]({WATCH}).\n\n### Results to continuing practice\n")
    current = replace_once(current,
        "| Incoming owner, delegated authority, location of guidance and recovery route | |",
        "| Incoming owner, delegated authority, location of guidance and recovery route | |\n| Future permission withdrawn or changed; effective time and control of further actions | |\n| Actions underway, completed effects and uncertain outcomes; source checked before retry or correction | |\n| Existing promises and dependencies; continuing owner, receiving acceptance and required communication | |\n| Receiving person's access, skills, time and capacity; authority for correction or restart | |")
    current = replace_once(current,
        "### Agree the cross-team decision\n",
        f"When a delegation ends, use the added fields to reconcile the actual state of work. A revoked permission does not establish that an earlier action was undone or a promise discharged. Preserve the original decision and date the handback, remaining obligations and acceptance. The [Guide's proposed handback rehearsal](https://oibok.org/guide/decisions-and-handoffs/#return-delegated-work-safely) supplies an example; the [10 December evidence watch]({WATCH}) records source limits.\n\n### Agree the cross-team decision\n")
    history = replace_once(history, "Publication content is licensed under ",
        f"Companion {VERSION}, {DATE}, adds reserved-case representation checks, comparable-resource and whole-human-work prompts, and separate entries for future permission, actions underway and continuing obligations. These are proposed applications informed by the [10 December evidence watch]({WATCH}). Existing fictional results and research/toolkit versions are retained; no completed field test is claimed.\n\nPublication content is licensed under ")
    history = replace_once(history,
        "OIBOK Working Companion 0.7.1, AI origins and purpose clarification, 30 November 2026",
        f"OIBOK Working Companion {VERSION}, {EDITION}, {DATE}")
    return current + "## 7 Sources and rights\n" + history


def case_pack_source(text):
    current, history = text.split("## Sources version and rights\n", 1)
    current = current_edition(current)
    before = "## Sources version and rights\n"
    addition = f"""## 8 Proposed follow-up exercise: return work and check its representation

**Proposed exercise only.** This extension adds no event to SG-E01 to SG-E08 and no result to OL-SG-01. The completed fictional sequence above remains unchanged. The [10 December evidence watch]({WATCH}) supplies the rationale and evidence limits; the exercise itself is an OIBOK teaching proposal.

Before another routine-work trial, the service owner could rehearse ending an assistant's delegation while a booking update remains uncertain. No AI booking authority is introduced into the completed case. For the rehearsal, specify the hypothetical permission and then withdraw further action. The scheduler checks the external booking state before retrying; the coordinator retains the customer promise. The authorised manager decides any correction and names a receiver with the access, skill, time and capacity to finish the work. Record future permission, actions underway and continuing obligations separately, with receiving acceptance and customer communication.

To test a proposed shared representation, reserve an authorised case not used to design it, such as a different late amendment. Ask an unfamiliar colleague to identify the current scope, who may approve it and the permitted next step. Compare the representation with current source access or simpler search under comparable conditions. Retain mistakes, unresolved questions and correction effort.

Agree the comparison and limits before observing results. Include time spent explaining, checking, directing corrections and accepting the work across sales, scheduling and coordination. The existing sales-preparation measure alone cannot establish total labour savings. Keep any new findings in a separately dated record; do not backfill the completed fictional results.

"""
    history = f"\nCase pack {VERSION}, {DATE}, adds a separate proposed handback and representation exercise. Earlier fictional events, observations, counts, decisions and pending reviews are preserved. The additional exercise is not a completed field application or an extension of the recorded trial results.\n" + history
    history = replace_once(history,
        "and accompanies Guide 0.7.1.", f"and accompanies Guide {VERSION}.")
    history = replace_once(history,
        "Silvergum worked case pack, draft 0.7.1, 30 November 2026", f"Silvergum worked case pack, draft {VERSION}, {DATE}")
    return current + addition + before + history


def update_furniture(doc):
    # Keep the expanded Chapter 3 independent check from stranding the
    # Chapter 4 introduction before its retained full-page diagram.
    for paragraph in doc.paragraphs:
        if paragraph.text == "4 Clarify decisions coordination and execution":
            paragraph.paragraph_format.page_break_before = True
    for part in doc.part.package.parts:
        if not str(part.partname).startswith(("/word/header", "/word/footer")):
            continue
        for node in part.element.iter(qn("w:t")):
            if node.text:
                node.text = re.sub(r"DRAFT \d+(?:\.\d+)*", "DRAFT " + VERSION, node.text)
                node.text = node.text.replace("30 November 2026", DATE)
    if doc.paragraphs[0].text == "Silvergum worked case pack":
        label = "8 Proposed follow-up exercise: return work and check its representation"
        heading = next(p for p in doc.paragraphs if p.text == label)
        heading.paragraph_format.page_break_before = True
        bookmark_id = str(max([int(n.get(qn("w:id"))) for n in doc.element.iter(qn("w:bookmarkStart"))] or [0]) + 1)
        start, end = OxmlElement("w:bookmarkStart"), OxmlElement("w:bookmarkEnd")
        start.set(qn("w:id"), bookmark_id)
        start.set(qn("w:name"), "guide072_followup")
        end.set(qn("w:id"), bookmark_id)
        heading._p.insert(1, start)
        heading._p.append(end)
        previous = next(p for p in doc.paragraphs if p.text.startswith("7 What to transfer") and "\t" in p.text)
        node = copy.deepcopy(previous._p)
        previous._p.addnext(node)
        entry = Paragraph(node, doc._body)
        hyperlink = entry._p.find(qn("w:hyperlink"))
        hyperlink.set(qn("w:anchor"), "guide072_followup")
        for i, text in enumerate(hyperlink.iter(qn("w:t"))):
            text.text = label if i == 0 else ""
    doc.core_properties.author = "OIBOK contributors"
    doc.core_properties.last_modified_by = "OIBOK contributors"
    doc.core_properties.keywords = f"OIBOK, organisational intelligence, practice, guide, draft {VERSION}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", choices=list(base.BOOKS), action="append")
    parser.add_argument("--sources-only", action="store_true")
    args = parser.parse_args()
    transforms = {"Guide": guide_source, "Working-Companion": companion_source,
                  "Silvergum-Case-Pack": case_pack_source}
    base.VERSION, base.PREVIOUS_VERSION = VERSION, PREVIOUS_VERSION
    base.DATE, base.EDITION = DATE, EDITION
    base.update_furniture = update_furniture
    for book in args.book or base.BOOKS:
        stem = base.BOOKS[book]
        previous = ROOT / f"content/guide/{stem}-draft-{PREVIOUS_VERSION}.md"
        target = ROOT / f"content/guide/{stem}-draft-{VERSION}.md"
        target.write_text(transforms[book](previous.read_text()))
        if not args.sources_only:
            base.build(book)


if __name__ == "__main__":
    main()
