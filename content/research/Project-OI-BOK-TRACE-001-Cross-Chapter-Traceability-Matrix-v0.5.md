# Project OI Body of Knowledge

# Cross-Chapter Traceability Matrix

**Artefact ID:** OI-BOK-TRACE-001  
**Version:** 0.5  
**Status:** Working research edition - RI-04 update  
**Source basis:** OI-BOK-001 through OI-BOK-009; OI-BOK-GLO-001; OI-BOK-PROP-001; OI-BOK-DIAG-001; OI-BOK-SYN-001  
**Chapters traced:** 9  
**Integrated stages:** 11  
**Cross-chapter transitions:** 14  
**Source process stages:** 103  
**Propositions traced:** 182  
**Evidence anchors:** 87  
**Construct terms used by propositions:** 47  
**Failure modes linked through diagnostic families:** 437  
**Quality dimensions linked through quality families:** 205  
**Semantic indicators linked through evidence roles:** 253  
**Canonical status:** Working research edition; not a completed OIBOK 1.1 release  
**Update disposition:** RI-04 editorial record; earlier updates and first-release gates remain historical context  
**Product-contract status:** Research traceability only; does not create product, architecture, schema or API contracts  
**Date:** 28 December 2026

---

## RI-04 working-edition record

This full v0.5 working edition adds 11 performance-research qualifications in §7.5 and matching additive fields in the proposition matrix. Existing source wording, stable identifiers, classifications, semantic mappings, validation codes and RI-03 notes remain unchanged. Counts stay at 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.

The [RI-04 review](/research/ri-04/review/), [candidate performance specification](/research/ri-04/performance-specification/), [study](/research/ri-04/study-design/) and [publication record](/research/ri-04/publication-record/) link each qualification to the bounded claim, report/access version and sample lineage. Preserving a causal or measurement question in the trace does not answer it. All historical editions and research release 1.0 remain available.

---

## RI-03 working-edition record (preserved history)

This full v0.4 working edition adds the two decision-effectiveness qualifications in §7.4 and corresponding additive fields for OI-PROP-DEC-006 and OI-PROP-DEC-014. Every original trace field and value is retained, including the 182 statements, evidence classes, confidence entries, dispositions, validation codes and semantic mappings. Counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces. The source inventory remains 437 failure modes, 205 quality dimensions and 253 semantic indicators.

Read the [RI-03 review](/research/ri03-review/), [criteria](/research/ri03-criteria/), [study design](/research/ri03-study/) and [publication record](/research/ri03-publication-record/). The notes qualify the interpretation of source-linked evidence; they do not upgrade a grade, close a validation question or establish the OIBOK architecture's effectiveness. Earlier working editions and research release 1.0 remain preserved.

---

## RI-02 v0.3 working-edition record (preserved history)

This full v0.3 working research edition applies confirmed correction RI02-BC07 to TRACE v0.2 and separately records the editorial convention resolution RI02-BC11 in §10.1. The historical v0.2 source and research release 1.0 archive remain unchanged. Current chapter counts agree with the existing machine-readable source inventory: eight Sense dimensions and 205 quality dimensions overall.

Read [RI-02: Organisational intelligence measurement and assessment](/research/organisational-intelligence-measurement-assessment/) and the [RI-02 editorial disposition](/research/ri02-publication-record/) for evidence, limitations and update scope. The explicit chapter family crosswalk is consolidation metadata, not an empirical result or a new quality dimension. AI-assisted internal review does not establish independent academic review or field validity.

| Version | Date | Disposition |
| --- | --- | --- |
| 0.2 | 15 August 2026 | Preserved TRACE component of research release 1.0; component preparation dated 13 August 2026. |
| 0.3 | 28 December 2026 | Working research edition — RI-02 update. Corrected current summaries; explicit quality/indicator family provenance in the chapter crosswalk. |
| 0.4 | 28 December 2026 | RI-03 working edition: additive DEC-006/DEC-014 evidence-role and measurement qualifications; existing trace values retained. |
| 0.5 | 28 December 2026 | RI-04 working edition: 11 additive performance-research qualifications with claim, report-version and sample-lineage traces; existing trace values retained. |

All 182 source proposition IDs and statements, 14 transitions and source process records are retained. No question is empirically closed. First-release planning passages retained below describe the historical workflow, not a pending new full release.

---

## 1. Purpose

This artefact connects the nine domain chapters into one inspectable evidence and diagnostic system.

Its governing trace is:

```text
OI transformation
→ operational capability or connective mechanism
→ chapter
→ owned construct
→ source process
→ working proposition
→ evidence anchor
→ diagnostic family
→ quality family
→ indicator evidence role
→ unresolved validation question
```

The matrix exists to prevent the final synthesis from becoming a persuasive narrative whose terms, propositions and evidence cannot be traced back to their source chapters.

It also prevents the reverse error: treating the presence of hundreds of local definitions, propositions, failure modes and indicators as proof that one coherent construct already exists.

This is a **traceability artefact**, not:

- a causal model;
- a maturity assessment;
- a scoring system;
- a validated measurement instrument;
- a product ontology;
- or evidence that every proposed relationship is empirically supported.

