# OIBOK RI-02 baseline reconciliation audit

**Audit record version:** 0.1  
**Publication edition:** 0.2  
**Publication status:** Published working research edition, 28 December 2026.  
**Provenance:** This historical audit describes the pinned baseline inspected during the v0.1 review. The audit findings and fingerprint manifest are unchanged. It does not describe the state of the repository after subsequent publication changes.  
**Date:** 28 December 2026  
**Historical audit status:** Working research audit for RI-02 phases A-C. No OIBOK source, release archive or website was modified by this audit. Inventory consistency does not establish a valid measurement instrument.

## 1. Determination and scope

The current source inventory contains **205 distinct quality-dimension IDs**, comprising **197 dimensions in Chapters 2-9 plus eight explicitly labelled Sense synthesis dimensions in Chapter 1**. The total of 197 is valid for the earlier inventory, but several current Markdown summaries retained that earlier value after the eight dimensions entered the machine-readable release. There is no evidence here of 205 validated independent traits, and the 16 integrated quality families in Chapter 10 are a different level of consolidation.

The protocol declares baseline commit `496a9047466bd66bb144ff8f4a3cc351bc8220c2`. This child audit inspected the local `oibok_publish` snapshot and fingerprints; it did not independently prove a git checkout. It read all 29 CSV inventories in the complete release ZIP, compared 28 corresponding CSV/JSON arrays, checked relevant Markdown and source ownership, and inspected dependent DIAG, TRACE, OPEN, Chapter 10, INDEX and release records. It did not re-evaluate all 437 failure descriptions or verify the empirical literature behind every criterion.

The companion `OIBOK-RI02-Baseline-Manifest-2026-12-28.json` records paths, SHA-256 fingerprints, fields, counts, IDs, chapter/family matrices, comparison results and exact correction proposals. All paths below are relative to `/workspace/scratch/8c0544e26449/oibok_publish`; archive member paths are explicitly identified.

## 2. Actual inventory

| Source chapter | Failure modes | Quality dimensions | Indicator groups | Semantic indicators |
| --- | ---: | ---: | ---: | ---: |
| OI-BOK-001 | 15 | 8 | 6 | 26 |
| OI-BOK-002 | 18 | 12 | 6 | 20 |
| OI-BOK-003 | 21 | 14 | 8 | 27 |
| OI-BOK-004 | 38 | 18 | 11 | 37 |
| OI-BOK-005 | 47 | 25 | 12 | 34 |
| OI-BOK-006 | 67 | 30 | 14 | 16 |
| OI-BOK-007 | 66 | 30 | 12 | 29 |
| OI-BOK-008 | 85 | 33 | 14 | 29 |
| OI-BOK-009 | 80 | 35 | 14 | 35 |
| **Total** | **437** | **205** | **97** | **253** |

The DIAG quality CSV and JSON agree on every field. There are **167 exact quality labels**; **25 repeated labels cover 63 records**. The earlier 197-row inventory had 160 exact labels and 62 records participating in repeated labels. Seven Sense labels are new; Sense Timeliness adds a fourth scoped Timeliness record. Repeated wording is a naming collision, not evidence that the underlying dimensions are identical.

The source inventory and Chapter 10 must not be naively added. INDEX's chapter register records 205 source dimensions across Chapters 1-9 and 16 integrated families for Chapter 10. A row sum of 221 mixes unlike objects. It is not an alternative count of source dimensions.

### 2.1 Eight existing Sense dimensions

These definitions are already present in Chapter 1 v0.3 §11A and the DIAG quality CSV/JSON. Their classification states that they were introduced in v0.2 and retained in v0.3 as Project OI synthesis, not a validated scale. They require no new IDs.

| Stable ID | Existing name | Family |
| --- | --- | --- |
| OI-QUAL-SEN-001 | Materiality Discrimination | Q01 |
| OI-QUAL-SEN-002 | Channel Coverage and Diversity | Q04 |
| OI-QUAL-SEN-003 | Timeliness | Q03 |
| OI-QUAL-SEN-004 | Provenance and Attribution | Q02 |
| OI-QUAL-SEN-005 | Routing Clarity | Q07 |
| OI-QUAL-SEN-006 | Attention Capacity and Saturation Control | Q04 |
| OI-QUAL-SEN-007 | Contestability of Suppression or Dismissal | Q13 |
| OI-QUAL-SEN-008 | Follow-Through Into Contextualisation | Q08 |

### 2.2 Exact corrected family totals

