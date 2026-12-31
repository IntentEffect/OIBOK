"""Reproduce RI-09 current navigation from the preserved RI-08 source baseline.

Run from any directory. --check compares the generated navigation without writing.
Only current indexes, routing metadata and newly versioned guidance are generated;
historical chapter, register, Guide and research files remain unchanged.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[2]
BASE = "2dbaa61c74ba673922e2b6168e4b9812f5ab66c1"
DATE = "31 December 2026"
# UTC time read from the clock tool when this publication metadata was prepared.
PUBLISHED_AT = "2026-12-31T00:04:19Z"
GUIDE_OLD, GUIDE_NEW = "0.7.13", "0.7.14"
OUTPUTS: dict[str, str] = {}


def original(path: str) -> str:
    return subprocess.run(
        ["git", "show", f"{BASE}:{path}"],
        cwd=ROOT, check=True, text=True, capture_output=True,
    ).stdout


def output(path: str, text: str) -> None:
    assert path not in OUTPUTS, f"Duplicate output: {path}"
    OUTPUTS[path] = text


def replace_once(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, f"Expected one occurrence: {old[:100]}"
    return text.replace(old, new, 1)


def json_text(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def prepend_after_title(text: str, insertion: str) -> str:
    point = text.index("\n\n") + 2
    return text[:point] + insertion + text[point:]


def prepare() -> dict:
    pages = json.loads(original("website/extra-pages.json"))
    chapters = [
        ("004-Decision-and-Authority", "0.5", "0.6"),
        ("005-Coordination-and-Collective-Action", "0.4", "0.5"),
        ("010-Integrated-and-Responsible-Organisational-Intelligence", "0.11", "0.12"),
    ]
    mapping = {
        f"content/knowledge/Project-OI-BOK-{stem}-v{old}.md":
        (f"content/knowledge/Project-OI-BOK-{stem}-v{new}.md", old, new)
        for stem, old, new in chapters
    }
    registers = [
        ("PROP", "Consolidated-Proposition-and-Evidence-Register", "0.9", "0.10"),
        ("TRACE", "Cross-Chapter-Traceability-Matrix", "0.9", "0.10"),
        ("OPEN", "Consolidated-Research-Limitations-and-Open-Questions-Register", "0.10", "0.11"),
        ("DIAG", "Consolidated-Failure-Mode-Quality-and-Indicator-Index", "0.8", "0.9"),
    ]
    for component, title, old, new in registers:
        mapping[f"content/research/Project-OI-BOK-{component}-001-{title}-v{old}.md"] = (
            f"content/research/Project-OI-BOK-{component}-001-{title}-v{new}.md", old, new
        )

    old_paths = {page["path"] for page in pages}
    archives = []
    changed_working = []
    guide_descriptions = {
        "/guide/": "Connect an artefact's stated purpose to its actual use, decision authority and receiving work.",
        "/guide/read/": "Proportionate questions about evidence, criteria, decisions, acceptance and continuing ownership.",
        "/guide/companion/": "An optional blank decision-artefact record with conditions, refusal, revision and later review.",
        "/guide/silvergum/": "Preserved fictional cases with a separate proposed decision-artefact inquiry and unknown outcomes.",
    }
    for page in pages:
        if page["source"] in mapping and page["path"].endswith("/working/"):
            target, old, new = mapping[page["source"]]
            archived = copy.deepcopy(page)
            archived["path"] = page["path"].removesuffix("/working/") + "/archive/" + old.replace(".", "-") + "/"
            assert archived["path"] not in old_paths, f"Archive already exists: {archived['path']}"
            archived["title"] = page["title"] + f" (archived {old})"
            archives.append(archived)
            changed_working.append(page["path"])
            page.update(
                source=target,
                component_version=new,
                version=f"Working research edition {new} · RI-09 · {DATE}",
                research_initiative="RI-09",
                publication_record="/research/ri-09/publication-record/",
                description="Decision-artefact use, authority, acceptance and revision qualifications; original propositions and empirical limits preserved.",
            )
        if page["path"] in guide_descriptions:
            page["source"] = page["source"].replace(GUIDE_OLD, GUIDE_NEW)
            page["title"] = page["title"].replace(GUIDE_OLD, GUIDE_NEW)
            page.update(
                component_version=GUIDE_NEW,
                version=f"Draft {GUIDE_NEW} · Decision-enabling artefacts and acceptance · For practitioner review · {DATE}",
                description=guide_descriptions[page["path"]],
            )
        if page["path"] == "/model/reference/":
            page["source"] = "content/model/reference-ri09.md"
        if page["path"] == "/for-agents/":
            page.update(source="content/agents/instructions-ri09.md", component_version="0.4", version="Agent guide 0.4")
    assert len(archives) == len(mapping) == 7
    pages.extend(archives)
    entries = [
        ("content/research/ri09-decision-artefacts.md", "/research/ri-09/", "RI-09: Decision-enabling artefacts and acceptance"),
        ("content/research/ri09-review-2026-12-31/OIBOK-RI09-Review-v0.1-2026-12-31.md", "/research/ri-09/review/", "RI-09: critical review"),
        ("content/research/ri09-review-2026-12-31/OIBOK-RI09-Decision-Artefact-Specification-v0.1-2026-12-31.md", "/research/ri-09/specification/", "RI-09: candidate decision-artefact specification"),
        ("content/research/ri09-review-2026-12-31/OIBOK-RI09-Study-and-Integration-Plan-v0.1-2026-12-31.md", "/research/ri-09/study-design/", "RI-09: study and integration plan"),
        ("content/research/ri09-review-2026-12-31/OIBOK-RI09-Research-Protocol-v0.1-2026-12-31.md", "/research/ri-09/protocol/", "RI-09: bounded research protocol"),
        ("content/research/ri09-sources.md", "/research/ri-09/sources/", "RI-09: source appraisals"),
        ("content/research/ri09-claims.md", "/research/ri-09/claims/", "RI-09: qualified claim ledger"),
        ("content/research/ri09-audit.md", "/research/ri-09/audit/", "RI-09: executed research audit"),
        ("content/research/ri09-publication-record.md", "/research/ri-09/publication-record/", "RI-09: publication decisions"),
    ]
    for source, path, title in entries:
        assert path not in old_paths
        pages.append({
            "source": source, "path": path, "title": title,
            "description": "Bounded review, qualified claims and optional decision-artefact records; independent review and empirical validation remain open.",
            "section": "Research",
            "kind": "editorial-source-check" if path.endswith(("/sources/", "/audit/")) else "editorial-evidence-update",
            "version": f"RI-09 working publication edition 0.1 · {DATE}",
            "component_version": "0.1",
        })
    assert len({page["path"] for page in pages}) == len(pages)
    output("website/extra-pages.json", json_text(pages))

    blogs = json.loads(original("website/blog-posts.json"))
    blog_path = "/blog/the-decision-your-document-is-supposed-to-enable/"
    assert blog_path not in {post["path"] for post in blogs}
    blogs.append({
        "source": "content/blog/the-decision-your-document-is-supposed-to-enable.md",
        "path": blog_path,
        "title": "The decision your document is supposed to enable",
        "description": "Follow a document into the decision, acceptance and work it is meant to support, including what happens when someone says no.",
        "section": "Blog", "author": "Clayton Read", "published": "2026-12-31",
        "published_at": PUBLISHED_AT, "category": "AI and organisations",
        "kind": "blog-post", "version": "Article 1.0", "component_version": "1.0",
    })
    output("website/blog-posts.json", json_text(blogs))

    announcement = (
        "**31 December 2026: decision-enabling artefacts and acceptance.** "
        "[RI-09](/research/ri-09/) examines an artefact's stated purpose, actual use, decision authority, criteria, acceptance and revision through 22 source appraisals and 12 qualified claims. "
        "Working Chapters 4, 5 and 10, research registers and Guide/Companion 0.7.14 carry the bounded integration. "
        "[Publication record](/research/ri-09/publication-record/). Independent human review and empirical validation remain open.\n\n"
    )
    for name in ("content/research/index.md", "content/knowledge/index.md"):
        text = prepend_after_title(original(name), announcement)
        if name == "content/knowledge/index.md":
            text = text.replace("[OIBOK Guide (draft 0.7.13)](/guide/read/)", "[OIBOK Guide (draft 0.7.14)](/guide/read/)")
        output(name, text)

    text = original("content/guide/index.md")
    lines = []
    for line in text.splitlines():
        if line.startswith("**New in 0.7.13.**"):
            line = line.replace("**New in 0.7.13.**", "**Retained from 0.7.13.**", 1)
        elif not line.startswith("**Retained from"):
            line = line.replace(GUIDE_OLD, GUIDE_NEW)
        lines.append(line)
    text = "\n".join(lines) + "\n"
    new = (
        "**New in 0.7.14.** Connect a decision-enabling artefact to the question, actual version, criteria and authority involved. "
        "Keep receipt, understanding, acceptance, permission to act and later results distinct. Record conditions, refusal or revision and who remains responsible for unfinished work. "
        "The Companion adds an optional blank record; Silvergum adds a separate proposed inquiry with unknown outcomes. "
        "[RI-09 review](/research/ri-09/review/) · [Candidate specification](/research/ri-09/specification/) · [Publication record](/research/ri-09/publication-record/).\n\n"
    )
    text = replace_once(text, "**Retained from 0.7.13.**", new + "**Retained from 0.7.13.**")
    text = replace_once(text, "Guide 0.7.11 is the current complete edition.", "Guide 0.7.14 is the current complete edition.")
    text = replace_once(text, "Guide 0.7.11 and Working Companion 0.7.11 are **drafts for practitioner review**.", "Guide 0.7.14 and Working Companion 0.7.14 are **drafts for practitioner review**.")
    text = replace_once(text,
        "Section 10 is a separate fictional sensemaking illustration with unknown outcomes. The blank Toolkit canvases remain version 0.1.",
        "Sections 10, 11 and 12 add separate fictional inquiries into sensemaking, capability support and a scheduling pack at a decision, each with unknown outcomes. The blank Toolkit canvases remain version 0.1.")
    output("content/guide/index.md", text)

    text = original("README.md")
    text = text.replace("[Read or download the OIBOK Guide (draft 0.7.13)]", "[Read or download the OIBOK Guide (draft 0.7.14)]")
    text = replace_once(text, "**Guide 0.7.13, Working Companion 0.7.13, Silvergum case pack 0.7.13,", "**Guide 0.7.14, Working Companion 0.7.14, Silvergum case pack 0.7.14,")
    text = replace_once(text, "Agent guidance 0.3 is", "Agent guidance 0.4 is")
    new = (
        "The **31 December 2026 RI-09 update** adds the [decision-enabling artefacts review](https://oibok.org/research/ri-09/), "
        "22 source appraisals, 12 qualified claims, optional decision-artefact records and a proposed study. "
        "Chapters 4 **0.6**, 5 **0.5**, 10 **0.12**, PROP/TRACE **0.10**, OPEN **0.11**, DIAG **0.9** and Guide/Companion/Silvergum **0.7.14** contain the working integration. "
        "The update distinguishes stated purpose and actual use, prospective criteria, decision authority, acceptance, continued responsibility and revision. "
        "Original proposition statements and evidence grades are preserved. Independent human review and field validation remain outstanding.\n\n"
    )
    text = replace_once(text, "The **31 December 2026 RI-08 update**", new + "The **31 December 2026 RI-08 update**")
    output("README.md", text)

    changelog = """## 31 December 2026: RI-09 decision-enabling artefacts and acceptance