---

## 2. Traceability Rules

### 2.1 One Semantic Owner

Construct meaning follows OI-BOK-GLO-001. A trace may link one term to several propositions or stages, but it does not create a second definition.

### 2.2 Exact Source and Synthesised Link Must Remain Distinct

The following are source-derived:

- chapter processes;
- proposition wording;
- evidence anchors;
- failure modes;
- quality dimensions;
- and indicator statements.

The following are consolidation metadata introduced by this artefact:

- proposition-to-process-stage mappings;
- proposition-to-diagnostic-family relevance;
- proposition-to-quality-family relevance;
- recommended evidence roles;
- and the 14-transition crosswalk.

These mappings are deliberately labelled provisional and must be reviewed rather than treated as original chapter claims.

### 2.3 Trace Does Not Establish Causality

A proposition linked to an evidence anchor has a research basis. The link does not prove that the proposition:

- is universally true;
- operates at the claimed organisational level;
- causes the expected outcome;
- or can be measured using the linked indicators.

### 2.4 Indicators Are Corroborating Evidence

No source indicator is standalone proof of Organisational Intelligence. The evidence-role model requires a portfolio rather than one preferred metric.

### 2.5 Cross-Chapter Connections Require Their Own Validation

A chapter may be well supported locally while the proposed transition to the next capability remains weak. Connection Quality therefore remains a Project OI working construct reserved for final synthesis and empirical challenge.

---

## 3. Integrated OI Stage Register

| ID | Transformation | Capability or mechanism | Stage type | Owner |
|---|---|---|---|---|
| OI-INT-001 | Orient | Sense | Operational capability | OI-BOK-001 |
| OI-INT-002 | Orient | Contextualise | Connective mechanism | OI-BOK-002 |
| OI-INT-003 | Orient | Know | Operational capability | OI-BOK-003 |
| OI-INT-004 | Orient | Organisational orientation | Integrative state | OI-BOK-002 + OI-BOK-003; final owner OI-BOK-010 |
| OI-INT-005 | Coordinate | Choose | Operational capability | OI-BOK-004 |
| OI-INT-006 | Coordinate | Mobilise | Operational capability — coordination | OI-BOK-005 |
| OI-INT-007 | Coordinate | Mobilise | Operational capability — execution | OI-BOK-006 |
| OI-INT-008 | Improve | Outcome–feedback bridge | Connective mechanism | OI-BOK-007 |
| OI-INT-009 | Improve | Learn | Operational capability | OI-BOK-008 |
| OI-INT-010 | Improve | Adapt | Operational capability | OI-BOK-009 |
| OI-INT-011 | Integrated loop | Connection Quality | Project OI working integrative construct | Reserved for OI-BOK-010 |

The integrated register preserves six operational capabilities:

```text
Sense
→ Know
→ Choose
→ Mobilise
→ Learn
→ Adapt
```

It also represents:

- **Contextualise** as a connective mechanism;
- **Organisational Orientation** as an integrative state;
- **Outcome–Feedback** as the bridge into Improve;
- and **Connection Quality** as a working cross-stage construct rather than a seventh capability.

---

## 4. Chapter Trace Summary

| Chapter | Title | Transformation | Capability position | Propositions | Failure modes | Quality dimensions | Indicators |
|---|---|---|---|---:|---:|---:|---:|
| OI-BOK-001 | Signals and Attention | Orient | Sense | 10 | 15 | 8 | 26 |
| OI-BOK-002 | Organisational Context | Orient | Contextualise | 14 | 18 | 12 | 20 |
| OI-BOK-003 | Knowledge and Expertise | Orient | Know | 16 | 21 | 14 | 27 |
| OI-BOK-004 | Decision and Authority | Coordinate | Choose | 20 | 38 | 18 | 37 |
| OI-BOK-005 | Coordination and Collective Action | Coordinate | Mobilise | 20 | 47 | 25 | 34 |
| OI-BOK-006 | Execution and Operational Reliability | Coordinate | Mobilise | 25 | 67 | 30 | 16 |
| OI-BOK-007 | Outcomes, Feedback and Evaluation | Improve | Outcome–feedback bridge | 25 | 66 | 30 | 29 |
| OI-BOK-008 | Organisational Memory, Reflection and Learning | Improve | Learn | 25 | 85 | 33 | 29 |
| OI-BOK-009 | Capability Development and Adaptation | Improve | Adapt | 27 | 80 | 35 | 35 |

