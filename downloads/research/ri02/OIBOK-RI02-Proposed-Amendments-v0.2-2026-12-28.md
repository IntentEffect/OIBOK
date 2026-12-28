# OIBOK RI-02: Proposed Amendments and Baseline Corrections

**Version:** 0.2  
**Date:** 28 December 2026, Australia/Sydney  
**Status:** Published working research edition, 28 December 2026.  
**Amendment disposition:** This published pack records baseline corrections and proposed working-edition text. The [publication record](https://oibok.org/research/ri02-publication-record/) identifies the changes accepted and applied in the release; publication of this pack does not imply implementation of every proposal.  
**Preparation:** AI-assisted research and editorial synthesis. Independent human methodological review and peer review remain outstanding. No empirical validation is claimed.  
**Pinned baseline:** 496a9047466bd66bb144ff8f4a3cc351bc8220c2.

## 1. Disposition

RI-02 supports clearer assessment procedures, a more complete instrument comparison and corrections to inconsistent current-inventory summaries. It does not validate OIBOK's complete model, establish a total score or close the field-research questions.

Create new working editions for accepted changes. Preserve research release 1.0, its original source documents and fingerprints. Keep stable concept IDs. Correcting a prose count is not a new capability or new empirical result.

The amendment design specifies DIAG v0.3, TRACE v0.3, OPEN v0.4 and Chapter 10 v0.5 as proposed working-edition targets against the pinned baseline. The publication record identifies the implemented editions, dispositions and any reconciliation with intervening repository changes. The target names here describe the proposal and do not substitute for that release record.

## 2. Confirmed inventory and source history

The existing machine-readable inventory has 437 failure modes, 205 quality dimensions, 97 indicator groups and 253 semantic indicators. Its 205 quality IDs include eight Sense dimensions. There are 167 exact quality labels; 25 repeated labels cover 63 source rows. The 16 integrated quality families are a separate categorisation and must not be added to 205 as if they were additional source dimensions.

The eight Sense dimensions were introduced as transparent Project OI synthesis in Chapter 1 v0.2 and retained in v0.3. Their inclusion resolves an editorial source-section gap, while their empirical adequacy remains open. The historical count of 197 remains legitimate when explicitly describing the earlier inventory from Chapters 2-9.

The audit compared the complete release archive, its CSV/JSON pairs and local source copies. Its manifest contains the reproducible counts, stable IDs and fingerprints. The corrections below distinguish confirmed discrepancies from one unresolved trace-field interpretation.

## 3. Exact baseline correction proposals

### RI02-BC01: 10 opening and 11 opening

**Target:** content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md  
**Finding:** Confirmed current-summary mismatch

The nine source chapters now contribute 205 quality dimensions: 197 from Chapters 2-9 and eight explicitly labelled Project OI Sense synthesis dimensions introduced in Chapter 1 v0.2 and retained in v0.3. They use 167 exact labels; 25 repeated labels occur across 63 source dimensions. These counts describe an inventory, not validated independent traits.

Retain 197/160/62 only when explicitly labelled as the earlier pre-Sense inventory.

### RI02-BC02: 10.1 Higher-Order Quality Families

**Target:** content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md  
**Finding:** Confirmed malformed numeric cells

Regenerate the 16-row table from quality CSV; count cells must contain integers only. Remove appended OI-BOK-001 from seven numeric cells; the chapter-membership column retains it. Counts and memberships are supplied in this manifest.

### RI02-BC03: 10.2 Quality Family Matrix

**Target:** content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md  
**Finding:** Confirmed stale Sense and total rows

Replace Sense row with Q01..Q16 counts [1,1,1,2,0,0,1,1,0,0,0,0,1,0,0,0], total 8. Replace total row with [16,18,9,15,14,4,10,17,34,17,13,17,8,5,4,4], total 205. Retain all other chapter rows; they match the CSV.

### RI02-BC04: 10.3 and 18 Layer 4

**Target:** content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md  
**Finding:** Confirmed stale current counts

Replace current-inventory 197 with 205. Preserve the warning that these dimensions are not independent validated traits and the no-standalone-proof rule.

### RI02-BC05: Appendix B / OI-BOK-001

**Target:** content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md  
**Finding:** Confirmed omitted eight rows

Replace the no-explicit-section statement with a transparent synthesis-status note; insert the eight existing quality CSV records OI-QUAL-SEN-001..008, exact names, families and definitions. No new quality ID or new dimension is created.

### RI02-BC06: 11 / OI-QDC-024; accompanying quality CSV and DIAG complete JSON

**Target:** content/research/Project-OI-BOK-DIAG-001-Consolidated-Failure-Mode-Quality-and-Indicator-Index-v0.2.md  
**Finding:** Confirmed collision metadata omission

In a new working edition of the collision table, Timeliness has count 4, chapters OI-BOK-001/004/006/007 and IDs OI-QUAL-SEN-003, OI-QUAL-DEC-008, OI-QUAL-EXE-010, OI-QUAL-EVL-022. In new working CSV/JSON set OI-QUAL-SEN-003.exact_name_collision_id to existing OI-QDC-024. Preserve the four scoped meanings; do not merge or renumber.

### RI02-BC07: Header; 4 Chapter Trace; 13.3 Known Source Gaps

**Target:** content/research/Project-OI-BOK-TRACE-001-Cross-Chapter-Traceability-Matrix-v0.2.md  
**Finding:** Confirmed stale prose versus current CSV/JSON

Header total becomes 205; Chapter 1 table and bullet quality count become 8. Replace current zero/no-section wording with the original v0.1 gap and its labelled v0.2/v0.3 synthesis disposition, retaining empirical adequacy as open. TRACE chapter CSV/JSON counts need no change.

### RI02-BC08: 7 / OI-OPEN-IQ-012; 8 / OI-BOK-001; 12 / Sense quality

**Target:** content/research/Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.3.md  
**Finding:** Current disposition absent from Markdown summary; historical question is valid provenance

Keep original question verbatim and label it historical. Add: Eight explicitly labelled Sense quality dimensions were introduced in Chapter 1 v0.2 and retained in v0.3. The source-section gap has a working synthesis disposition; content adequacy, interpretability, feasibility, reliability and validity remain open. Current research question: Do these eight candidate dimensions adequately represent Sense in the bounded contexts and uses under study, and can relevant evidence be elicited and interpreted consistently? Align sections 8 and 12. Do not close OI-OPEN-IQ-012. Existing CSV/JSON disposition fields already record the addition.

### RI02-BC09: 2.2 DIAG inventory; 20 Integrated Quality Architecture

**Target:** content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.4.md  
**Finding:** Confirmed stale current counts

Replace the three current-inventory mentions of 197 with 205; specify 197 earlier non-Sense dimensions plus eight transparent Sense synthesis dimensions. Preserve 16 integrated quality families and six operational capabilities; neither becomes a validated factor structure. Do not edit released Chapter 10 v0.3.

### RI02-BC10: 26 open-question disposition table / Sense quality gap; 28.7 Sense Quality

**Target:** content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.4.md  
**Finding:** Disposition clarification; not a new gap or empirical closure

Where the table still says Introduce a provisional Sense profile, label that action as an established working synthesis disposition. Clarify that it is now present in Chapter 1 v0.3, while source expansion and empirical testing remain open. Keep the accurate v0.1-to-v0.2 history in section 10.2.

### RI02-BC11: OI-BOK-001.quality_families

**Target:** registers/Project-OI-BOK-TRACE-001-Chapter-Trace-Register-v0.2.csv and TRACE complete JSON, within complete release ZIP  
**Finding:** Review required: field semantics; not an established missing dimension

Clarify whether chapter quality_families is a relevance crosswalk or exhaustive union of local dimensions and indicators. The other eight chapters equal that union; Sense omits Q12 although OI-IND-SEN-023 is classified Q12. If exhaustive coverage is intended, include Q12 in new working trace metadata and identify it as indicator-linked only. Do not invent a ninth Sense dimension or change the 205 count.

### Ready-to-insert Sense appendix rows

Insert these existing records in DIAG Appendix B under OI-BOK-001. State that they are synthesis-labelled candidates and are not a validated scale. These are existing OIBOK definitions, not borrowed questionnaire items.

| Stable ID | Quality | Family | Existing definition |
| --- | --- | --- | --- |
| OI-QUAL-SEN-001 | Materiality Discrimination | Q01 | Can the organisation distinguish potentially consequential signals from noise without requiring certainty before attention is allocated? |
| OI-QUAL-SEN-002 | Channel Coverage and Diversity | Q04 | Can materially different signals enter through customers, employees, operations, partners, systems, external sources and affected stakeholders rather than only formal reporting channels? |
| OI-QUAL-SEN-003 | Timeliness | Q03 | Can a signal reach attention within the period in which interpretation or response remains useful? |
| OI-QUAL-SEN-004 | Provenance and Attribution | Q02 | Can the organisation identify where the signal came from, how it was transformed and which confidence or uncertainty attaches to it? |
| OI-QUAL-SEN-005 | Routing Clarity | Q07 | Is responsibility visible for receiving, qualifying, escalating, dismissing or monitoring the signal? |
| OI-QUAL-SEN-006 | Attention Capacity and Saturation Control | Q04 | Can the organisation manage signal volume, competing priorities and alert fatigue without allowing material conditions to disappear inside overload? |
| OI-QUAL-SEN-007 | Contestability of Suppression or Dismissal | Q13 | Can an authorised or affected actor challenge the decision to ignore, downgrade or close a signal without relying solely on hierarchy or personal access? |
| OI-QUAL-SEN-008 | Follow-Through Into Contextualisation | Q08 | Does an attended signal move into purpose-bound contextualisation, or does the organisation merely acknowledge it without creating a usable next step? |

## 4. RI02-AM01: Add an assessment interpretation section to Chapter 10

**Target:** New working Chapter 10, after current section 19.8.  
**Proposed heading:** 19.9 Bounded Assessment and Interpretation.  
**Status of the following text:** Research-informed editorial synthesis. References are methodological support, not direct OIBOK validation.

### Proposed text

An assessment begins by naming the claim, its intended use, the organisational boundary, the class of work and the observation period. It records separately the person providing evidence, the work episode, the workflow or team and the organisation. Evidence about one level does not automatically establish a claim at another.

Assessors should distinguish an observation from the interpretation it may support. A policy, resource or favourable outcome is not sufficient evidence that a capability was enacted. A claim about a transition requires evidence of what was passed and what the receiving actor accepted or used. Multiple records with one underlying source are not independent corroboration.

The assessment should preserve absent evidence, inaccessible evidence, a respondent's inability to know, inapplicability, an unobserved opportunity and contradictory evidence as distinct states. Record evidence availability and respondent knowledge limits separately from the judgement about the assertion, and retain a contradiction flag even when evidence is available. None should be silently recoded as a low capability score. The assessor must identify which sources were examined and which remain unavailable.

The current research product is a bounded evidence profile with a small, purpose-selected codebook. It does not require every diagnostic inventory entry to be assessed. The six capabilities remain a conceptual architecture; their number does not establish a factor structure or equal weights.

Any proposed numerical subscale or composite requires its own construct definition, measurement model and evidence for the intended interpretation. A reflective scale, a formative composite and a descriptive evidence portfolio make different assumptions. The choice must be justified before scoring.

The RI-02 candidate profile is proposed for research and cautiously bounded facilitated inquiry; suitability for a particular use remains to be evaluated. Independent human methodological review and field evaluation remain outstanding. A completed profile is not a certification of organisational intelligence.

### Supporting references

Kane (2013), DOI 10.1111/jedm.12000 [MET01; abstract-level access]; Jarvis, MacKenzie and Podsakoff (2003), DOI 10.1086/376806 [MET02]; Chan (1998), DOI 10.1037/0021-9010.83.2.234 [MET03]; Flake and Fried (2020), DOI 10.1177/2515245920952393 [MET06]. The evidence register gives the inspected sections and limits.

## 5. RI02-AM02: Expand the measurement research programme

**Target:** New working Chapter 10 section 29.4. Preserve its no-single-score rule.  
**Proposed replacement text:**

Measurement research should first test whether a bounded evidence profile is interpretable, feasible and reproducible for a specified use. Review the content with independent specialists and intended users. Pretest the prompts, evidence requirements and response states in the work contexts where the profile will be used.

Use independently coded real episodes to investigate judgement agreement, evidence availability and collection burden. Preserve original assessor judgements before adjudication. Report category frequencies, uncertainty and disagreements that change a consequential interpretation. Consensus after discussion is not an estimate of independent agreement.

Compare selected OIBOK observations with appropriate existing instruments and simpler workflow assessments. Examine added information as well as collection cost. Do not treat instrument adaptations, internal sample splits, reanalyses or overlapping samples as independent replications.

Keep capability observations separate from subsequent decision and performance criteria. Test plausible alternatives, including resources, task complexity, documentation quality and prior performance. A positive cross-sectional association is insufficient for a causal claim.

Investigate repeated opportunities, contextual transport, observation changes and indicator reactivity. Match statistical methods to the proposed measurement model and level. Prespecify relevant error tolerances and precision requirements before the confirmatory data are examined.

Do not begin with one composite score. A small pilot may improve the assessment procedure while leaving organisation-level validity unresolved. Null findings, redundancy with existing measures and failed interpretations should be reported as useful research results.

**Support:** RI-02 instrument review; Boateng et al. (2018) [MET05], Podsakoff et al. (2003) [MET07], Putnick and Bornstein (2016) [MET08]. These sources inform methods; the particular OIBOK programme is a proposal.

## 6. RI02-AM03: Add a measurement evidence record to the research register

**Research record:** RI-02 Measurement and Assessment Review, version 0.2.  
**Public route:** /research/organisational-intelligence-measurement-assessment/.  
**Public status text:**

This bounded critical review compares organisational-intelligence instruments, collective-intelligence assessments, adjacent organisational-capability measures and measurement methods. It distinguishes published measurement evidence from OIBOK's candidate assessment design. The accompanying profile and pilot plan have not been field validated. Access limits, corrections, instrument versions and known sample overlap are recorded in the evidence register.

**Editorial treatment:** Link the review, evidence register, search/method record, baseline audit, assessment specification and validation plan. Do not describe the review as an exhaustive database systematic review, independent peer review, or empirical validation of the complete model.

## 7. RI02-AM04: Update open-question dispositions without closing them

| Existing question | Proposed working disposition |
| --- | --- |
| OI-OPEN-IQ-011: Operationalisation | RI-02 supplies a candidate evidence profile and codebook. Content review, usability, agreement and validation remain outstanding. |
| OI-OPEN-IQ-013: Evidence portfolios and assessment | A bounded multi-source procedure is specified for testing. No universal evidence-sufficiency threshold has been established. |
| OI-OPEN-IQ-009: Circularity | Candidate predictor observations and external outcomes are separated in the study design. Whether operationalisation avoids contamination must be tested in field use. |
| OI-OPEN-IQ-014: Outcome attribution | Comparative/prospective studies and rival explanations are specified. Causal attribution remains open. |
| OI-OPEN-IQ-012: Sense quality | Historical source-section gap has an implemented synthesis disposition. Adequacy and measurement properties of the eight dimensions remain open. |
| OI-OPEN-IQ-001: Distinctiveness | Existing direct OI and neighbouring measures are documented; OIBOK's incremental value has not been demonstrated. |
| OI-OPEN-IQ-005: Unit of analysis | Candidate records distinguish respondent, episode, workflow, team and organisation. Cross-level inference requires separate evidence. |
| OI-OPEN-IQ-028: Field research | Pilot and validation designs prepared. No participants recruited or data collected. |

The shorthand labels in this table summarise the existing questions. Preserve the original source wording and provenance in the register. Add dispositions as dated editorial fields rather than rewriting historical questions.

## 8. RI02-AM05: Add a short Guide explanation

**Proposed text for the Guide's assessment or practical-review discussion:**

Start an assessment with a piece of real work and the claim you need to examine. Record the purpose, boundary and time period. Look at what people and systems actually did, what passed between roles, and whether the next actor could use it. Keep formal arrangements, observations and eventual outcomes distinguishable.

A missing record may mean the evidence is unavailable. A respondent may not be able to know the answer. Conflicting sources may require further investigation. These are different from observing a capability failure. Make the difference visible in the profile.

Use the profile to choose a question to investigate or a practice to improve. The current OIBOK assessment is a research candidate. It has no validated total score, organisation ranking or certification threshold.

**Editorial note:** This is an explanation of the proposed procedure. Keep the detailed methods and validation status in the linked research material. Do not turn the full inventory into a compulsory questionnaire.

## 9. RI02-AM06: Preserve source and instrument lineage

Add the following handling rules to the research contribution guidance:

- Store the exact instrument edition, language, adaptation and scoring rules used in each study.
- Record participant, team and organisation denominators separately.
- Link corrections to the original article and use corrected results. The 2022 correction to Riedl et al. (2021) is an example [DIR10].
- Treat internal split samples, reused datasets and pooled reanalyses as related evidence, not independent replications.
- Mark the extent of source access. An abstract reporting validation is not a full appraisal of that validation.
- Cite proprietary instruments and establish permission before operational reuse. Do not reproduce their item banks as an OIBOK product.

## 10. Release acceptance checks

These acceptance checks apply to the working-edition publication. Record their outcomes and any unresolved dispositions in the publication record:

1. Current quality counts agree across narrative tables, CSV and JSON at 205; explicitly historical counts remain labelled.
2. All eight existing Sense IDs are included where current source dimensions are enumerated.
3. Repeated-name metadata agree; Timeliness retains four scoped records and its existing collision ID.
4. The TRACE Q12 interpretation is resolved and documented before changing that field. It must not create a ninth Sense quality.
5. Original research 1.0 files and fingerprints remain intact; new working editions identify their baseline and changes.
6. Citation links, instrument versions and article correction notices remain visible.
7. No published sentence claims validated OIBOK scores, organisation-wide measurement validity or completed field research.
8. Check public routes, navigation, downloads and PDF text on the deployed site and record the verification outcome for this authorised publication.

## 11. What should change now versus later

Treat accepted count and appendix corrections as documentation fixes, and the candidate assessment and measurement sections as explicitly labelled research proposals. Record their individual publication dispositions. Empirical status should change only when field evidence supports a specified interpretation and use.

No numerical evidence rating is increased in this amendment pack. If OIBOK maintains a scoring rubric, assess each relevant criterion using the new evidence and retain the distinction between literature grounding, methodological readiness and empirical validation.
