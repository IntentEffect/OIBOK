# OIBOK RI-04 working publication package

**Version 0.2. Published 28 December 2026, Australia/Sydney.**

Start with the Critical Review, then the Performance Specification, Study and Integration Plan, and Publication Record. Each is supplied as editable Markdown and PDF. The public entry point is https://oibok.org/research/ri-04/.

## What this edition changes

Publication 0.2 updates preparation-stage publication language and records the accepted OIBOK integration. It preserves the evidence findings, search counts and substantive claim boundaries from review 0.1. The original audit and protocol files are unchanged. Earlier review and initiation archives remain in `preparation/0-1`.

Working Chapters 4 and 7 are 0.5, Chapter 10 is 0.7, PROP and TRACE are 0.5, OPEN is 0.6 and DIAG is 0.4. Guide, Working Companion and Silvergum are draft 0.7.9; Outcome and Learning Record is 0.3. The Publication Record gives the exact scope. These working updates preserve research release 1.0, Toolkit 0.1, proposition source rows, fictional observations and pending case checks.

## Contents

| File or directory | Purpose |
| --- | --- |
| `OIBOK-RI04-Critical-Review-v0.2-2026-12-28.md` / `.pdf` | Bounded findings, contrary evidence and interpretation limits. |
| `OIBOK-RI04-Performance-Specification-v0.2-2026-12-28.md` / `.pdf` | Four proposed domains and independent criterion requirements. |
| `OIBOK-RI04-Study-and-Integration-Plan-v0.2-2026-12-28.md` / `.pdf` | Proposed empirical pathway and accepted editorial integration. |
| `OIBOK-RI04-Publication-Record-v0.2-2026-12-28.md` / `.pdf` | Changes, component versions, historical preservation and remaining work. |
| `OIBOK-RI04-Claim-Ledger-v0.2-2026-12-28.json` / `.csv` | Twelve local review claims with source records and limits. The original 0.1 ledger is also retained. |
| `OIBOK-RI04-Performance-Card-Template-v0.2-2026-12-28.json` | Blank candidate record. Null means unspecified, not an observed zero. Original 0.1 is retained. |
| `audit/` | Unchanged executed search, screening, appraisal, access, citation, lineage and A01 records. |
| `protocol-baseline/` | Original initiation records and original package manifest. |
| `preparation/0-1/` | Byte-identical original review and initiation ZIPs. |
| `OIBOK-RI04-Publication-Validation-v0.2-2026-12-28.json` | Publication consistency and preservation checks, distinct from scientific validation. |
| `MANIFEST-SHA256.json` | File sizes and SHA-256 digests, excluding itself and the enclosing publication ZIP. |

## Evidence and status

The audit records 24 fixed core queries, 257 core query-URL occurrences, 54 claim-specific source records and 863 citation occurrences. Of 818 bibliographic occurrences, 658 were title-screened and 160 exposed forward entries are deferred under A01; 45 incomplete author-year mentions remain separate. The unresolved queue contains 770 occurrence/access rows, including repeated discovery. None of these is an independent-study count.

This is an AI-assisted bounded review and published candidate specification. It is not an exhaustive database review, independently human-screened synthesis, validated score or completed field study. No participating organisation, participant recruitment, measured OIBOK effect or human approval is introduced. Access, method, version and sample-dependence limits remain visible in the original audit.

The technical audit passed with zero errors and one tool-reference coverage warning. Its sequencing overlap, retrieval retry and bounded citation coverage are retained. Publication consistency checks do not remove these limitations or establish measurement validity.

## Reproduce the original audit

From `audit/`, use a separate output directory:

```sh
python aggregate_audit.py --inputs inputs --baseline frozen_inputs --output ../audit-rerun --require-complete
```

Read `audit/README.md`, `audit/audit-validation.json` and the publication validation record before interpreting the result. The archive contains metadata and concise original appraisals, not full third-party papers, proprietary item banks or signed retrieval credentials.