- **OI-BOK-001 — Signals and Attention:** 10 propositions; 15 failure modes; 8 source quality dimensions; 26 semantic indicators.
- **OI-BOK-002 — Organisational Context:** 14 propositions; 18 failure modes; 12 source quality dimensions; 20 semantic indicators.
- **OI-BOK-003 — Knowledge and Expertise:** 16 propositions; 21 failure modes; 14 source quality dimensions; 27 semantic indicators.
- **OI-BOK-004 — Decision and Authority:** 20 propositions; 38 failure modes; 18 source quality dimensions; 37 semantic indicators.
- **OI-BOK-005 — Coordination and Collective Action:** 20 propositions; 47 failure modes; 25 source quality dimensions; 34 semantic indicators.
- **OI-BOK-006 — Execution and Operational Reliability:** 25 propositions; 67 failure modes; 30 source quality dimensions; 16 semantic indicators.
- **OI-BOK-007 — Outcomes, Feedback and Evaluation:** 25 propositions; 66 failure modes; 30 source quality dimensions; 29 semantic indicators.
- **OI-BOK-008 — Organisational Memory, Reflection and Learning:** 25 propositions; 85 failure modes; 33 source quality dimensions; 29 semantic indicators.
- **OI-BOK-009 — Capability Development and Adaptation:** 27 propositions; 80 failure modes; 35 source quality dimensions; 35 semantic indicators.

Chapter 1 v0.1 had no explicit source quality-dimension section. Eight explicitly labelled Project OI Sense synthesis dimensions were introduced in v0.2 and retained in v0.3 §11A. The current count is eight; their empirical adequacy remains open. The original source-section gap remains traceable as historical provenance.

---

## 5. Cross-Chapter Transition Matrix

| ID | Source condition | Target condition | Owning chapter(s) | Conversion question |
|---|---|---|---|---|
| OI-TRN-001 | Event or experience | Signal | OI-BOK-001 | What makes an occurrence potentially material? |
| OI-TRN-002 | Signal | Attention | OI-BOK-001 | How does a signal receive scarce organisational processing capacity? |
| OI-TRN-003 | Attention | Organisational context | OI-BOK-001 + OI-BOK-002 | How does attended information acquire purpose-bound organisational meaning? |
| OI-TRN-004 | Organisational context | Knowledge and expertise availability | OI-BOK-002 + OI-BOK-003 | Which understanding and expertise apply to this situated organisational need? |
| OI-TRN-005 | Knowledge and expertise | Organisational orientation | OI-BOK-002 + OI-BOK-003; OI-BOK-010 reserved | How are context, evidence and expertise integrated into a usable and sufficiently aligned organisational view? |
| OI-TRN-006 | Organisational orientation | Authorised decision | OI-BOK-004 | How does a grounded orientation become an attributable and legitimate commitment? |
| OI-TRN-007 | Authorised decision | Shared commitment | OI-BOK-004 + OI-BOK-005 | How does the decision become sufficiently shared, legitimate and actionable across affected actors? |
| OI-TRN-008 | Shared commitment | Coordinated collective action | OI-BOK-005 | How are dependencies, roles, resources, interfaces and shared state arranged? |
| OI-TRN-009 | Coordination | Operational execution | OI-BOK-005 + OI-BOK-006 | How do coordinated commitments become ready, controlled and observable work under real conditions? |
| OI-TRN-010 | Execution | Outcome and changed state | OI-BOK-006 + OI-BOK-007 | How are operational outputs, completion states and external effects translated into observable consequences? |
| OI-TRN-011 | Outcome | Evaluative feedback | OI-BOK-007 | How are consequences observed and judged relative to stakeholder, baseline, purpose and alternative explanation? |
| OI-TRN-012 | Evaluative feedback | Organisational learning | OI-BOK-007 + OI-BOK-008 | How does credible feedback enter memory, reflection and inquiry rather than terminate as a report? |
| OI-TRN-013 | Organisational learning | Capability change | OI-BOK-008 + OI-BOK-009 | How does a scoped lesson become durable, distributed and governable organisational capability? |
| OI-TRN-014 | Adapted capability configuration | Future Organisational Intelligence cycle | OI-BOK-009 + OI-BOK-010 reserved | How does capability change alter the organisation’s future ability to Orient, Coordinate and Improve without losing coherence or responsibility? |

### 5.1 Transition Status

The first nine domain chapters now cover the complete operational loop in local chapter terms.

What remains unvalidated is whether the full set of transitions forms a distinct and empirically defensible organisation-level capability rather than a useful integrative framework assembled from adjacent research traditions.

### 5.2 Transition Integrity

Each transition should eventually be tested for:

- source visibility;
- accepted output and input contract;
- preservation of context, evidence and uncertainty;
- legitimate authority;
- failure detectability;
- reconstructability;
- dependence on one heroic actor;
- and responsiveness to later feedback.

These are candidate Connection Quality dimensions, not a final scale.

---

## 6. Source Process Trace

The nine chapters contain 103 explicit process stages.

The machine-readable process register distinguishes:

- **OWNED** — inside the chapter’s semantic ownership;
- **FORWARD_LINK** — included in the source chapter to show continuity but owned substantively by a later chapter;
- **HANDOFF_OUT** — the explicit transfer into the next capability or connective mechanism.

This distinction resolves a development-stage overlap identified by OI-BOK-SYN-001. For example:

- OI-BOK-001 owns occurrence through attention, not the full production of orientation;
- OI-BOK-004 owns the authorised decision, not complete implementation and consequence review;
- OI-BOK-005 owns dependency coordination, not the full reliability model of execution;
- OI-BOK-007 owns evaluative feedback, not durable organisational learning;
- OI-BOK-008 owns learning, not the complete capability change owned by OI-BOK-009.

