# RI-08 adversarial internal integration critique

**Date:** 31 December 2026, Australia/Sydney  
**Reviewer role:** AI-assisted internal critique by the agent that drafted the RI-08 main review and inventory stream. This is not independent human review.  
**Final disposition:** One material inconsistency and three bounded cleanups were identified, corrected by the responsible authors, and verified. No remaining material blocker was found in the inspected research content.

## 1. Scope and method

The review examined the public source and claim registers, exact amendment data, integration plan, changed passages in Chapters 3, 6, 9 and 10, the proposed blog, and the practical specification, study plan and blank templates. It compared each new chapter with its immediate predecessor and inspected relevant surrounding text for contradictions.

Priority questions were unsupported inference, ability versus evidence or authority, readiness aggregation, counting units, invented examples, arbitrary thresholds, preservation of permanent propositions and recording burden. Register comparisons checked whether public descriptions retained the stream appraisals. This was a targeted content and consistency critique, not a fresh independent appraisal of every primary paper.

The findings below concern inspected source files. Rendering, PDF layout, route availability and deployment receipts belong to separate publication checks.

## 2. Findings and verified resolution

### M1. A universal independence condition remained in Chapter 9 §4.5

**Initial severity:** Material integration inconsistency.  
**Status:** Closed by RI08-ED18; replacement verified in the new chapter.

The inherited §4.5 required the organisation to perform work “beyond one person”. Revised §§18.2 and 18.7 explicitly allowed a specialist-dependent configuration to be capable while fragile. A reader using §4.5 could therefore reproduce the automatic absence judgement that RI-08 was intended to correct.

The accepted replacement now identifies the actual configuration, conditions and performance criterion. It expressly allows specialist dependence, makes independence, turnover continuity and transfer additional claims when relevant, and separates authority, responsible use, burden and resilience. This resolves the contradiction without changing a permanent proposition.

**Relevant trace:** RI08-CL01, RI08-CL02 and RI08-CL11.

### B1. Edition-basis metadata described earlier working editions

**Initial severity:** Bounded traceability cleanup.  
**Status:** Closed and verified.

The new Chapter 3 v0.7, Chapter 6 v0.5 and Chapter 9 v0.5 initially retained edition-basis descriptions of earlier RI-06 or RI-05 work. Their main version and date were current, but the basis field omitted the immediate predecessor and RI-08 changes.

The fields now identify Chapter 3 v0.6 and Chapters 6/9 v0.4, respectively, with targeted RI-08 additions and qualifications. Earlier historical records remain preserved.

### B2. The ADP-003 qualification used “capacity” where the ability distinction needed to be explicit

**Initial severity:** Bounded terminology cleanup.  
**Status:** Closed in integration data and the generated proposition qualification.

The earlier note began “Keep capacity, observed performance…”. Elsewhere the specification distinguishes capacity for volume and timing from ability to perform the claimed work. The wording could obscure that distinction.

The note now begins “Keep ability, capacity, observed performance…”, retaining both judgements explicitly.

### B3. The specification gave inconsistent instructions for irrelevant fields

**Initial severity:** Bounded usability and burden cleanup.  
**Status:** Closed and verified in the specification.

The opening originally required an explanation whenever a field was irrelevant, while later instructions allowed optional fields to be omitted. That could encourage unnecessary completion of an otherwise proportionate record.

The opening now says to omit irrelevant fields and provide a brief reason only when deliberately marking a field not applicable. This agrees with the compact entry point and optional structured records.

## 3. Substantive checks with no material issue found

### Source warrants and access

The 27 public source records retain the substantive appraisal fields from the four source streams. The public Markdown reproduces the inspected setting, methods, finding, limits, warranted use, unwarranted inference, overlap and access-location text from JSON.

The record still distinguishes 25 sources with selected body sections from two with abstract/preview access. F02 and F06 remain visibly limited. F04 retains the third-party transcription and lack of direct project observation qualifications. R01 remains the November 2000 draft rather than a claim to have inspected the final 2002 body. NIST remains AI RMF 1.0 (2023), and official guidance is not represented as causal evidence.

