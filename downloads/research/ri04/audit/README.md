# RI-04 metadata audit package

Generated: 2026-12-28T09:28:13.408290+00:00. Availability cutoff: 28 December 2026, Australia/Sydney.

This package contains review metadata and the frozen protocol inputs. It contains no raw third-party papers, source response bodies or proprietary questionnaire items. Signed URL query credentials are removed from exported metadata; original source-input digests preserve the audit trail.

## Counts and interpretation

- Fixed core: 24 of24 exact queries; 257 exposed query-URL occurrences.
- All search routes: 850 search-result URL occurrences. Opened-document exposures are separate and have different lane coverage.
- Citation discovery: 863 occurrences, comprising 818 bibliographic occurrences and 45 incomplete author-year mentions. Of the bibliographic occurrences, 658 were title-screened and 160 exposed entries remain deferred under A01.
- Appraisal: 54 source records in 54 conservative bibliographic groups. These are not independent-study counts.
- Unresolved queue: 770 occurrence/access rows; duplicate sources and cross-lane appraisal links remain visible.

Read `audit-validation.json` before using the exports. Technical validation status: **pass**, with 0 errors and 1 warnings. Coverage and methodological limitations remain even when technical checks pass.

## Files

Each principal register has JSON and CSV versions. JSON retains original lane metadata and provenance. CSV keeps structured nested values in JSON cells. `screening-occurrences` merges repeated representations of the same citation ID without deleting appearances across queries/providers. `report-occurrence-links` identifies exact DOI, title, URL or explicit lane matches. It does not adjudicate scientific eligibility. `sample-dependencies` preserves confirmed follow-ups and unresolved overlap; no independent-study denominator is manufactured.

`cross-lane-retrieval-duplicates` maps repeated discovery across lanes. `issue-correction-audit` retains execution corrections, access failures recorded in event metadata and the one-second global sequencing overlap. `source-id-integrity` checks narrative and Claim Ledger source IDs against all 54 appraisal records. `source-reference-index` checks tool references against exported exposure metadata; an unindexed open-document reference is explicitly flagged without assuming fabrication. `notice-checks` preserves the scope and provenance of targeted correction/retraction/replication searches.

`inputs/` contains the metadata used for this run. `frozen_inputs/` preserves the initiation protocol, search plan, matrix, baseline and preparation records, including their historical planned-status wording. `review_inputs/` contains the three narrative Markdown files and the Claim Ledger JSON used for source-ID validation. `amendments.json` records A01. `input-manifest.json` records original and packaged hashes. `MANIFEST-SHA256.json` fingerprints this package.

## Reproduce

From an original workspace:

```sh
python work/ri04_review/aggregate_audit.py --require-complete
```

From this standalone metadata package, write to a separate destination:

```sh
python aggregate_audit.py --inputs inputs --baseline frozen_inputs --output ../audit-rerun --require-complete
```

The script does not modify lane inputs. A synthetic credential-redaction/CSV-safety check is available through `--self-test`. Rerun after any lane metadata change. Input hashes are checked for concurrent edits during each run.

## Limits

All screening and this audit are AI-assisted. No independent human dual screening has occurred. The bounded search, provider lists and report appraisals do not establish exhaustiveness or saturation. Pending access and identity cases are not negative evidence. Claims remain limited to the sections actually inspected in the source appraisal records. Advertised citation totals, retrieval occurrences, bibliographic report groups and independent samples are different quantities.