The complete 103-row process-stage register accompanies this document.

---

## 7. Proposition Trace

All 182 propositions have been connected to:

- one or more source process stages;
- at least one evidence anchor;
- preferred glossary terms;
- relevant diagnostic and quality families;
- a recommended portfolio of indicator evidence roles;
- disposition;
- and unresolved validation questions.

### 7.1 Evidence-Class Distribution

| Evidence class | Proposition count |
|---|---:|
| Direct literature anchor | 79 |
| Source-grounded synthesis | 50 |
| Emerging AI-era evidence | 26 |
| Project OI integrative extension | 27 |

### 7.2 Process Mapping Boundary

The proposition-to-process-stage field is a manual semantic crosswalk.

It means:

> This proposition most directly governs or explains these process stages.

It does not mean:

> The proposition was empirically tested at each mapped stage.

### 7.3 Diagnostic and Quality Relevance

Diagnostic and quality families are linked through:

- proposition glossary terms;
- proposition cluster membership;
- proposition wording;
- and chapter ownership.

They indicate where a proposition should be challenged and what kind of evidence may be relevant. They are not one-to-one operationalisations.

### 7.4 RI-03 Decision-Effectiveness Qualifications

**RI-03 editorial qualification, 28 December 2026.** The following notes supplement the preserved source propositions. They do not replace their wording, evidence classes, confidence entries, validation codes or stable identifiers. A retained historical confidence label is not a new RI-03 evidence rating.

**OI-PROP-DEC-006.** RI-03 distinguishes process quality, decision-time reasonableness, implementation, realised consequences and revision. Adjacent organisational associations and bounded group experiments support investigating particular mechanisms; they do not establish the incremental validity or causal effect of the OIBOK architecture. Greater information exchange did not demonstrate a decision-quality benefit in the inspected advocacy experiment.

**Evidence role:** Adjacent organisational mechanisms, bounded group experiment and research-design interpretation; no direct OIBOK validation. Source records: RI-03 M003, M011, M051, M054; reviewed original methods and selected results with limitations.

**OI-PROP-DEC-014.** RI-03 requires preservation of decision-time information and a justified criterion reference. Outcome knowledge, shared content and shared assessors can contaminate evaluation; concealment of later results alone does not ensure criterion independence. Outcome-bias findings vary by task and judgement. Reasonable AI reliance given available evidence and realised correctness remain distinct.

**Evidence role:** Bounded individual experiments and replications, decision-theoretic methods and candidate measurement guidance; no direct organisational outcome validation. Source records: RI-03 BA023, BA025, BA032, BA075; task- and judgement-specific results retained.

The [RI-03 evidence review](/research/ri03-review/) and its source guide link the original reports. The [candidate criteria](/research/ri03-criteria/) and [proposed study](/research/ri03-study/) state what remains to be tested. The [publication record](/research/ri03-publication-record/) documents the accepted scope. The same notes are carried in additive fields in the [TRACE v0.4 proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.4.csv).

---

### 7.5 RI-04 Performance-Research Qualifications

**RI-04 editorial qualification, 28 December 2026.** These notes supplement the preserved source propositions and RI-03 qualifications. Every original statement, evidence class, confidence entry, disposition and validation code remains unchanged. A citation or a technically consistent audit does not upgrade an evidence grade. Local RI04-CL identifiers refer to the review Claim Ledger and do not become permanent OIBOK propositions.

The evidence trace uses the v0.1 review package, now presented in the v0.2 publication narrative. Individual source versions and access depths remain those in the appraisal register. Full-text, abstract-only and working-paper evidence are not interchangeable; related reports, follow-ups and possibly overlapping samples are not independent replications.

**OI-PROP-DEC-006.** Preserve the distinction between observed decision practices, implementation and later performance. The inspected adjacent acquisition evidence does not establish a prospective causal pathway or OIBOK's additional predictive value.

**Evidence role and claim trace:** Bounded direct evidence map, adjacent organisational association and methodological caution. Claims: RI04-CL02, RI04-CL08, RI04-CL10. Source records: RI04-D-S01, RI04-D-S02, RI04-D-S03, RI04-D-S04, RI04-D-S09, RI04-D-S10, RI04-D-S11, RI04-M01, RI04-M05, RI04-M16, MECH-P05, RI04-M14, RI04-M18.

**Report/sample lineage:** MECH-P05 is the same Lou report used as RI-03 M054, not a second independent result; retrospective process reports remain distinct from later archival criteria.

**Permitted inference:** Investigate specified pathways and rival explanations; no general OIBOK causal or predictive validation.

**OI-PROP-DEC-014.** Fix decision-time evidence and the later performance criterion separately. Outcome knowledge, shared content and source dependence require distinct checks; masking outcomes alone does not establish independence.

**Evidence role and claim trace:** Methodological synthesis and candidate measurement proposal. Claims: RI04-CL07, RI04-CL08, RI04-CL11. Source records: RI04-D-S04, I10, RI04-M08, RI04-M09, RI04-M10, RI04-M18, RI04-M01, RI04-M05, RI04-M16, MECH-P05, RI04-M02, RI04-M03, RI04-M04.

