"""Verify RI-09 publication integrity against its preserved RI-08 baseline.

Run without flags for a read-only check. Use --write before packaging to save the
integrity record, then --package to verify the package without changing a member.
This verifies publication records and preservation, not empirical validity.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import zipfile


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "downloads/research/ri09"
DATE = "2026-12-31"
BASE = "2dbaa61c74ba673922e2b6168e4b9812f5ab66c1"
TREE = "6ae74367806bd18b8df1251799ddeffab6022499"
CHAPTERS = [
    ("004-Decision-and-Authority", "0.5", "0.6"),
    ("005-Coordination-and-Collective-Action", "0.4", "0.5"),
    ("010-Integrated-and-Responsible-Organisational-Intelligence", "0.11", "0.12"),
]
REGISTERS = {
    "TRACE": ("0.9", "0.10", {
        "integrated_stages": "Integrated-Stage-Register",
        "chapters": "Chapter-Trace-Register",
        "process_stages": "Process-Stage-Register",
        "transitions": "Transition-Register",
        "constructs": "Construct-Trace-Register",
        "propositions": "Proposition-Trace-Matrix",
    }),
    "OPEN": ("0.10", "0.11", {
        "source_open_items": "Source-Open-Item-Register",
        "integrated_open_questions": "Integrated-Open-Question-Register",
    }),
    "DIAG": ("0.8", "0.9", {
        "failure_modes": "Failure-Mode-Register",
        "quality_dimensions": "Quality-Dimension-Register",
        "indicator_groups": "Indicator-Group-Register",
        "indicators": "Indicator-Register",
    }),
}
REGISTER_MARKDOWN = {
    "PROP": ("Consolidated-Proposition-and-Evidence-Register", "0.9", "0.10", None),
    "TRACE": ("Cross-Chapter-Traceability-Matrix", "0.9", "0.10",
              ("## 15. Machine-Readable Artefacts", "## 16. Historical First-Release Workflow")),
    "OPEN": ("Consolidated-Research-Limitations-and-Open-Questions-Register", "0.10", "0.11",
             ("## 18. Machine-Readable Artefacts", "## 19. Historical First-Release Workflow")),
    "DIAG": ("Consolidated-Failure-Mode-Quality-and-Indicator-Index", "0.8", "0.9",
             ("## 20. Machine-Readable Register Fields", "## 21. Historical First-Release Workflow")),
}
TEMPLATES = (
    "Artefact-Decision-Relation", "Criterion-Disposition", "Change-Follow-Up",
)
DOCUMENTS = (
    "Review", "Decision-Artefact-Specification", "Study-and-Integration-Plan", "Research-Protocol",
)
CLAIM_RE = re.compile(r"\bRI09-CL\d{2}\b")
SOURCE_RE = re.compile(r"\bRI09-[A-Z]\d{2}\b")
# These are concrete private-input markers, not a claim of semantic leak detection.
PRIVATE_RE = re.compile(
    r"Coursera|The AI Transformation Advisor|private[-_]inputs|private-audit"
    r"|/workspace/scratch/|/home/oai/share/|/mnt/data/", re.I,
)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def file_for(label, versioned=False, extension="json"):
    middle = "-v0.1" if versioned else ""
    return OUT / f"OIBOK-RI09-{label}{middle}-{DATE}.{extension}"


def csv_data(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        rows = list(reader)
    require(fields and len(fields) == len(set(fields)), f"Missing or duplicate CSV headers: {path}")
    require(all(None not in row and None not in row.values() for row in rows), f"Malformed CSV row: {path}")
    return fields, rows


def scalar(value):
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return "" if value is None else str(value)


def ids_in(value):
    require(isinstance(value, str), "Register references must be semicolon-delimited text")
    items = [] if not value else value.split("; ")
    require(len(items) == len(set(items)) and all(items), f"Duplicate or empty references: {value}")
    return set(items)


def safe_member(name):
    path = PurePosixPath(name)
    return bool(name) and not path.is_absolute() and ".." not in path.parts and "\\" not in name


def verify_baseline():
    baseline = read(file_for("Repository-Baseline"))
    require(baseline["commit"] == BASE and baseline["tree"] == TREE, "Unexpected repository baseline")
    rows = baseline["files"]
    paths = {row["path"] for row in rows}
    require(len(rows) == len(paths) == 1095, "Baseline must contain 1,095 unique files")
    require(all(safe_member(path) for path in paths), "Unsafe baseline path")

    # Recompute the narrowly scoped current-navigation outputs without writing.
    spec = importlib.util.spec_from_file_location(
        "ri09_navigation_integrity", ROOT / "scripts/research/update_ri09_navigation.py",
    )
    require(spec and spec.loader, "Navigation generator is unavailable")
    navigation = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(navigation)
    require(navigation.BASE == BASE, "Navigation generator uses a different baseline")
    navigation_summary = navigation.prepare()
    expected = navigation.OUTPUTS
    require("website/build.mjs" not in expected, "RI-09 may not modify the site builder")
    for name, value in expected.items():
        require((ROOT / name).read_bytes() == value.encode("utf-8"), f"Navigation differs from its generator: {name}")

    unchanged, modified = [], []
    for row in rows:
        path = ROOT / row["path"]
        require(path.is_file(), f"Missing baseline file: {row['path']}")
        if sha(path) == row["sha256"]:
            unchanged.append(row["path"])
        else:
            require(row["path"] in expected, f"Unexpected baseline modification: {row['path']}")
            modified.append(row["path"])
    require("website/build.mjs" in unchanged, "Site builder was not preserved")
    return baseline, expected, {
        "baseline_commit": BASE,
        "baseline_tree": TREE,
        "baseline_files": len(rows),
        "baseline_files_unchanged": len(unchanged),
        "permitted_current_updates": sorted(modified),
        "navigation_outputs_match_generator": True,
        "earlier_study_versions_and_archived_sources_unchanged": True,
        "site_builder_unchanged": True,
        "navigation": navigation_summary,
    }


def verify_evidence():
    source_document = read(file_for("Source-Appraisals", True))
    claim_document = read(file_for("Claim-Ledger", True))
    sources, claims = source_document["sources"], claim_document["claims"]
    source_ids = {row["source_id"] for row in sources}
    claim_ids = {row["claim_id"] for row in claims}
    require(len(sources) == len(source_ids) == 22, "Expected 22 unique retained sources")
    require(claim_ids == {f"RI09-CL{i:02d}" for i in range(1, 13)} and len(claims) == 12,
            "Expected 12 unique qualified claims")
    access = collections.Counter(row["access_level"] for row in sources)
    require(access == {"selected_primary_body_sections": 18, "abstract_limited": 4},
            "Source access counts differ from the publication record")
    require(source_document["metadata"]["access_counts"] == dict(access),
            "Source metadata and access appraisals differ")
    used = {source for claim in claims for source in claim["source_ids"]}
    require(used == source_ids, "Every retained source must be used, and every cited source must exist")
    for row in sources:
        require(SOURCE_RE.fullmatch(row["source_id"]), f"Malformed source identifier: {row['source_id']}")
        for key in ("title", "authors", "url", "access_level", "methods_and_sample",
                    "scope_and_limits", "warranted_OIBOK_use", "unsupported_inference",
                    "inspected_locations"):
            require(bool(row[key]), f"Missing source appraisal field: {row['source_id']} / {key}")
    for row in claims:
        require(row["source_ids"] and len(row["source_ids"]) == len(set(row["source_ids"])),
                f"Missing or repeated claim sources: {row['claim_id']}")
        for key in ("qualified_claim", "claim_type", "boundary", "empirical_status"):
            require(bool(row[key]), f"Missing qualified claim field: {row['claim_id']} / {key}")
        require("remain open" in row["empirical_status"], f"Claim does not retain its open status: {row['claim_id']}")
    for label, rows in (("Source-Appraisals", sources), ("Claim-Ledger", claims)):
        fields, exported = csv_data(file_for(label, True, "csv"))
        require(len(rows) == len(exported), f"CSV/JSON row count differs: {label}")
        for original, current in zip(rows, exported, strict=True):
            require(fields == list(original), f"CSV/JSON field order differs: {label}")
            require(current == {key: scalar(value) for key, value in original.items()},
                    f"CSV/JSON values differ: {label}")
    search = read(file_for("Search-and-Access-Log"))
    streams = search["streams"]
    actual_queries = {
        "representations": len(streams["representations"]["queries"]),
        "acceptance": len(streams["acceptance"]["queries"]),
        "root": sum(len(batch["queries"]) for batch in streams["root"]["searches"]),
    }
    require(search["exact_query_counts"] == actual_queries, "Query totals differ from the recorded queries")
    require(search["total_exact_queries"] == sum(actual_queries.values()) == 54, "Expected 54 exact queries")
    return sources, claims, {
        "source_records": len(sources), "body_sections": access["selected_primary_body_sections"],
        "limited_access": access["abstract_limited"], "qualified_claims": len(claims),
        "all_retained_sources_used": True, "exact_queries": 54, "csv_json_agree": True,
    }


def verify_registers(plan, claims):
    by_claim = {row["claim_id"]: row for row in claims}
    current_registers = {}
    row_count = export_count = 0
    targets = {"TRACE": "propositions", "OPEN": "integrated_open_questions", "DIAG": "indicators"}
    for component, (old, new, tables) in REGISTERS.items():
        prefix = f"Project-OI-BOK-{component}-001"
        before = read(ROOT / f"downloads/research/{prefix}-Complete-Register-v{old}.json")
        after = read(ROOT / f"downloads/research/{prefix}-Complete-Register-v{new}.json")
        current_registers[component] = after
        require(after["metadata"]["version"] == new and after["metadata"]["previous_component_version"] == old,
                f"Wrong register edition metadata: {component}")
        mutable_metadata = {"version", "date", "publication_status", "previous_component_version"}
        for key, value in before["metadata"].items():
            if key not in mutable_metadata:
                require(after["metadata"].get(key) == value, f"Earlier metadata changed: {component} / {key}")
        for key, value in before.items():
            if key not in tables and key != "metadata":
                require(after.get(key) == value, f"Earlier top-level guidance changed: {component} / {key}")
        for key, name in tables.items():
            previous, current = before[key], after[key]
            require(len(previous) == len(current), f"Register row count changed: {component} / {key}")
            row_count += len(previous)
            previous_fields, previous_csv = csv_data(ROOT / f"downloads/research/{prefix}-{name}-v{old}.csv")
            current_fields, current_csv = csv_data(ROOT / f"downloads/research/{prefix}-{name}-v{new}.csv")
            require(current_fields[:len(previous_fields)] == previous_fields,
                    f"Earlier CSV fields changed: {component} / {key}")
            require(len(previous_csv) == len(current_csv) == len(previous),
                    f"CSV/JSON row count changed: {component} / {key}")
            added_fields = None
            for old_row, new_row, old_csv, new_csv in zip(previous, current, previous_csv, current_csv, strict=True):
                require(all(key in new_row and new_row[key] == value for key, value in old_row.items()),
                        f"Earlier JSON row value changed: {component} / {key}")
                require(all(new_csv.get(key) == value for key, value in old_csv.items()),
                        f"Earlier CSV row value changed: {component} / {key}")
                added = set(new_row) - set(old_row)
                require(all(field.startswith("ri09_") for field in added), f"Unexpected row field: {component} / {key}")
                require(key == targets[component] or not added, f"RI-09 fields added outside the selected table: {component} / {key}")
                if added_fields is None:
                    added_fields = added
                require(added == added_fields, f"RI-09 field schema differs between rows: {component} / {key}")
                require(set(current_fields) == set(previous_fields) | added,
                        f"CSV/JSON added fields differ: {component} / {key}")
                require(all(new_csv[field] == scalar(new_row[field]) for field in added),
                        f"RI-09 CSV/JSON values differ: {component} / {key}")
            export_count += 1
    require(row_count == 1559 and export_count == 12, "Unexpected preserved register inventory")

    selections = (
        ("TRACE", "propositions", "proposition_id", "proposition_notes",
         "ri09_editorial_qualification", "ri09_qualification_date"),
        ("OPEN", "integrated_open_questions", "integrated_question_id", "open_question_notes",
         "ri09_working_disposition", "ri09_disposition_date"),
        ("DIAG", "indicators", "id", "indicator_notes", "ri09_review_guidance", "ri09_guidance_date"),
    )
    selected_ids = {}
    for component, table, id_key, plan_key, note_field, date_field in selections:
        notes = plan[plan_key]
        require(len(notes) == 8, f"Expected eight selected records: {plan_key}")
        expected = {f"OI-OPEN-IQ-{key}" if component == "OPEN" else key: value for key, value in notes.items()}
        rows = current_registers[component][table]
        require(len(rows) == len({row[id_key] for row in rows}), f"Duplicate stable identifiers: {component}")
        chosen = {row[id_key]: row for row in rows if row.get("ri09_claim_ids")}
        require(set(chosen) == set(expected), f"Selected records differ from the integration plan: {component}")
        for row in rows:
            ri_fields = {key: value for key, value in row.items() if key.startswith("ri09_")}
            require(ri_fields, f"Missing RI-09 fields: {component}")
            if row[id_key] not in chosen:
                require(all(value in ("", None, []) for value in ri_fields.values()),
                        f"Unselected record contains RI-09 data: {row[id_key]}")
                continue
            note = expected[row[id_key]]
            expected_claims = {item if item.startswith("RI09-CL") else f"RI09-CL{item}" for item in note[-1]}
            references = ids_in(row["ri09_claim_ids"])
            require(references == expected_claims and references <= set(by_claim),
                    f"Claim references differ from plan: {row[id_key]}")
            expected_sources = {source for identifier in references for source in by_claim[identifier]["source_ids"]}
            require(ids_in(row["ri09_source_records"]) == expected_sources,
                    f"Source references do not match qualified claims: {row[id_key]}")
            require(row[note_field] == note[0] and row[date_field] == DATE,
                    f"Qualification text or date differs from plan: {row[id_key]}")
            if component == "OPEN":
                require(row["ri09_remaining_question"] == note[1], f"Remaining question differs from plan: {row[id_key]}")
            if component == "DIAG":
                require("Optional unvalidated" in row["ri09_assessment_status"],
                        f"Indicator annotation loses its candidate status: {row[id_key]}")
                require(row["ri09_optional_review_record"] ==
                        "/downloads/research/ri09/OIBOK-RI09-Decision-Artefact-Template-v0.1-2026-12-31.md",
                        f"Indicator points to the wrong optional record: {row[id_key]}")
            else:
                require("Open:" in row["ri09_empirical_status"], f"Qualification loses its open status: {row[id_key]}")
        selected_ids[component] = sorted(chosen)
    return {
        "original_json_rows": row_count, "csv_exports": export_count,
        "prior_values_unchanged": True, "ri09_csv_json_agree": True,
        "dated_proposition_qualifications": 8, "open_question_dispositions": 8,
        "selected_indicator_guidance": 8, "unselected_ri09_fields_blank": True,
        "claim_and_source_references_agree": True, "selected_ids": selected_ids,
    }


def remove_edition_changes(before, after, new_version, name):
    marker = "## RI-09 working-edition record\n"
    require(after.count(marker) == 1, f"Missing or repeated RI-09 edition record: {name}")
    start = after.index(marker)
    end = after.index("\n---\n\n", start) + len("\n---\n\n")
    restored = after[:start] + after[end:]
    for key in ("Version", "Date", "Status", "Edition basis"):
        pattern = r"^\*\*" + key + r":\*\* .+$"
        old = re.search(pattern, before, re.M)
        if old:
            restored, count = re.subn(pattern, lambda match: old.group(0), restored, count=1, flags=re.M)
            require(count == 1, f"Missing edition metadata: {name} / {key}")
    for heading in re.findall(r"^## RI-\d+ working-edition record$", before, re.M):
        restored = restored.replace(heading + " (preserved history)", heading, 1)
    history_pattern = r"^\| " + re.escape(new_version) + r" \| 31 December 2026 \| RI-09:[^\n]+\n"
    restored, count = re.subn(history_pattern, "", restored, flags=re.M)
    old_version = re.search(r"^\*\*Version:\*\* ([\d.]+)", before, re.M)
    require(old_version, f"Missing previous edition metadata: {name}")
    previous_rows = re.findall(r"^\| " + re.escape(old_version.group(1)) + r" \|[^\n]+", before, re.M)
    # The edition helper appends to an existing unique version-history row;
    # chapters without that table retain their working-edition history blocks.
    require(count == int(len(previous_rows) == 1), f"Missing or repeated RI-09 history row: {name}")
    return restored


def verify_editions(plan, claims):
    require(plan["initiative"] == "RI-09" and plan["baseline_commit"] == BASE, "Integration plan has a different baseline")
    require([(row["stem"], row["old"], row["new"]) for row in plan["chapters"]] == CHAPTERS,
            "Chapter editions differ from the agreed integration scope")
    amendments = read(file_for("Editorial-Amendments"))["amendments"]
    amendment_ids = [row["amendment_id"] for row in amendments]
    require(amendments and len(amendment_ids) == len(set(amendment_ids)), "Missing or repeated editorial amendments")
    claim_ids = {row["claim_id"] for row in claims}
    allowed_baselines = {f"Project-OI-BOK-{stem}-v{old}.md" for stem, old, new in CHAPTERS}
    for amendment in amendments:
        require(amendment["baseline_filename"] in allowed_baselines, f"Amendment outside chapter scope: {amendment['amendment_id']}")
        require(set(amendment["claim_ids"]) and set(amendment["claim_ids"]) <= claim_ids,
                f"Unknown amendment claim: {amendment['amendment_id']}")
        require(set(CLAIM_RE.findall(amendment["replacement"])) <= set(amendment["claim_ids"]),
                f"Amendment text has undeclared qualified references: {amendment['amendment_id']}")
    chapter_records = []
    for stem, old, new in CHAPTERS:
        old_path = ROOT / f"content/knowledge/Project-OI-BOK-{stem}-v{old}.md"
        new_path = ROOT / f"content/knowledge/Project-OI-BOK-{stem}-v{new}.md"
        before, after = old_path.read_text(), new_path.read_text()
        restored = after
        applied = [row for row in amendments if row["baseline_filename"] == old_path.name]
        for amendment in applied:
            require(before.count(amendment["original"]) == 1 and after.count(amendment["replacement"]) == 1,
                    f"Declared exact amendment does not match the published chapter: {amendment['amendment_id']}")
            restored = restored.replace(amendment["replacement"], amendment["original"], 1)
        restored = remove_edition_changes(before, restored, new, new_path.name)
        require(restored == before, f"Chapter contains changes outside its declared amendments and edition record: {new_path.name}")
        proposition_section = re.search(
            r"^## \d+\. (?:Project OI Propositions|Integrated Higher-Order Proposition Architecture).*?(?=^## |\Z)",
            before, re.M | re.S,
        )
        require(proposition_section and proposition_section.group(0) in after,
                f"Permanent proposition section changed: {new_path.name}")
        chapter_records.append({
            "source": new_path.relative_to(ROOT).as_posix(),
            "prior_version": old, "version": new,
        })
    register_files = []
    for component, (title, old, new, machine_section) in REGISTER_MARKDOWN.items():
        old_path = ROOT / f"content/research/Project-OI-BOK-{component}-001-{title}-v{old}.md"
        new_path = ROOT / f"content/research/Project-OI-BOK-{component}-001-{title}-v{new}.md"
        before, after = old_path.read_text(), new_path.read_text()
        restored = remove_edition_changes(before, after, new, new_path.name)
        if machine_section:
            start, end = (restored.index(heading) for heading in machine_section)
            require(end > start, f"Invalid current machine-readable section: {new_path.name}")
            block = restored[start:end].replace(f"-v{new}.", f"-v{old}.")
            restored = restored[:start] + block + restored[end:]
        require(restored == before, f"Register text or historical study versions changed outside the edition record: {new_path.name}")
        register_files.append(new_path.name)
    build = read(file_for("Integration-Build-Record"))
    require(build["accepted_exact_amendments"] == amendment_ids, "Integration build and amendment ledger disagree")
    require(build["chapters"] == chapter_records, "Integration build and chapter editions disagree")
    require(build["registers"] == {
        "proposition_qualifications": len(plan["proposition_notes"]),
        "open_question_dispositions": len(plan["open_question_notes"]),
        "selected_indicator_guidance": len(plan["indicator_notes"]),
    }, "Integration build and register selection counts disagree")
    return {
        "chapters": [row["source"] for row in chapter_records],
        "exact_amendments": len(amendments),
        "all_other_body_text_and_permanent_propositions_preserved": True,
        "register_markdown": register_files,
        "historical_study_references_preserved": True,
        "integration_build_agrees": True,
    }


def verify_documents():
    templates = []
    expected_csv = {file_for(name + "-Template", True, "csv") for name in TEMPLATES}
    require(set(OUT.glob("*-Template-v0.1-2026-12-31.csv")) == expected_csv, "Unexpected blank template inventory")
    for path in sorted(expected_csv):
        with path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.reader(stream))
        data = read(path.with_suffix(".json"))
        require(len(rows) == 1 and len(rows[0]) == len(set(rows[0])), f"Template has observations or duplicate fields: {path.name}")
        require(rows[0] == list(data), f"Template CSV/JSON fields differ: {path.name}")
        require(all(value is None or value == [] for value in data.values()), f"Template has populated values: {path.name}")
        templates.append({"filename": path.name, "fields": len(data), "observation_rows": 0})
    pdfs = []
    for name in DOCUMENTS:
        path = file_for(name, True, "md")
        counterpart = ROOT / "content/research/ri09-review-2026-12-31" / path.name
        require(path.read_bytes() == counterpart.read_bytes(), f"Research page and downloadable document differ: {path.name}")
        pdfs.append(path.with_suffix(".pdf"))
    pdfs.append(file_for("Decision-Artefact-Template", True, "pdf"))
    require(set(OUT.glob("*.pdf")) == set(pdfs), "Unexpected research PDF inventory")
    for path in pdfs:
        data = path.read_bytes()
        require(data.startswith(b"%PDF-") and b"%%EOF" in data[-2048:], f"Invalid or incomplete PDF: {path.name}")
    return {"blank_templates": templates, "matched_research_documents": len(DOCUMENTS), "research_pdfs": len(pdfs)}


def verify_routes(expected):
    pages = read(ROOT / "website/extra-pages.json") + read(ROOT / "website/blog-posts.json")
    routes = {page["path"]: page for page in pages}
    require(len(pages) == len(routes), "Duplicate public routes")
    for page in pages:
        require(safe_member(page["source"]) and (ROOT / page["source"]).is_file(), f"Missing route source: {page['source']}")
    expected_pages = json.loads(expected["website/extra-pages.json"]) + json.loads(expected["website/blog-posts.json"])
    require(pages == expected_pages, "Current route metadata differs from the navigation generator")
    require(routes["/for-agents/"]["component_version"] == "0.4", "Wrong current agent guide")
    for route in ("/guide/", "/guide/read/", "/guide/companion/", "/guide/silvergum/"):
        require(routes[route]["component_version"] == "0.7.14", f"Wrong current Guide edition: {route}")
    study_routes = {path for path in routes if path.startswith("/research/ri-09/")}
    require(study_routes == {"/research/ri-09/"} | {
        f"/research/ri-09/{name}/" for name in
        ("review", "specification", "study-design", "protocol", "sources", "claims", "audit", "publication-record")
    }, "RI-09 research routes differ from the publication scope")
    return {
        "new_research_routes": len(study_routes), "registered_sources_exist": True,
        "unique_routes": True, "current_editions_match_generator": True,
        "guide_edition": "0.7.14", "agent_guide": "0.4",
    }


def verify_public_references(baseline, sources, claims):
    prior = {row["path"] for row in baseline["files"]}
    source_ids = {row["source_id"] for row in sources}
    claim_ids = {row["claim_id"] for row in claims}
    checked = []
    for folder in ("content", "downloads"):
        for path in sorted((ROOT / folder).rglob("*")):
            relative = path.relative_to(ROOT).as_posix()
            if not path.is_file() or relative in prior or path.suffix not in {".md", ".json", ".csv", ".pdf"}:
                continue
            if path.suffix == ".pdf":
                text = subprocess.run(
                    ["pdftotext", "-layout", str(path), "-"],
                    check=True, text=True, capture_output=True,
                ).stdout
            else:
                text = path.read_text(encoding="utf-8")
            require(not PRIVATE_RE.search(text), f"Private-input or scratch-path marker in new public material: {relative}")
            require(set(CLAIM_RE.findall(text)) <= claim_ids, f"Unknown RI-09 claim reference: {relative}")
            require(set(SOURCE_RE.findall(text)) <= source_ids, f"Unknown RI-09 source reference: {relative}")
            checked.append(relative)
    for path in OUT.iterdir():
        require(path.is_file() and path.name.startswith("OIBOK-RI09-") and path.suffix in {".md", ".json", ".csv", ".pdf", ".zip"},
                f"Unexpected research package material, including possible source full text: {path.name}")
    return {
        "new_public_text_and_pdf_files_checked": len(checked),
        "qualified_claim_and_source_identifiers_resolve": True,
        "known_private_input_and_scratch_path_markers_absent": True,
        "package_directory_contains_only_named_OIBOK_artefacts": True,
        "scope": "Identifier, filename and known-marker checks; not a substitute for editorial source-content review.",
    }


def verify_package():
    manifest_path = file_for("Package-Manifest")
    manifest = read(manifest_path)
    path = file_for("Review-Package", True, "zip")
    records = manifest["files"]
    names = [row["path"] for row in records]
    require(len(names) == len(set(names)), "Repeated package manifest path")
    require(all(safe_member(name) and len(PurePosixPath(name).parts) == 1 and name.startswith("OIBOK-RI09-") for name in names),
            "Unexpected package member path")
    require(file_for("Integrity-Checks").name in names, "Package omits the pre-packaging integrity record")
    disk_members = {p.name for p in OUT.iterdir() if p.is_file() and p not in {manifest_path, path}}
    require(set(names) == disk_members, "Package manifest does not cover the research directory")
    with zipfile.ZipFile(path) as archive:
        entries = archive.namelist()
        require(len(entries) == len(set(entries)), "Repeated ZIP member")
        require(set(entries) == set(names) | {"MANIFEST-SHA256.json"}, "ZIP inventory differs from its manifest")
        for record in records:
            data = archive.read(record["path"])
            require(data == (OUT / record["path"]).read_bytes(), f"ZIP/disk bytes differ: {record['path']}")
            require(len(data) == record["bytes"] and hashlib.sha256(data).hexdigest() == record["sha256"],
                    f"Package size or SHA-256 differs: {record['path']}")
        require(archive.read("MANIFEST-SHA256.json") == manifest_path.read_bytes(), "Embedded manifest bytes differ")
    integrity = read(file_for("Integrity-Checks"))
    require(integrity["status"] == "pass" and "package" not in integrity,
            "Integrity record must be the successful pre-packaging check")
    return {"entries": len(records) + 1, "sha256": sha(path), "all_member_bytes_and_hashes_agree": True}


def verify(package=False):
    baseline, expected, baseline_result = verify_baseline()
    sources, claims, evidence_result = verify_evidence()
    plan = read(file_for("Integration-Plan-Data"))
    result = {"initiative": "RI-09", "date": DATE, **baseline_result}
    result["evidence"] = evidence_result
    result["register_preservation"] = verify_registers(plan, claims)
    result["edition_preservation"] = verify_editions(plan, claims)
    result.update(verify_documents())
    result["routing"] = verify_routes(expected)
    result["public_material_checks"] = verify_public_references(baseline, sources, claims)
    if package:
        result["package"] = verify_package()
    result["status"] = "pass"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--write", action="store_true", help="Write the successful integrity record before packaging")
    modes.add_argument("--package", action="store_true", help="Check package bytes without rewriting any package member")
    args = parser.parse_args()
    result = verify(args.package)
    if args.write:
        file_for("Integrity-Checks").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
