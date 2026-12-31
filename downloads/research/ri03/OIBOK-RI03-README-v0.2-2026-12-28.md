# OIBOK RI-03 working publication package

**Version:** 0.2  
**Date:** 28 December 2026, Australia/Sydney  
**Prepared for:** Clayton Read and OIBOK  
**Status:** Published bounded review; candidate measurement and study proposals. AI-assisted and internally checked. Independent human peer review and field validation remain open.

**Publication edition:** Version 0.2 changes publication status and integration presentation from the [preparation edition 0.1](https://oibok.org/downloads/research/ri03/preparation/0-1/OIBOK-RI03-Review-Package-v0.1-2026-12-28.zip). It introduces no new studies, field results or validation claims. The [publication and editorial decision record](https://oibok.org/research/ri03-publication-record/) identifies the accepted working-edition changes and release verification.

## Start here

1. **Evidence Review**, available as PDF and editable Markdown, reports the findings, their limits and the six research-question answers.
2. **Decision Effectiveness Specification** defines five local candidate criteria, including references, denominators, timing, assessor knowledge, uncertainty and independence rules.
3. **Proposed Study Design** supplies the staged evaluation pathway and comparator ladder.
4. **Integration Decisions** records nine accepted editorial changes against the pinned OIBOK baseline, with wording and seven open-question dispositions. Their acceptance does not close empirical questions.

The principal conclusion is that particular practices merit testing, while the additional predictive value and causal contribution of OIBOK remain unestablished by this review. The next empirical step is a bounded comparison of selected O2/O3 observations with suitable alternatives and independently defined criteria.

## Reading the audit files

| File family | Contents |
| --- | --- |
| Evidence Register, JSON and CSV | Reconciled report/source records with original identifiers, dispositions and access. |
| Screening Log, JSON and CSV | Original screening records; cross-lane aliases remain traceable. |
| Study Extraction, JSON | 52 claim-specific appraisals, including conceptual and access-limited records. |
| Search Execution, JSON | Core discovery, retrieval and verification events, exposures and not-executed entries. |
| Core Search Execution, CSV | 20 executed exact queries and 20 planned second-engine queries explicitly not executed. |
| Citation Tracking, JSON | Six fixed seeds, accessible ordered references and bounded exact-title fallback results. |
| Access and Deferred Register, CSV | Restricted or unresolved access/version records and ancillary leads outside the completed fixed discovery set. |
| Sample Lineage, CSV | Study/report/sample distinctions, units and overlap qualifications. |
| Source Access Log, JSON | Queries and source locators, with raw-event fingerprints. No source body text is distributed. |
| Amendment Log and Form Calibration, JSON | Execution choices, chronology correction and pre-extraction calibration. |
| Explicit Record Reconciliation and Metadata Normalisation, JSON | Verified aliases, title corrections and original-value fingerprints. |
| Review Counts, JSON | Machine-computed counts with units distinguished. |
| Quality Check and Publication Validation, JSON | Historical preparation checks and current publication-document checks, respectively; their scopes are explicit. |

There were **206 exposed core URL occurrences**, reconciled to **185 distinct core records**. The full register contains **393 report/source records**, including ancillary leads and verification returns. **38 records are marked included and 52 have structured appraisals**. None of these is a count of independent empirical samples. The review did not estimate a pooled effect.

All fixed core query exposures and retained first-generation citation candidates have dispositions. The 44 deferred supplementary leads come from ancillary retrieval or verification returns; they were not silently substituted for completed core screening. Unavailable reports are retained without being treated as negative evidence.

## Protocol baseline and execution amendments

The `protocol-baseline` directory contains the original protocol, search plan, search matrix, baseline manifest and preparation records. These are historical initiation documents; wording that the main review remains to be completed describes their original phase, not the status of this package.

The review ran all 20 exact core queries on system1. The planned system2 runs were not executed because of a session operational constraint, recorded as AM01 before searching. AM02 fixed the bounded first-generation citation procedure. The amendment log also preserves a correction to an initially mis-entered manual timestamp, using the observed file-write timestamp; no eligibility or search rule was changed by that correction.

No exhaustive database coverage, public preregistration, independent human screening, participant recruitment or field validation is claimed.

## Publication boundary

The publication baseline is OIBOK commit `89ecb73be8f1dfd651ea32756aa76609da2b88d9`. The [publication record](https://oibok.org/research/ri03-publication-record/) identifies the accepted integration, resulting editions and release verification. The package preserves the distinction between literature findings, the review's interpretation, normative commitments and proposed research.

This edition publishes working research with candidate criteria. It does not increase existing evidence grades or close empirical open questions. Earlier research releases and practice editions remain available.

## Preparation history

The unchanged [preparation package 0.1](https://oibok.org/downloads/research/ri03/preparation/0-1/OIBOK-RI03-Review-Package-v0.1-2026-12-28.zip) remains a separate historical download. Its manifest and README are retained in `historical-preparation` for provenance; those entries describe the earlier preparation phase and are not claims about the current release.

All executed evidence and search records retain their original **v0.1** filenames and exact bytes. This package's **v0.2** labels apply to the four narrative publication documents, this README and the publication validation record. The earlier v0.1 Quality Check remains a historical preparation check.

## Provenance and reuse

The archive contains the complete written deliverables, metadata, source links and bounded original summaries. It excludes downloaded source texts, raw search-response bodies and copyrighted instrument items. Raw-event hashes allow the metadata audit to be matched to the retained working records; those working records are not included in this distributable archive.

The source guide is selective, while the register provides the complete retained record set. A report's inclusion or appraisal does not mean every claim in it is accepted. Use its claim-specific interpretation, access class and sample lineage.

`MANIFEST.json` lists every packaged file and its SHA-256 fingerprint. The manifest excludes itself and the ZIP container. PDFs and editable Markdown convey the same substantive documents; PDF covers, contents and running furniture add navigation.