**Report/sample lineage:** The reused acquisition report is RI-03 M054 / RI-04 MECH-P05; methodological contributions and claim-limited direct records are not independent organisational trials.

**Permitted inference:** Separate decision-time reasonableness, implementation and consequences; no retrospective inference that success proves process quality.

**OI-PROP-EVL-002.** Specify purpose, affected parties, organisational boundary, unit, eligible population and period before judging improvement. RI-04's four domains organise separate criteria and are not validated subscales or an overall score.

**Evidence role and claim trace:** Methodological synthesis and explicitly normative choice of relevant purposes and perspectives. Claims: RI04-CL01, RI04-CL11. Source records: RI04-M02, RI04-M03, RI04-M06, RI04-M07, RI04-M04, RI04-M08, RI04-M09, RI04-M10.

**Report/sample lineage:** Hamann 2013 and 2021 records (RI04-M06/M07) use overlapping firm data. Their economic dimensions do not validate RI-04's proposed domain arrangement.

**Permitted inference:** A declared performance profile with visible disagreements; no universal weights, threshold or inference that one domain substitutes for another.

**OI-PROP-EVL-006.** Retain a specified intervention, comparator and identification assumptions. A practice-bundle trial estimates the bundle under its study conditions; more repeated records do not replace independent allocation units.

**Evidence role and claim trace:** Causal evidence within a specified intervention setting plus methodological and study-design requirements. Claims: RI04-CL04, RI04-CL08, RI04-CL12. Source records: I01, I11, RI04-M01, RI04-M05, RI04-M16, MECH-P05, RI04-M12.

**Report/sample lineage:** I01 and I11 belong to one Indian-textile trial lineage. I01 has 17 firms and material small-cluster uncertainty; I11's final abstract and inspected 2018 working-paper methods have different access/version roles.

**Permitted inference:** Bound the intervention claim, retain implementation and spillovers, and distinguish directly observed outcomes from imputation; no component-by-component or universal OIBOK effect.

**OI-PROP-EVL-009.** Report benefits, costs, quality and missing perspectives by relevant recipient and staff groups. A favourable workflow or staff average can coexist with unestablished recipient benefit or burdens elsewhere.

**Evidence role and claim trace:** Workflow evidence, contrary longitudinal association and candidate distribution/burden specification. Claims: RI04-CL05, RI04-CL06, RI04-CL11. Source records: I09, I06, RI04-M04, RI04-M12, RI04-D-S06, RI04-M02, RI04-M03, RI04-M08, RI04-M09, RI04-M10.

**Report/sample lineage:** The 160-trust longitudinal NHS report (RI04-M12) may overlap the 127-trust 2008 direct-lane population (RI04-D-S06). Customer-support agents and startup firms are different study denominators.

**Permitted inference:** Keep recipient results, staff results and organisational value separate; no universal causal null, equivalence finding or pooled stakeholder benefit.

**OI-PROP-EVL-011.** Audit substantive criterion content, eligibility, denominators and observation changes. Another source, document or assessor does not repair a performance measure that repeats the capability definition.

**Evidence role and claim trace:** Methodological synthesis and proposed performance-card requirements. Claims: RI04-CL07, RI04-CL11. Source records: RI04-D-S04, I10, RI04-M08, RI04-M09, RI04-M10, RI04-M18, RI04-M02, RI04-M03, RI04-M04.

**Report/sample lineage:** Access-limited or shared-content direct records support only their appraised claims. The methodological source records are not new OIBOK field observations.

**Permitted inference:** Preserve absent, present or unresolved overlap and distinct missingness states; revise or withdraw independent-validation claims when shared outcome content remains.

**OI-PROP-EVL-020.** An AI workflow productivity result requires further evidence about quality, costs, redeployment, distribution and persistence before supporting firm-level financial or mission value.

**Evidence role and claim trace:** Bounded human-AI workflow and firm-intervention evidence with an explicit level-of-inference requirement. Claims: RI04-CL05, RI04-CL11. Source records: I09, I06, RI04-M04, RI04-M02, RI04-M03, RI04-M08, RI04-M09, RI04-M10.

**Report/sample lineage:** I09 is the final published customer-support report with non-random rollout; I06 is a working-paper startup experiment. Their exposures, units and populations cannot be combined as one effect.

**Permitted inference:** Distinguish time released, capacity available, capacity actually redeployed and realised cash or mission benefit; preserve source version and horizon.

**OI-PROP-EVL-023.** Specify later outcomes and references before inspecting them, preserving the earlier evidence cutoff. Retain eligible intake, unfinished work and changed detection rather than evaluating only completed or conveniently documented cases.

**Evidence role and claim trace:** Methodological synthesis and prospective evaluation proposal. Claims: RI04-CL08, RI04-CL11, RI04-CL12. Source records: RI04-M01, RI04-M05, RI04-M16, MECH-P05, RI04-M02, RI04-M03, RI04-M04, RI04-M08, RI04-M09, RI04-M10, I01, RI04-M12.