The claim ledger distinguishes conceptual qualification, bounded synthesis, normative guidance, original design and future study. The qualified-claim and boundary text in Markdown matches JSON. No claim was found that a source count establishes effect, that the gap dimensions are exhaustive or validated, or that publication closes an empirical question.

### Ability, evidence and authority

The corrected Chapter 9 passages separate available configurations, reported or observed performance, evidence adequacy, authority, sustainability and benefit. They retain unknown and rare-use cases. Expert assistance and manual repair are not automatically treated as either approved practice or absence of ability.

The records permit a configuration to work while being unauthorised, fragile or burdensome. They also avoid treating authorisation or favourable outcomes as sufficient evidence of the broader capability claim.

### Readiness and aggregation

Chapter 9 §18.4 and Chapter 6 §9.2 name the change or work episode, unit, time and assessment basis. They do not turn individual confidence ratings into an organisational capability score. The I04 appraisal retains mixed aggregation findings; the practical specification requires examination of the measurement basis rather than implying that averaging is valid by default.

### Counting units and blank templates

The blog's model/application/deployment/workflow counts are explicitly part of an invented example and are internally consistent. It does not sum unlike units into a capability total.

The structured inventory record explicitly distinguishes a claim row from a relationship row. The gap record allows repeated observation references without treating them as independent failures. The evaluation record uses a bounded evaluation or review event. These remain optional design choices rather than a universal entity taxonomy.

All three CSV files contain only their header row. Each header matches the associated JSON field sequence. All JSON values are null or empty arrays. No observations, default successes, invented dates or decisions are present.

### Study and practical burden

The proposed study uses a credible active comparator, distinguishes task and organisational units, preserves disputed reference judgements, and addresses missing evidence, clustering, actual use, uncertainty and adverse effects. It does not infer equivalence from a non-significant finding or supply an arbitrary universal sample size.

The specification and blog allow existing records and a short note to be used. The three structured records are optional, not compulsory sequential forms. Whether their effort is justified remains a stated empirical question. B3's correction removes the only concrete optionality conflict identified.

### Blog

The service-business narrative is expressly invented. Source-specific statements remain bounded: conceptual capability definitions, two-case workaround findings, computational stress tests and normative NIST recommendations are not converted into organisational causal effects. The blog recognises established work-system approaches and states that the candidate needs comparison and user testing.

## 4. Preservation and application checks

| Check | Verified result |
| --- | --- |
| Accepted exact amendments | 18 after ED18 |
| Exact replacement occurrence | Each of the 18 replacement strings occurs once in its intended new chapter |
| Chapter 3 proposition blocks | 16 retained exactly |
| Chapter 6 proposition blocks | 25 retained exactly |
| Chapter 9 proposition blocks | 27 retained exactly |
| Chapter 10 OI-IP blocks | 11 retained exactly |
| Permanent proposition-register rows | All 182 rows equal the preceding edition |
| Supplementary proposition qualifications | All 16 integration-plan annotations found in the new register |
| Open-question updates | All 10 explanatory and future-test annotations found in the new register |
| Public source appraisal semantics | No changes from stream records in the inspected substantive fields |
| CSV/JSON blank-template pairs | Three pairs match; no case data |

Preserved statements retain their historical evidence classifications. The added qualifications do not amount to new validation or new permanent proposition identifiers.

## 5. Checked files

Public paths below are relative to the repository. Practical files were inspected in the drafting area and are published under `downloads/research/ri08/`.

### Public research and integration records

- `downloads/research/ri08/OIBOK-RI08-Source-Appraisals-v0.1-2026-12-31.json`
- `downloads/research/ri08/OIBOK-RI08-Source-Appraisals-v0.1-2026-12-31.md`
- `downloads/research/ri08/OIBOK-RI08-Claim-Ledger-v0.1-2026-12-31.json`
- `downloads/research/ri08/OIBOK-RI08-Claim-Ledger-v0.1-2026-12-31.md`
- `downloads/research/ri08/OIBOK-RI08-Integration-Plan-Data-2026-12-31.json`
- `downloads/research/ri08/OIBOK-RI08-Editorial-Amendments-2026-12-31.json`
- `downloads/research/ri08/OIBOK-RI08-Integration-Build-Record-2026-12-31.json`

### Chapters, registers and blog