| Family | Source dimensions | Sense contribution |
| --- | ---: | ---: |
| Q01 | 16 | 1 |
| Q02 | 18 | 1 |
| Q03 | 9 | 1 |
| Q04 | 15 | 2 |
| Q05 | 14 | 0 |
| Q06 | 4 | 0 |
| Q07 | 10 | 1 |
| Q08 | 17 | 1 |
| Q09 | 34 | 0 |
| Q10 | 17 | 0 |
| Q11 | 13 | 0 |
| Q12 | 17 | 0 |
| Q13 | 8 | 1 |
| Q14 | 5 | 0 |
| Q15 | 4 | 0 |
| Q16 | 4 | 0 |

The family matrix agrees with the CSV for Chapters 2-9. Only its Sense and total rows retained the old inventory. Seven cells in DIAG §10.1 also contain an appended chapter code in a numeric count column; the intended current integers are already recoverable from the data.

## 3. Machine-readable reconciliation

All 29 CSV files have nonempty, unique values in their documented first identifying field. “Term” and file names are identifying fields in some inventories, not newly assigned permanent proposition IDs. The full manifest gives every field and hash.

| Inventory | Actual rows |
| --- | ---: |
| CORR-001-Correction-Status-v0.1.csv | 21 |
| CORR-002-AI-Evidence-Lifecycle-Register-v0.1.csv | 18 |
| CORR-002-Bibliographic-Verification-Register-v0.1.csv | 338 |
| CORR-002-Correction-Status-v0.2.csv | 21 |
| DIAG-001-Failure-Mode-Register-v0.2.csv | 437 |
| DIAG-001-Indicator-Group-Register-v0.2.csv | 97 |
| DIAG-001-Indicator-Register-v0.2.csv | 253 |
| DIAG-001-Quality-Dimension-Register-v0.2.csv | 205 |
| GLO-001-Term-Tier-Register-v0.2.csv | 432 |
| INDEX-001-Artefact-Register-v0.2.csv | 35 |
| INDEX-001-Chapter-Register-v0.2.csv | 10 |
| INDEX-001-Source-Occurrence-Crosswalk-v0.2.csv | 338 |
| INDEX-001-Unique-Source-Manifest-v0.2.csv | 290 |
| OPEN-001-Integrated-Open-Question-Register-v0.2.csv | 28 |
| OPEN-001-Source-Open-Item-Register-v0.2.csv | 173 |
| PROP-001-Proposition-Register-v0.2.csv | 182 |
| RELEASE-001-Claims-and-Limitations-Register-v1.0.csv | 30 |
| RELEASE-001-Correction-Closure-Register-v1.0.csv | 21 |
| RELEASE-001-Release-Manifest-v1.0.csv | 57 |
| RELEASE-001-Review-Finding-Closure-Register-v1.0.csv | 44 |
| REVIEW-001-Correction-Plan-v0.1.csv | 21 |
| REVIEW-001-Finding-Register-v0.1.csv | 44 |
| TRACE-001-Chapter-Trace-Register-v0.2.csv | 9 |
| TRACE-001-Construct-Trace-Register-v0.2.csv | 47 |
| TRACE-001-Integrated-Stage-Register-v0.2.csv | 11 |
| TRACE-001-Process-Stage-Register-v0.2.csv | 103 |
| TRACE-001-Proposition-Trace-Matrix-v0.2.csv | 182 |
| TRACE-001-Transition-Register-v0.2.csv | 14 |
| VALIDATION-001-Test-Register-v1.0.csv | 37 |

The 28 available corresponding CSV/JSON arrays agree after numeric scalars are represented consistently as strings. CORR-001's earlier correction-status CSV is a separate historical record and has no paired JSON array in this archive. This comparison checks content consistency, not the truth or validity of each statement.

Further checks found:

- All 253 semantic indicators reference existing indicator groups; all 97 declared group counts equal their actual indicator rows. Every indicator expressly rejects standalone proof.
- Evidence-role counts are DCE 14, PCE 105, TCE 23, ENC 27, GVE 25, OCE 9, RSE 28 and LAE 22. These unequal inventory sizes are not weights or estimates of relative construct importance.
- All 182 proposition IDs and proposition statements agree between PROP and TRACE.
- The 32 matching local source/download copies are byte-identical to their archived counterparts. All 35 INDEX artefact fingerprints and all 57 release-manifest member fingerprints match the complete archive.
- TRACE's chapter CSV/JSON already record Sense as eight and total source qualities as 205. INDEX and the release consistency check `OI-VAL-018` already support that count.
- DIAG Appendix B contains only **197** quality rows. The eight absent IDs are precisely `OI-QUAL-SEN-001` through `OI-QUAL-SEN-008`; no other source quality ID is missing or added in that appendix.

A fingerprint match establishes reproduction of the release, including any stale prose it contains. It does not show that every linked summary was correctly regenerated.

