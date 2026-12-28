# RI-04 initiation package 0.1

**Date:** 28 December 2026, Australia/Sydney.

**State:** Protocol preparation completed for internal review and later execution. The formal evidence search, screening, critical review, independent human methodological review, preregistration and field study have not been completed.

The publication baseline is [IntentEffect/OIBOK commit 2642622747ec5834ccf19371d1524fbf15b5f2ba](https://github.com/IntentEffect/OIBOK/commit/2642622747ec5834ccf19371d1524fbf15b5f2ba). All 21 selected baseline documents match its Git blobs and byte sizes; SHA-256 fingerprints are retained in the baseline manifest. Existing historical lead and OPEN records remain unchanged.

## Read first

- [OIBOK-RI04-Research-Protocol-v0.1-2026-12-28.md](OIBOK-RI04-Research-Protocol-v0.1-2026-12-28.md): scope, definitions, claim levels, eligibility, appraisal and later-study gates.
- [OIBOK-RI04-Evidence-Search-Plan-v0.1-2026-12-28.md](OIBOK-RI04-Evidence-Search-Plan-v0.1-2026-12-28.md): the exact 24 queries, provider, workload rules, known-item checks and citation generation.
- [OIBOK-RI04-Sources-and-Baseline-v0.1-2026-12-28.md](OIBOK-RI04-Sources-and-Baseline-v0.1-2026-12-28.md): 12 preparation sources, their access limits, baseline table and open-question map.

The combined [OIBOK-RI04-Protocol-and-Search-Plan-v0.1-2026-12-28.pdf](OIBOK-RI04-Protocol-and-Search-Plan-v0.1-2026-12-28.pdf) provides the protocol, search plan and source appendix in 25 pages. The Markdown files remain the editable reference. This archive includes the audit records and blank templates below. [FILE-MANIFEST-SHA256.json](FILE-MANIFEST-SHA256.json) records the byte size and SHA-256 fingerprint of every other file in the archive.

## Audit records

| File | Meaning |
| --- | --- |
| [OIBOK-RI04-Baseline-Manifest-v0.1-2026-12-28.json](OIBOK-RI04-Baseline-Manifest-v0.1-2026-12-28.json) | 21 source files verified against the pinned Git tree; unchanged historical leads and OPEN mappings. |
| [OIBOK-RI04-Preparation-Source-Register-v0.1-2026-12-28.json](OIBOK-RI04-Preparation-Source-Register-v0.1-2026-12-28.json) | 12 purposive M01–M05, P01–P05 and L01–L02 records. JSON and CSV have matching data; neither is the included review corpus. |
| [OIBOK-RI04-Preparation-Search-and-Access-Log-v0.1-2026-12-28.json](OIBOK-RI04-Preparation-Search-and-Access-Log-v0.1-2026-12-28.json) | Metadata-only preparation requests, locators, failure/access dispositions and honest timestamp limits. No raw third-party text. |
| [OIBOK-RI04-Search-Matrix-v0.1-2026-12-28.csv](OIBOK-RI04-Search-Matrix-v0.1-2026-12-28.csv) | 24 exact core queries, each planned on System1 with a cap of 20 distinct exposed URLs. |

The preparation log records 13 known-item query strings across 13 web-tool calls, plus access operations within those calls. These are preparation exposures; **formal core queries executed remain 0**. The log explains where complete unselected-result exposure or exact timestamps were not retained.

## Blank formal templates

Each CSV below has one header row and no data rows. Empty cells must remain unknown until supported; unknown is not zero, inapplicable or negative evidence. Arrays or multiple IDs can be encoded as JSON within a CSV cell. Date/time, version and source references must describe actual records.

| Template | One row represents |
| --- | --- |
| [OIBOK-RI04-Search-Execution-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Search-Execution-Template-v0.1-2026-12-28.csv) | A logged operation or exposed query-URL occurrence. Preserve batch attribution, cap dispositions, unavailable searches and actual provider. |
| [OIBOK-RI04-Screening-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Screening-Template-v0.1-2026-12-28.csv) | An original report/stage judgement, with source role, access, unit boundary and any later adjudication recorded separately. |
| [OIBOK-RI04-Study-Extraction-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Study-Extraction-Template-v0.1-2026-12-28.csv) | A specified analysis/outcome and its linked study/sample. Keep unit levels, timing, source overlap, comparisons, distribution and burden explicit. |
| [OIBOK-RI04-Appraisal-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Appraisal-Template-v0.1-2026-12-28.csv) | A claim-specific domain judgement and inspected support. Use reasoned domain judgements, not a pooled numerical quality score. |
| [OIBOK-RI04-Amendment-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Amendment-Template-v0.1-2026-12-28.csv) | A dated rule change identifying prior exposure, affected records, coverage and required action. |
| [OIBOK-RI04-Citation-Queue-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Citation-Queue-Template-v0.1-2026-12-28.csv) | A linked candidate or unresolved citation-list item, including direction, provider, generation, fallback and unprocessed queue. |
| [OIBOK-RI04-Claim-Ledger-Template-v0.1-2026-12-28.csv](OIBOK-RI04-Claim-Ledger-Template-v0.1-2026-12-28.csv) | A bounded descriptive, associational, predictive, causal or normative claim, its evidence, permitted inference and remaining limits. |

[OIBOK-RI04-Performance-Card-Template-v0.1-2026-12-28.json](OIBOK-RI04-Performance-Card-Template-v0.1-2026-12-28.json) contains null fields only. It defines no performance score, threshold, participant case or result. Populate a later candidate card only for a named use, population, criterion, unit, horizon and independence argument.

## Field conventions

- Keep record, report version, study, sample, analysis and outcome identifiers distinct. The same DOI, companion report or reused sample is not independent corroboration.
- Record the unit receiving a change, respondent, outcome referent, observation, analysis and inference separately. Episode or patient counts cannot stand for independent organisations.
- Preserve event, collection, record-creation and assessor-knowledge times; note information unavailable at prediction or commitment.
- Use capability/criterion overlap states **absent on inspected evidence**, **present**, or **unresolved**. Shared outcome content prevents an independent-validity or added-prediction claim unless the result can be reconstructed without it.
- Access states follow the protocol: full text inspected; specified sections inspected; abstract only; metadata only; inaccessible; awaiting translation. The preparation register additionally retains the exact detailed access labels supplied by each preparatory record.
- Keep not applicable, no opportunity, not yet observable, unavailable, not recorded and unable to adjudicate states distinguishable. Record conflicting evidence and differences in detection.
- Domain appraisal can record adequate for the stated claim, concern, insufficient information, or not applicable, with a reason and inspected location. Reviewer type must distinguish AI-assisted work from completed independent human review.
- Preserve original assessor judgements before adjudication; measure collection/implementation burden, harms, affected groups and displaced costs as part of the outcome interpretation.

## Execution rules

The core is 24 exact System1 queries, up to 20 distinct exposed URLs per query: a maximum of 480 retained query-URL events before cross-query deduplication. No core publisher-domain or recency filter is specified. Retain exposed out-of-cap records in the deferred queue; do not invent query-specific counts from an unattributed batch.

All 12 known preparation sources enter ordinary screening. One backward/forward generation begins from M01, M02, P01, P02, P03, P04 and L02. At 200 new linked candidates, preserve the full unprocessed queue and complete the defined generation or adopt a dated amendment. This is a workload checkpoint, not permission to select only convenient findings. Additional providers/databases or a second generation require explicit amendments and actual access.

**Current formal counts:** 0 core queries executed; 0 main-review inclusions; 0 completed full RI-04 appraisals; 0 newly collected OIBOK field observations. The study design is not preregistered. No independent human review, organisation recruitment or empirical validation is implied.

## Package checks

[OIBOK-RI04-Package-Validation-v0.1-2026-12-28.json](OIBOK-RI04-Package-Validation-v0.1-2026-12-28.json) records assembly checks. It does not certify the methodological adequacy of the future review or the validity of OIBOK. PDF layout and content checks are recorded in the same validation file. The archive contents were also checked against the file-hash manifest during assembly.