- Added a bounded 22-source review, 12 qualified claims, source/access audit, optional decision-artefact records and prospective study plan.
- Integrated decision, authority, acceptance and lifecycle qualifications in Chapters 4 (0.6), 5 (0.5) and 10 (0.12).
- Updated PROP/TRACE to 0.10, OPEN to 0.11 and DIAG to 0.9 while retaining original rows, wording and evidence grades.
- Updated Guide, Companion and Silvergum to 0.7.14 and agent guidance to 0.4; retained earlier fictional observations and research release 1.0.
- Added the article [The decision your document is supposed to enable](https://oibok.org/blog/the-decision-your-document-is-supposed-to-enable/).
- Publication receipt separately records merge, hosted build and live-site verification. Independent human review and field validation remain open.

"""
    output("CHANGELOG.md", prepend_after_title(original("CHANGELOG.md"), changelog))

    for path in sorted((ROOT / "content/diagrams").glob("*.md")):
        name = path.relative_to(ROOT).as_posix()
        output(name, original(name).replace(GUIDE_OLD, GUIDE_NEW))
    for name in ("content/tools/index.md", "content/model/index.md"):
        output(name, original(name).replace(GUIDE_OLD, GUIDE_NEW))
    output("content/model/reference-ri09.md", original("content/model/reference-ri08.md").replace(GUIDE_OLD, GUIDE_NEW))

    text = original("content/agents/instructions-ri08.md").replace("Agent guide 0.3", "Agent guide 0.4").replace(GUIDE_OLD, GUIDE_NEW)
    text = replace_once(text,
        "identifies current working editions and preserved history.",
        "identifies the editions introduced by that update and preserved history.")
    text = replace_once(text,
        "Current editions are listed in the [publication record](https://oibok.org/research/ri-08/publication-record/).",
        "The editions introduced by RI-08 are listed in its [publication record](https://oibok.org/research/ri-08/publication-record/).")
    guidance = """## RI-09: decision-enabling artefacts and acceptance

Use the [RI-09 review](https://oibok.org/research/ri-09/review/) and [candidate specification](https://oibok.org/research/ri-09/specification/) when a document, model, record or other artefact is claimed to support a decision. State its purpose and distinguish intended use from observed use. Record the actual version, material evidence and uncertainty, criteria and changes to them, and the person or body with authority to decide. An artefact can support several decisions; exploratory or reference work need not have one immediate decision.

Keep acknowledgement, demonstrated understanding, acceptance of specified work, authorisation to act, execution and results distinct. These are questions for the case, not a mandatory sequence or maturity ladder. Do not infer acceptance from delivery, silence or a polished AI account. Use authority already provided; ask for a new decision only when the existing mandate or relevant conditions require it.

When work is declined, conditional or returned for revision, identify the reason, unresolved conditions, next action and owner who remains responsible. Record what changed, who may resolve it and when a decision or acceptance must be revisited. Keep previous decisions and versions traceable; a corrected document does not by itself establish that affected people received or accepted the change.

Reuse existing records where possible. The candidate record is optional and unvalidated. Compare its usefulness and preparation, interpretation and maintenance burden with competent existing practice. Keep decision-time defensibility and later outcomes separate, using Outcome and Learning Record 0.4 when relevant. Independent review and field evaluation remain open; [the RI-09 publication record](https://oibok.org/research/ri-09/publication-record/) lists the current working editions introduced by this update.

"""
    text = replace_once(text, "## RI-07 working guidance\n", guidance + "## RI-07 working guidance\n")
    output("content/agents/instructions-ri09.md", text)

    text = original("website/agents.mjs")
    text = replace_once(text, "const agentGuide = { version: '0.3',", "const agentGuide = { version: '0.4',")
    text = replace_once(text, "Current RI-08 working editions, dated", "Earlier RI-08 working editions, dated")
    line = "    `Current RI-09 working editions, dated 31 December 2026: Chapter 4 at 0.6, Chapter 5 at 0.5 and Chapter 10 at 0.12; PROP and TRACE at 0.10, OPEN at 0.11 and DIAG at 0.9; Guide, Working Companion and Silvergum at 0.7.14. Decision-artefact records are optional and unvalidated. Distinguish claimed use, actual evidence and versions, criteria, authority, acceptance, continuing ownership and later outcomes. These distinctions are not a mandatory sequence or maturity ladder. Outcome and Learning Record 0.4 is reused. Independent human review and empirical evaluation remain open. Read the publication record at ${absolute('/research/ri-09/publication-record/')}.`,\n"
    text = replace_once(text, "    `Earlier RI-08 working editions, dated", line + "    `Earlier RI-08 working editions, dated")
    output("website/agents.mjs", text)

    return {
        "baseline": BASE,
        "new_research_routes": [path for _, path, _ in entries],
        "working_routes_updated": changed_working,
        "archive_routes_added": [page["path"] for page in archives],
        "blog_posts": len(blogs), "blog_published_at": PUBLISHED_AT,
        "guide_version": GUIDE_NEW, "agent_guide_version": "0.4",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare expected navigation without writing files")
    args = parser.parse_args()
    summary = prepare()
    changed = []
    for name, expected in OUTPUTS.items():
        path = ROOT / name
        if not path.exists() or path.read_text() != expected:
            changed.append(name)
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(expected)
    summary.update(
        mode="check" if args.check else "write",
        changed_files=changed,
        generated_files=[
            {"path": name, "sha256": hashlib.sha256(text.encode()).hexdigest()}
            for name, text in OUTPUTS.items()
        ],
    )
    print(json_text(summary), end="")
    if args.check and changed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