## 4. Proposed corrections, with historical preservation

These are proposals for later working editions or explicit disposition notes. They are **not edits to protected research 1.0 files**. A future release must retain original archives and record its derivation. Detailed machine-readable instructions are under `proposed_corrections` in the companion manifest.

### RI02-BC01  -  10 opening and 11 opening

**Source:** `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`. **Finding:** Confirmed current-summary mismatch.

The nine source chapters now contribute 205 quality dimensions: 197 from Chapters 2-9 and eight explicitly labelled Project OI Sense synthesis dimensions introduced in Chapter 1 v0.2 and retained in v0.3. They use 167 exact labels; 25 repeated labels occur across 63 source dimensions. These counts describe an inventory, not validated independent traits.

Retain 197/160/62 only when explicitly labelled as the earlier pre-Sense inventory.

### RI02-BC02  -  10.1 Higher-Order Quality Families

**Source:** `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`. **Finding:** Confirmed malformed numeric cells.

Regenerate the 16-row table from quality CSV; count cells must contain integers only. Remove appended OI-BOK-001 from seven numeric cells; the chapter-membership column retains it. Counts and memberships are supplied in this manifest.

### RI02-BC03  -  10.2 Quality Family Matrix

**Source:** `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`. **Finding:** Confirmed stale Sense and total rows.

Replace Sense row with Q01..Q16 counts [1,1,1,2,0,0,1,1,0,0,0,0,1,0,0,0], total 8. Replace total row with [16,18,9,15,14,4,10,17,34,17,13,17,8,5,4,4], total 205. Retain all other chapter rows; they match the CSV.

### RI02-BC04  -  10.3 and 18 Layer 4

**Source:** `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`. **Finding:** Confirmed stale current counts.

Replace current-inventory 197 with 205. Preserve the warning that these dimensions are not independent validated traits and the no-standalone-proof rule.

### RI02-BC05  -  Appendix B / OI-BOK-001

**Source:** `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`. **Finding:** Confirmed omitted eight rows.

Replace the no-explicit-section statement with a transparent synthesis-status note; insert the eight existing quality CSV records OI-QUAL-SEN-001..008, exact names, families and definitions. No new quality ID or new dimension is created.

### RI02-BC06  -  11 / OI-QDC-024; accompanying quality CSV and DIAG complete JSON

**Source:** `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`. **Finding:** Confirmed collision metadata omission.

In a new working edition of the collision table, Timeliness has count 4, chapters OI-BOK-001/004/006/007 and IDs OI-QUAL-SEN-003, OI-QUAL-DEC-008, OI-QUAL-EXE-010, OI-QUAL-EVL-022. In new working CSV/JSON set OI-QUAL-SEN-003.exact_name_collision_id to existing OI-QDC-024. Preserve the four scoped meanings; do not merge or renumber.

### RI02-BC07  -  Header; 4 Chapter Trace; 13.3 Known Source Gaps

**Source:** `content/research/Project-OI-BOK-TRACE-001-Cross-Chapter-Traceability-Matrix-v0.2.md`. **Finding:** Confirmed stale prose versus current CSV/JSON.

Header total becomes 205; Chapter 1 table and bullet quality count become 8. Replace current zero/no-section wording with the original v0.1 gap and its labelled v0.2/v0.3 synthesis disposition, retaining empirical adequacy as open. TRACE chapter CSV/JSON counts need no change.

### RI02-BC08  -  7 / OI-OPEN-IQ-012; 8 / OI-BOK-001; 12 / Sense quality

**Source:** `content/research/Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.3.md`. **Finding:** Current disposition absent from Markdown summary; historical question is valid provenance.

Keep original question verbatim and label it historical. Add: Eight explicitly labelled Sense quality dimensions were introduced in Chapter 1 v0.2 and retained in v0.3. The source-section gap has a working synthesis disposition; content adequacy, interpretability, feasibility, reliability and validity remain open. Current research question: Do these eight candidate dimensions adequately represent Sense in the bounded contexts and uses under study, and can relevant evidence be elicited and interpreted consistently? Align sections 8 and 12. Do not close OI-OPEN-IQ-012. Existing CSV/JSON disposition fields already record the addition.

### RI02-BC09  -  2.2 DIAG inventory; 20 Integrated Quality Architecture

**Source:** `content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.4.md`. **Finding:** Confirmed stale current counts.

Replace the three current-inventory mentions of 197 with 205; specify 197 earlier non-Sense dimensions plus eight transparent Sense synthesis dimensions. Preserve 16 integrated quality families and six operational capabilities; neither becomes a validated factor structure. Do not edit released Chapter 10 v0.3.