**Report/sample lineage:** Multiple waves and linked reports provide temporal information, not automatically independent samples or identified causal effects. Baseline and later observations remain linked to the same units.

**Permitted inference:** Label descriptive, associational, predictive, causal and normative uses separately; test prediction on reserved units or periods with inputs available at the prediction point.

**OI-PROP-LRN-024.** Observe later opportunities, actual reuse, transfer and maintained results separately. Stored lessons and retained routines are insufficient evidence of persistent performance under ordinary support.

**Evidence role and claim trace:** Context-specific learning/persistence evidence and proposed follow-up criteria. Claims: RI04-CL09, RI04-CL11. Source records: MECH-ARG, MECH-DIMILIA, I11, RI04-M02, RI04-M03, RI04-M04, RI04-M08, RI04-M09, RI04-M10.

**Report/sample lineage:** I11 is a follow-up of I01, not an independent replication. Its inspected working-paper methods use proxy/imputation; MECH-ARG and MECH-DIMILIA retain their setting and level limits.

**Permitted inference:** Investigate persistence with explicit opportunity and support conditions; no universal decay rate or conversion of a pending check into an observed result.

**OI-PROP-ADP-003.** The bounded review does not establish independent organisation-level performance effects of an OIBOK-defined intervention. Capability, later performance and additional predictive usefulness remain separate empirical questions.

**Evidence role and claim trace:** Bounded evidence-map finding and open empirical questions. Claims: RI04-CL02, RI04-CL09, RI04-CL10. Source records: RI04-D-S01, RI04-D-S02, RI04-D-S03, RI04-D-S04, RI04-D-S09, RI04-D-S10, RI04-D-S11, MECH-ARG, MECH-DIMILIA, I11, RI04-M14, RI04-M18.

**Report/sample lineage:** Direct records include individual endpoints, related reports and access-limited mappings; 54 appraisal records are not 54 independent organisational samples.

**Permitted inference:** Non-establishment in inspected reports is not proof of no relationship; compare independent later criteria and simpler explanations before claiming added OIBOK value.

**OI-PROP-ADP-020.** More change or more intense practice does not imply a universal performance gain. Adjacent relationships can differ by context, intensity, criterion and horizon, and change may disrupt other work.

**Evidence role and claim trace:** Conditional adjacent associations and candidate adaptation/persistence criteria. Claims: RI04-CL03, RI04-CL09, RI04-CL11. Source records: MECH-P01, MECH-P02, MECH-WIL, MECH-SCHILKE, MECH-GIROD, MECH-PU, RI04-M19, MECH-ARG, MECH-DIMILIA, I11, RI04-M02, RI04-M03, RI04-M04, RI04-M08, RI04-M09, RI04-M10.

**Report/sample lineage:** The source set mixes abstract-limited syntheses with more closely inspected studies. Primary studies inside a synthesis cannot be counted again as independent confirmation.

**Permitted inference:** Use specified continuity, recovery and later-use criteria with costs and uncertainty; no universal optimum, linear target or causal OIBOK effect.

Read the [RI-04 review](/research/ri-04/review/), [performance specification](/research/ri-04/performance-specification/), [proposed study](/research/ri-04/study-design/) and [publication record](/research/ri-04/publication-record/). The same qualifications, source IDs, version scope and lineage are carried in the [TRACE v0.5 proposition matrix](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.5.csv). No proposition is empirically validated by this integration.

---

## 8. Construct Trace

The proposition register uses 47 glossary terms.

The construct trace register records, for each term:

- preferred definition;
- semantic owner;
- glossary status;
- source section;
- proposition count;
- proposition IDs;
- source chapters;
- transformations;
- and capability positions.

This enables Chapter 10 to distinguish:

- central constructs used throughout the model;
- domain-local constructs;
- technical analogies;
- and Project OI working terms requiring adversarial review.

High proposition frequency does not establish construct centrality or validity. It may also indicate broad wording or overuse.

---

## 9. Diagnostic Trace

The trace uses the 25 diagnostic families established provisionally by OI-BOK-DIAG-001:

```text
F01 Signal visibility and attention allocation
F02 Purpose, framing and relevance
F03 Context, scope and temporal fit
F04 Evidence, provenance and epistemic integrity
F05 Knowledge and expertise availability
F06 Authority, legitimacy, accountability and ownership
F07 Voice, dissent, relational safety and human judgement
F08 Decision commitment, escalation and action translation
F09 Dependencies, roles, shared state and resource coordination
F10 Handoffs, interfaces and boundary translation
F11 Operational readiness, state, completion and external effects
F12 Reliability, safety, capacity, containment and recovery
F13 Exceptions, workarounds, drift and organisational debt
F14 Outcome definition, stakeholder coverage and unintended consequence
F15 Causal inference, attribution and contribution
F16 Measurement validity, metric reactivity and gaming
F17 Evaluation governance, timeliness and use
F18 Memory selection, retention, retrieval and supersession
F19 Reflection, lesson formation and learning persistence
F20 Capability configuration, ownership and institutionalisation
F21 Transfer, scaling, exploration and path dependence
F22 Capability maintenance, retirement and adaptation coherence
F23 Human–AI role, reliance and capability effects
F24 AI/Agent identity, authority, context, tools and execution
F25 Transition integrity and closure of the OI loop
```