- `content/knowledge/Project-OI-BOK-003-Knowledge-and-Expertise-v0.7.md`, compared with v0.6.
- `content/knowledge/Project-OI-BOK-006-Execution-and-Operational-Reliability-v0.5.md`, compared with v0.4.
- `content/knowledge/Project-OI-BOK-009-Capability-Development-and-Adaptation-v0.5.md`, compared with v0.4.
- `content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.11.md`, compared with v0.10.
- `content/research/Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.9.md`, with permanent rows compared with v0.8.
- `content/research/Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.10.md`, checking the ten planned additions.
- `content/blog/the-work-hiding-behind-your-ai-inventory.md`.

### Practical drafts and blank records

- `downloads/research/ri08/OIBOK-RI08-Capability-Evidence-Specification-v0.1-2026-12-31.md`
- `downloads/research/ri08/OIBOK-RI08-Study-and-Integration-Plan-v0.1-2026-12-31.md`
- `downloads/research/ri08/OIBOK-RI08-Capability-Evidence-Template-v0.1-2026-12-31.md`
- `downloads/research/ri08/OIBOK-RI08-Capability-Inventory-Relation-Template-v0.1-2026-12-31.csv`
- `downloads/research/ri08/OIBOK-RI08-Capability-Inventory-Relation-Template-v0.1-2026-12-31.json`
- `downloads/research/ri08/OIBOK-RI08-Gap-Remedy-Evidence-Template-v0.1-2026-12-31.csv`
- `downloads/research/ri08/OIBOK-RI08-Gap-Remedy-Evidence-Template-v0.1-2026-12-31.json`
- `downloads/research/ri08/OIBOK-RI08-Evaluation-Maintenance-Exit-Template-v0.1-2026-12-31.csv`
- `downloads/research/ri08/OIBOK-RI08-Evaluation-Maintenance-Exit-Template-v0.1-2026-12-31.json`

The underlying four source-stream registers were used for semantic comparison. No repository file was edited by this reviewer.

## 6. Closeout

The material inconsistency is resolved, and all three bounded cleanups are verified. The inspected content is coherent as a working research publication and an unvalidated practical proposal. Independent human methodological review, intended-user testing and empirical comparison remain outstanding exactly as the package states.


## Publication metadata correction

The site renderer previously displayed a fixed 28 December date in later-working-edition notices. The RI-08 release derives that notice date from each registered edition label. The integrity check limits the renderer edit to this metadata correction. Historical source text is unchanged.

The first site check found one historical RI-07 Guide link still pointing at the current edition, two references to the not-yet-written practitioner QA record, and a Guide Markdown mirror awaiting the final render pass. A new RI-07 navigation copy targets the named archived PDFs while leaving the original source unchanged. Final artefact copies and the practitioner QA record are included before the successful release check.

## Final pre-publication AI editorial check

**31 December 2026. Additional AI-assisted editorial check and implementation; not independent human review.**

### RI08-I04 author correction

The [publisher record](https://link.springer.com/article/10.1186/1748-5908-9-7) names Kerry Bruce. Corrected the earlier first-name transcription in the source appraisal JSON, CSV and Markdown, public appraisal page and private inventory source input. The study identity, methods, findings, limitations, source links and review claims are unchanged. This is a bibliographic correction, not a new source or evidence upgrade.

### Organisational embedding and specialist dependence

The preserved Chapter 9 P1 wording and developmental passages refer to capability extending beyond an individual or episode. Added an interpretation in the current Chapter 9 RI-08 working-edition record, its integration-plan input and the current proposition-register introduction. It distinguishes organisational embedding and development from a universal requirement that every specialist be replaceable. Distribution, continuity after turnover and independent operation remain additional requirements where the claim or decision calls for them. RI08-CL02, RI08-CL03 and RI08-CL11 provide the trace.

The historical proposition and original body passages remain unchanged. The interpretation adds no seventeenth proposition-row annotation and no nineteenth exact body amendment. The candidate's unvalidated status and remaining human and empirical review requirements are unchanged.

**Follow-up verification:** The register builder and publication-preservation checks passed after these corrections. All 1,559 prior register rows, eighteen exact body amendments and sixteen proposition qualifications are retained. Research PDFs and practitioner editions were not rerendered and remain byte-identical to the previously checked files.