### RI02-BC10  -  26 open-question disposition table / Sense quality gap; 28.7 Sense Quality

**Source:** `content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.4.md`. **Finding:** Disposition clarification; not a new gap or empirical closure.

Where the table still says Introduce a provisional Sense profile, label that action as an established working synthesis disposition. Clarify that it is now present in Chapter 1 v0.3, while source expansion and empirical testing remain open. Keep the accurate v0.1-to-v0.2 history in section 10.2.

### RI02-BC11  -  OI-BOK-001.quality_families

**Source:** `registers/Project-OI-BOK-TRACE-001-Chapter-Trace-Register-v0.2.csv and TRACE complete JSON, within complete release ZIP`. **Finding:** Review required: field semantics; not an established missing dimension.

Clarify whether chapter quality_families is a relevance crosswalk or exhaustive union of local dimensions and indicators. The other eight chapters equal that union; Sense omits Q12 although OI-IND-SEN-023 is classified Q12. If exhaustive coverage is intended, include Q12 in new working trace metadata and identify it as indicator-linked only. Do not invent a ninth Sense dimension or change the 205 count.


### Preserve valid historical records

The correction plan and status for **OI-COR-011** document the original source-section gap and the implemented eight-dimension addition. Chapter 10 §10.2 already explains the v0.1-to-v0.2 history accurately. Preserve this account.

**OI-OPEN-GAP-01** is a verbatim extract explicitly attributed to TRACE v0.1. Its original “no source section” wording belongs to the historical record; a new disposition may be linked to it without rewriting the extract. Likewise, preserve the original question of **OI-OPEN-IQ-012**. Its v0.2 CSV/JSON already distinguish an established working synthesis disposition from an open empirical question. The incomplete current Markdown presentation needs that distinction made visible. Neither documentary correction closes the question.

**OI-VAL-018** is a release consistency test, with 205 rows, 205 unique IDs and eight Chapter 1 records. Its use of “validation” must not be interpreted as psychometric, predictive or field validation.

## 5. Meaning for RI-02

RI-02 should start from the 205-record source inventory and preserve the authorship and synthesis status of the eight Sense additions. The smaller candidate observation codebook can select and justify existing criteria; it should not treat all 205 as survey questions, assume the 16 families are empirical factors, or weight domains by inventory length. The six operational capabilities remain Sense, Know, Choose, Mobilise, Learn and Adapt. Contextualise is a connective mechanism.

One residual TRACE field needs a semantic decision, not an automatic count correction. The eight other chapters' `quality_families` fields equal the union of their source-dimension and semantic-indicator family memberships. Sense lists its seven dimension families but omits Q12, although **OI-IND-SEN-023**, “unresolved signals retain ownership”, is classified Q12. If this field promises exhaustive coverage, a future working trace should include Q12 as **indicator-linked**. If it is selective relevance metadata, document that selection rule. This does not create a ninth Sense quality.

## 6. Source map and routes

| Source | Exact inspected location / relevant section | Current public route |
| --- | --- | --- |
| Complete research release | `downloads/research/Project-OI-BOK-RELEASE-001-Complete-Research-Release-v1.0.zip`; all 29 CSVs and their JSON companions | `/research/release-record/` |
| DIAG v0.2 | `content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md`; §§3, 10-12, 18 and Appendix B | `/research/diagnostic-index/` |
| Chapter 1 v0.3 | `content/knowledge/Project-OI-BOK-001-Signals-and-Attention-v0.3.md`; §11A | `/knowledge/signals-and-attention/` |
| TRACE v0.2 | `content/research/Project-OI-BOK-TRACE-001-Cross-Chapter-Traceability-Matrix-v0.2.md`; header, §§4, 7.3, 10, 13.3 | `/research/traceability/` |
| OPEN v0.3 working | `content/research/Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.3.md`; §§7, 8, 12 | `/research/open-questions/working/` |
| Chapter 10 v0.4 working | `content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.4.md`; §§2.2, 10.2, 20, 26, 28.7 | `/knowledge/integrated-and-responsible-organisational-intelligence/working/` |
| INDEX / release records | Corresponding `content/research` files plus `index/`, `governance/` and `release/` members of the complete ZIP; OI-COR-011 and OI-VAL-018 | `/research/reader-index/` and `/research/release-record/` |

This audit does not claim a comprehensive semantic review of every register or an empirical assessment of OIBOK. All proposed corrections are traceable editorial and inventory dispositions. No original dimension, proposition or open-question ID was replaced.


## Parent repository verification

The parent separately verified that GitHub main still identified commit 496a9047466bd66bb144ff8f4a3cc351bc8220c2 during this RI-02 phase. The local audit and its fingerprints describe the inputs inspected, not a new published release.