F25 is the principal cross-chapter family. It should not absorb every local failure. It concerns the integrity of conversion among capabilities.

---

## 10. Quality Trace

The trace uses 16 higher-order quality families:

```text
Q01 Purpose, relevance and scope
Q02 Epistemic integrity, evidence and provenance
Q03 Temporal integrity, currentness and timeliness
Q04 Availability, accessibility and capacity
Q05 Authority, legitimacy, accountability and governance
Q06 Decision, deliberation and commitment quality
Q07 Clarity, interpretability and common understanding
Q08 Coordination, interface, handoff and integration
Q09 Operational correctness, reliability, safety and recovery
Q10 Outcome, evaluation and measurement quality
Q11 Memory, reflection, learning and persistence
Q12 Capability configuration, lifecycle and adaptation
Q13 Contestability, fairness and relational quality
Q14 Traceability, transparency and reconstructability
Q15 Efficiency, proportionality and sustainability
Q16 Human–AI role and automation integrity
```

A higher-order family permits comparison across chapters without erasing the local object being evaluated.

For example, **Reliability** in execution and **Capability Reliability** in adaptation remain different source dimensions within related families.

---

### 10.1 Chapter Family Crosswalk Convention — RI02-BC11

**Editorial decision, 28 December 2026:** In the v0.3 working chapter register, `quality_families` is the union of the chapter's source quality-dimension family memberships and semantic-indicator family memberships. This is a relevance crosswalk, not a list of additional source dimensions or a validated measurement mapping. The convention is adopted explicitly in this working edition; it is not asserted to have been fully specified in the historical v0.2 documentation.

The decision is supported by the baseline pattern: the other eight chapter rows already equal this union. For Sense, `OI-IND-SEN-023` (“unresolved signals retain ownership”) is classified Q12, while none of the eight Sense quality dimensions belongs to Q12. Q12 is therefore **indicator-linked only**. Adding it to the chapter relevance field creates no ninth Sense quality and leaves the total at 205.

The original CSV fields and JSON keys are retained. Additive fields make the convention inspectable:

- `quality_dimension_families`: families of the chapter's source quality dimensions;
- `indicator_quality_families`: families of its semantic indicators;
- `indicator_only_quality_families`: indicator-linked families without a source quality dimension in that chapter;
- `quality_family_mapping_convention` and `quality_family_mapping_date`: the interpretation and date of this editorial metadata.

This resolution is separate from the ten confirmed RI-02 editorial corrections. It changes no indicator classification, proposition wording, proposition-level semantic mapping, capability or empirical status.

---

## 11. Indicator Evidence Roles

The trace recommends evidence portfolios using eight roles:

```text
DCE  Direct capability-behaviour evidence
PCE  Process, mechanism or control evidence
TCE  Transition, handoff or connection evidence
ENC  Enabling-condition evidence
GVE  Governance, authority or accountability evidence
OCE  Outcome or consequence evidence
RSE  Risk, weakness or failure-signal evidence
LAE  Learning, persistence or adaptation evidence
```

### 11.1 Minimum Portfolio Principle

A future material OI assessment should ordinarily include evidence from several roles.

A defensible portfolio may contain:

```text
Enabling conditions
        +
Process and control evidence
        +
Transition evidence
        +
Governance evidence
        +
Direct capability behaviour
        +
Outcome evidence
        +
Risk signals
        +
Learning and adaptation evidence
```

The exact portfolio should be proportionate to the claim and context.

### 11.2 Weak-Proxy Guardrail

The following should not be treated as standalone evidence of OI:

- information volume;
- document count;
- search usage;
- completed expert profiles;
- decision speed;
- meeting frequency;
- task completion;
- uptime;
- output volume;
- recorded lessons;
- training completion;
- AI benchmark performance;
- model access;
- or Agent count.

---

## 12. Unresolved Validation Questions

| Code | Question |
|---|---|
| V1 | Are the construct boundary and preferred terminology distinct, coherent and glossary-aligned? |
| V2 | Is the proposition consistent with adjacent chapters and the integrity of the OI transitions? |
| V3 | Is the organisational unit and level of analysis explicit and defensible? |
| V4 | Is the proposed mechanism, temporal order or causal interpretation supported and properly bounded? |
| V5 | Are AI- and technology-dependent claims current, versioned, task-specific and setting-qualified? |
| V6 | Can the construct be operationalised without substituting a weak proxy or creating circular measurement? |
| V7 | Are purpose, governance, ethics, power, accountability and responsible-use implications addressed? |
| V8 | Does the proposition hold empirically across relevant organisations, including SMB settings? |

All 182 propositions retain V8 because the BOK remains a literature-grounded synthesis rather than a field-validated organisation-level theory.

AI-era propositions additionally require V5 where model, provider, task and interface change may invalidate the claim.

