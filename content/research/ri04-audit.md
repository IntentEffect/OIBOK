# RI-04: executed audit and unresolved evidence

**Published with working edition 0.2 on 28 December 2026. Original executed audit preserved unchanged.**

The audit makes the search coverage, source access, report relationships and unresolved work inspectable. Read it alongside the [critical review](/research/ri-04/review/) and [publication record](/research/ri-04/publication-record/). A technically consistent audit does not establish scientific validity, source independence or exhaustive retrieval.

## Counts and their meaning

| Quantity | Recorded count | Interpretation |
| --- | --- | --- |
| Fixed core queries | 24 | Exact predefined queries on the available System1 discovery engine. |
| Core query-URL occurrences | 257 | Exposures across four lanes, not unique reports. |
| All search-route URL occurrences | 850 | Includes ancillary retrieval; opened-document exposures are separate. |
| Claim-specific source records | 54 | Includes methodological, related and access-limited reports; not an independent-study denominator. |
| Citation occurrences | 863 | 818 bibliographic occurrences and 45 incomplete author-year mentions. |
| Bibliographic occurrences title-screened | 658 | Title-level dispositions do not imply completed full-text appraisal. |
| Exposed forward records deferred under A01 | 160 | Retained separately from provider-advertised but unenumerated totals. |
| Unresolved occurrence/access rows | 770 | Includes repeated discovery and cross-lane links; not 770 unique studies. |

The independent-study/sample count remains unknown. Follow-ups, reused samples, secondary syntheses and possible population overlap are documented without manufacturing an independent replication count.

## Inspect the records

| Record | Downloads |
| --- | --- |
| Audit summary and validation | [Summary JSON](/downloads/research/ri04/audit/audit-summary.json), [validation JSON](/downloads/research/ri04/audit/audit-validation.json), [data dictionary](/downloads/research/ri04/audit/data-dictionary.json) |
| Fixed queries and full execution | [Fixed-query checks](/downloads/research/ri04/audit/fixed-query-checks.csv), [execution CSV](/downloads/research/ri04/audit/search-execution.csv), [execution JSON](/downloads/research/ri04/audit/search-execution.json) |
| Screening | [CSV](/downloads/research/ri04/audit/screening-occurrences.csv), [JSON](/downloads/research/ri04/audit/screening-occurrences.json) |
| Source appraisals | [CSV](/downloads/research/ri04/audit/appraisal-records.csv), [JSON](/downloads/research/ri04/audit/appraisal-records.json) |
| Citation occurrences and coverage | [Occurrences](/downloads/research/ri04/audit/citation-occurrences.csv), [provider coverage](/downloads/research/ri04/audit/citation-provider-coverage.csv), [seed counts](/downloads/research/ri04/audit/citation-seed-counts.csv) |
| Report and sample relationships | [Report groups](/downloads/research/ri04/audit/report-groups.csv), [sample dependencies](/downloads/research/ri04/audit/sample-dependencies.csv), [related reports](/downloads/research/ri04/audit/related-report-candidates.csv) |
| Outstanding evidence | [Unresolved queue CSV](/downloads/research/ri04/audit/unresolved-queue.csv), [JSON](/downloads/research/ri04/audit/unresolved-queue.json) |
| Amendments and corrections | [A01](/downloads/research/ri04/audit/amendments.json), [issue/correction audit](/downloads/research/ri04/audit/issue-correction-audit.csv), [notice checks](/downloads/research/ri04/audit/notice-checks.csv) |
| Claim and source identities | [Current claim ledger](/downloads/research/ri04/OIBOK-RI04-Claim-Ledger-v0.2-2026-12-28.json), [original source-ID integrity](/downloads/research/ri04/audit/source-id-integrity.json), [source reference index](/downloads/research/ri04/audit/source-reference-index.json) |
| Reproduction and fingerprints | [Audit README](/downloads/research/ri04/audit/README.md), [reproduction script](/downloads/research/ri04/audit/aggregate_audit.py), [audit manifest](/downloads/research/ri04/audit/MANIFEST-SHA256.json) |

## Qualifications carried forward

The original technical validation passed with zero errors and one warning: some appraisal tool references are not indexed in the exported exposure metadata. This is a provenance-coverage warning, not a finding that the references were fabricated.

The record also discloses one second of overlap between a predefined known-item check and the final fixed query in another lane. Each lane completed its own core queries before ancillary work. The query wording and eligibility rules were unchanged. A direct-lane raw-response logging failure was followed by an immediate retry; the unavailable original raw response remains a limitation. The methods lane records an initially incorrect DOI lookup and an unrelated correction hit without deleting the original events.

A01 retains the first 20 actually exposed distinct forward records per seed in provider order, with additional exposed items deferred. Provider totals that were not enumerated remain separate. Exact-title fallback searches are retrieval aids, not citation censuses. Backward entries actually exposed from the prescribed seeds were title-screened; no second generation was performed.

The frozen initiation inputs and the source-ID validation snapshots retain their original version 0.1 language. Publication edition 0.2 adds a separate publication validation record rather than rewriting this historical audit. Access-limited, uninspected, pending-translation and out-of-cap records remain distinct from excluded or negative evidence. No independent human dual screening is claimed.

## Reproduce the audit

Download and extract the [complete publication package](/downloads/research/ri04/OIBOK-RI04-Review-Package-v0.2-2026-12-28.zip). From its `audit` directory, write the reconstruction to a separate directory:

```sh
python aggregate_audit.py --inputs inputs --baseline frozen_inputs --output ../audit-rerun --require-complete
```

The original input hashes and immutable audit remain available for comparison. The distributed material is bibliographic metadata, original concise appraisals and structured audit records; full third-party papers and protected questionnaire items are not included.