---

## 13. Coverage Result

### 13.1 Complete Provisional Trace

Every working proposition is linked to:

- chapter and integrated stage;
- owned glossary terms;
- source process stage;
- evidence anchor;
- diagnostic family;
- quality family;
- evidence role;
- validation question;
- and disposition.

### 13.2 No Empirical Closure

The trace does not resolve:

- whether Organisational Intelligence is sufficiently distinct from adjacent constructs;
- whether the six-capability architecture is the most parsimonious model;
- whether Connection Quality is a distinct higher-order construct;
- whether the operational levels and units of analysis are coherent;
- whether the proposed indicators are measurable and non-circular;
- or whether the model generalises across SMBs, public organisations and large enterprises.

### 13.3 Known Source Gaps

The trace preserves these material gaps:

1. The original Chapter 1 v0.1 source-section gap has an explicit synthesis disposition: eight Sense dimensions were introduced in v0.2 and retained in v0.3. Their coverage, interpretability and empirical measurement properties remain open.
2. Organisational Orientation has no standalone chapter and must be integrated carefully in OI-BOK-010.
3. Connection Quality is supported through cross-chapter synthesis rather than an established literature stream under that name.
4. AI-era propositions remain more time- and setting-sensitive than most foundational propositions.
5. The current indicator set is a candidate evidence inventory, not a validated assessment instrument.
6. Cross-cutting purpose, ethics, power, legitimacy and governance remain distributed and require Chapter 10 integration.

---

## 14. Implications for OI-BOK-010

Chapter 10 should use this trace to produce a smaller integrated theory rather than repeat the nine chapters.

It should:

1. define the complete OI construct and its unit of analysis;
2. retain Orient, Coordinate and Improve;
3. retain Sense, Know, Choose, Mobilise, Learn and Adapt;
4. explain Contextualise, Orientation and Outcome–Feedback as connective mechanisms or states;
5. define Connection Quality cautiously and show its evidence basis;
6. present a concise higher-order proposition set supported by the 182-proposition register;
7. distinguish direct capability evidence from enabling conditions and outcomes;
8. integrate purpose, governance, ethics, power, accountability and responsible human–AI participation;
9. state counterexamples and construct boundaries;
10. and preserve the unresolved questions that belong in OI-BOK-OPEN-001 and the final adversarial review.

---

## 15. Machine-Readable Artefacts

The current v0.5 working inventories retain all earlier fields, values and stable IDs, including the RI-02 family provenance and RI-03 qualifications. Additive RI-04 fields qualify 11 existing propositions with the review claim, source records, report-version scope, sample lineage and permitted inference. Blank RI-04 fields mean no note in this update stream. Row counts remain 11 integrated stages, nine chapters, 103 process stages, 14 transitions, 47 constructs and 182 proposition traces.

- [Project-OI-BOK-TRACE-001-Integrated-Stage-Register-v0.5.csv](/downloads/research/Project-OI-BOK-TRACE-001-Integrated-Stage-Register-v0.5.csv)
- [Project-OI-BOK-TRACE-001-Chapter-Trace-Register-v0.5.csv](/downloads/research/Project-OI-BOK-TRACE-001-Chapter-Trace-Register-v0.5.csv)
- [Project-OI-BOK-TRACE-001-Process-Stage-Register-v0.5.csv](/downloads/research/Project-OI-BOK-TRACE-001-Process-Stage-Register-v0.5.csv)
- [Project-OI-BOK-TRACE-001-Transition-Register-v0.5.csv](/downloads/research/Project-OI-BOK-TRACE-001-Transition-Register-v0.5.csv)
- [Project-OI-BOK-TRACE-001-Construct-Trace-Register-v0.5.csv](/downloads/research/Project-OI-BOK-TRACE-001-Construct-Trace-Register-v0.5.csv)
- [Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.5.csv](/downloads/research/Project-OI-BOK-TRACE-001-Proposition-Trace-Matrix-v0.5.csv)
- [Project-OI-BOK-TRACE-001-Complete-Register-v0.5.json](/downloads/research/Project-OI-BOK-TRACE-001-Complete-Register-v0.5.json)

Historical v0.2 files remain in the preserved research release 1.0 archive. The complete JSON identifies the working edition and documents RI02-BC11 as an editorial convention, not an empirical finding.

---

## 16. Historical First-Release Workflow

The traceability system has been regenerated against the corrected source set. The next release step is:

> **OI-BOK-RELEASE-001 — Body of Knowledge Completion Record**

It should distinguish:

- construct and boundary questions;
- empirical and causal questions;
- measurement and operationalisation questions;
- governance, ethics and power questions;
- AI-era and technology-sensitive questions;
- and future field and SMB research requirements.

The blog, product-implication, implementation-pattern and architecture-reconciliation workstreams remain paused.

---

## 17. Editorial Guardrail

> **Traceability should make the evidential and conceptual chain inspectable without creating false precision. A source proposition linked to a process, diagnostic family, quality family or indicator role remains a working claim requiring boundary, causal, measurement, governance and field validation.**
