# OIBOK RI-02: Candidate Assessment Specification

**Version:** 0.2  
**Date:** 28 December 2026  
**Status:** Published working research edition, 28 December 2026.  
**Research status:** Working research specification, phases A-C. Proposed observations and assessor instructions; no field pilot, reliability estimate, measurement validation or organisational score has been produced.  
**Preparation:** AI-assisted research and editorial synthesis. Independent human methodological review and peer review remain outstanding.  
**Baseline:** The RI-02 protocol declares OIBOK commit `496a9047466bd66bb144ff8f4a3cc351bc8220c2`. The companion baseline audit fingerprints inspected inputs and reconciles the quality inventory to 205 distinct source records.  
**Intended next use:** Expert and intended-user review, followed by a separately authorised feasibility and assessor study. This is a published candidate research specification, not a certification instrument, performance appraisal or empirically validated assessment.  
**Edition provenance:** The observation cards, evidence states, assessor instructions and fictional example are unchanged from v0.1; publication does not supply validation evidence.

## 1. Purpose and permissible interpretation

This specification describes a **bounded episode evidence profile**: an inspectable account of what a defined organisational system did with a material signal, decision, handoff, execution result and subsequent learning opportunity. Its immediate purpose is to test whether a small set of OIBOK-informed observations can be elicited, located, interpreted and independently coded with acceptable burden. It does not estimate a general quantity called organisational intelligence.

The intended statement is: “Within this named workflow, period and set of eligible episodes, these observations are supported, contradicted or unresolved by these sources, with these limits.” The intended practical use is to identify a specific issue for further inquiry or improvement and to improve the assessment procedure. Broader ranking, procurement thresholds, staff selection, incentives and causal claims require evidence not supplied here. An assessment's validity concerns its interpretation and use; a useful interpretation in one setting does not validate every other use. [M1]

OIBOK already supplies the bounded-unit requirement, evidence portfolios, episode examples, counterexamples, measurement cautions and a testing architecture. This specification operationalises selected parts of that existing architecture for review. It does not claim to introduce them. The main source is Chapter 10 v0.4 §§7, 19, 21, 23-25 and 29, read with DIAG §§12-16 and OPEN questions **OI-OPEN-IQ-001, 004, 005, 006, 009, 010, 011, 012, 013, 014 and 028**. These are existing OIBOK synthesis commitments, not empirical proof that the present codebook works. [O1-O3]

## 2. Boundary, unit and episode contract

Before requesting evidence, the assessment lead completes a one-page contract with the responsible workflow owner and an affected-user representative where feasible. Record the following separately:

| Field | Required entry |
| --- | --- |
| Intended use | The specific inquiry or improvement decision; who will use the profile and what it cannot decide. |
| Focal system | Named workflow, team or operating unit; organisational boundary; relevant partner interfaces; governance and feedback owner. |
| Purpose and response class | What the system is expected to accomplish, for whom and under which constraints. |
| Actors and authority | Roles that detect, interpret, decide, receive, execute, evaluate and maintain capability; rights and escalation boundaries. |
| Episode start and end | Observable trigger and terminal condition. Define abandoned, rejected, transferred, unresolved and recurring cases in advance. |
| Observation window | Entry period, useful response window, expected outcome lag and learning follow-up period, with reasons grounded in the workflow. |
| Eligibility and selection | Consecutive eligible episodes or another explicit sampling rule; exclusions with reasons; access restrictions; relevant routine and exceptional conditions. |
| Persistence claim | Whether the proposed inference concerns one enactment, repeated enactment, transfer or survival across time/turnover. |
| Stakeholder boundary | Whose benefit, burden, access and voice are material, including people who may not appear in the normal reporting system. |
| AI condition | Where AI enters; provider/model/version where identifiable; automation and approval boundaries; availability of human or alternative support. |

The **observation unit** is an assertion about an opportunity within an episode. The **episode** is the linked organisational event or response trajectory. The **focal system** is the bounded workflow or unit whose activity is being examined. A respondent is an evidence source, not automatically the observation unit or a representative of the organisation. A source artifact can support several assertions without becoming several independent observations.

Do not average individual opinions into an organisational score. A later study must specify whether it seeks shared perceptions, a distribution of perspectives, collective behaviour or a system property, and justify the relevant composition model. Disagreement may be substantive evidence rather than noise to remove. [M3] The present profile reports selected episodes with their selection limits; it does not generalise them automatically to the whole enterprise.

## 3. What is existing and what is proposed

The baseline contains 437 failure-mode records, 205 quality-dimension records, 97 indicator groups and 253 semantic indicators. These are an indexed synthesis, not 205 established survey items or interchangeable traits. The eight Sense additions are explicitly labelled synthesis. Chapter 10's 16 integrated quality families and six operational capabilities have not thereby become a validated latent model. Contextualise remains a connective mechanism. [O1, O2, O4]

The eight observation cards below are **new RI-02 proposals** selected to cover a traceable sequence, including handoffs and a later-use requirement, while keeping the first feasibility exercise manageable. Their mappings use existing stable OIBOK IDs. The labels **RI02-O1 to RI02-O8 are local specification labels**, not permanent OIBOK proposition, quality or indicator IDs. Selection does not imply that omitted criteria are unimportant or that these eight observations exhaust any capability.

These observations are not presumed reflective indicators of one latent OI factor, nor a justified formative index. Such alternatives make different assumptions about interchangeability, covariation and the consequences of dropping indicators. Their suitability needs argument and evidence before a model is fitted. [M2] There is no item sum, capability percentage, maturity level, weighted index or overall OI score in this specification.

## 4. Candidate observation cards

For each card, bind the observation to a specific opportunity and rule **before inspecting its outcome where possible**. Record distinct facets separately. For example, evidence of a recorded receipt cannot compensate for absent receiving responsibility. An assessor must not collapse several facets into an unexplained “good” judgement.

| Local card and proposed observation | Existing OIBOK anchors | Evidence to seek and assessor instruction | Counterevidence or interpretive limit |
| --- | --- | --- | --- |
| **RI02-O1: A material signal reached the responsible recipient within its useful window.** Record receipt and elapsed time separately from whether the signal ultimately proved consequential. | OI-QUAL-SEN-003 Timeliness; OI-QUAL-SEN-005 Routing Clarity; OI-QUAL-SEN-008 Follow-Through Into Contextualisation; OI-IND-SEN-023 unresolved signals retain ownership. | Identify the original trigger, the justified useful window, routing event and receiving actor. Link the recipient's subsequent acknowledgement or use. Prefer an event trace corroborated by the recipient; retain retrospective accounts as such. Principal role: TCE, supported by PCE. | A sent message, dashboard alert or alert count does not show receipt or useful attention. A sensible later outcome does not establish timely routing. Unresolved signals may legitimately remain open if ownership and review are maintained. |
| **RI02-O2: Context and knowledge used at the decision point retained inspectable source, time and uncertainty.** Code each of those facets. | OI-QUAL-CTX-004 Provenance; OI-QUAL-CTX-005 Freshness; OI-QUAL-CTX-007 Consistency; OI-QUAL-KNW-006 Calibration; OI-IND-CTX-011 rationale survives handoffs. | Reconstruct what the decision-maker could access at that time, not only the current document. Record source/version, relevant time, material disagreement and uncertainty visible to the recipient. Principal roles: PCE and TCE. | A later corrected record is not evidence that the correction was available earlier. A source citation does not establish truth. Old information may remain fit for purpose; assess it against the declared decision context. |
| **RI02-O3: The effective decision can be connected to an authorised decision-maker and an inspectable rationale.** Code authority and reconstructability separately. | OI-QUAL-DEC-003 Authority; OI-QUAL-DEC-005 Evidence Integrity; OI-QUAL-DEC-013 Traceability; OI-QUAL-DEC-014 Contestability. | Link the effective decision, its governing rights and actual rationale. Identify the available challenge route and any recorded challenge, rather than inferring it from a policy alone. Principal roles: GVE and PCE. | Approval stamps or a policy document alone do not show that the relevant authority was exercised or that challenge was usable. A profitable decision can still lack appropriate authority. |
| **RI02-O4: A material handoff preserved receiving responsibility and acceptance of the relevant input.** Code responsibility, usable context and acceptance separately. | OI-QUAL-COO-009 Interface Quality; OI-QUAL-COO-010 Handoff Integrity; OI-QUAL-COO-021 Traceability; OI-IND-COO-013 receiving acceptance is recorded. | Select a defined dependency and examine sender and receiver evidence. Identify the input, required context, recipient, acceptance/rejection condition and unresolved exception owner. Record task interdependence separately as a context variable. Principal role: TCE. | Sending, uploading or marking complete does not establish acceptance or use. A receiver can reject an unsuitable input legitimately. More handoffs are not inherently better. |
| **RI02-O5: A terminal execution status is checked against actual effect and acceptance.** Keep state evidence and effect evidence separate. | OI-QUAL-EXE-024 Completion Integrity; OI-QUAL-COO-008 Shared-State Integrity. | Trace the final system status to a task-specific verification of actual effect and, where required, receiving acceptance. Specify whether the effect is an immediate operational output or a later stakeholder outcome. Principal role: DCE, supported by PCE/TCE. | A green status, tool return or closed ticket is not sufficient evidence of actual effect. An absent confirmation record can contradict a recording requirement without proving that the physical action never occurred. |
| **RI02-O6: The feedback package preserves what happened, its uncertainty and material stakeholder differences.** Record coverage rather than whether results look favourable. | OI-QUAL-EVL-003 Stakeholder Coverage; OI-QUAL-EVL-004 Distributional Visibility; OI-QUAL-EVL-015 Feedback Completeness; OI-IND-EVL-029 evaluation package includes purpose, expectation, implementation, outcome, uncertainty and unresolved question. | Examine how observations were obtained, whose consequences are represented, who is absent, the denominator and time window. Separate the presence and integrity of an evaluation process from actual outcome values. Principal roles: PCE/TCE; attach OCE and RSE as separate evidence records. | A selected success story or organisation-wide average may hide affected groups and negative effects. A satisfaction answer from a person who cannot observe the outcome is a perception, not outcome verification. |
| **RI02-O7: A prior lesson can be traced to a later decision, workflow or action.** | OI-QUAL-LRN-026 Application; OI-QUAL-LRN-027 Persistence; OI-IND-LRN-018 identified/recorded/disseminated/applied/retained states are distinguishable; OI-IND-LRN-022 later decisions, Workflows or actions link to prior learning. | Link an original episode, the retained lesson with scope and uncertainty, and a later eligible use. Ask how the later action differed and seek competing explanations. Principal role: LAE, supported by TCE. | A repository, workshop, lesson document or intention to change does not demonstrate application. Similar later action alone does not establish that the lesson caused it. If no later opportunity has occurred, code that limit explicitly. |
| **RI02-O8: Claimed capability is demonstrated on a later representative occasion, transfer or recovery opportunity.** The chosen opportunity must match the particular claim. | OI-QUAL-ADP-018 Transferability; OI-QUAL-ADP-021 Resilience; OI-QUAL-ADP-033 AI Human-Capability Balance; OI-QUAL-ADP-035 Adaptation Evidence; OI-IND-ADP-010 later use can be observed; OI-IND-ADP-035 capability change can be traced to later organisational response. | State which retention/transfer/recovery claim is tested, under what representative conditions and with what legitimate support. Compare the later enactment with the declared requirement and document changes in resources, tasks and personnel. Principal roles: LAE/DCE; later performance may instead be the outcome in a specific hypothesis test. | Training attendance, possession of a tool or successful work by one exceptional person does not establish distributed retained capability. One later episode cannot establish broad resilience. Do not remove essential safeguards or force unaided work merely to create a test. |

The card-to-source relationship is a **conceptual crosswalk**. It has not been empirically validated. Existing criteria retain their original scope; RI-02 adds observations, opportunity rules and evidence handling, not new findings about their validity.

## 5. Evidence records, roles and source dependence

Create one evidence record per distinguishable source/version or observation. Assign an immutable local evidence ID. Record source owner/role, original creation time, event time, acquisition time, source location and permission boundary, version or hash where appropriate, collector, exact inspected location, transformation/redaction, and whether it is direct observation, contemporaneous record, retrospective report or analyst interpretation. Preserve the original and any transformed version separately within authorised retention arrangements. Record AI-produced summaries as derived material and link their originals; a summary does not become an independent corroborating source.

Use OIBOK's evidence-role vocabulary:

| Role | What it contributes here |
| --- | --- |
| DCE  -  direct capability-behaviour evidence | An observed enactment; its representativeness still needs examination. |
| PCE  -  process, mechanism or control evidence | How a process or control operated; distinguish design from actual operation. |
| TCE  -  transition, handoff or connection evidence | Sending, receiving and use across an interface. |
| ENC  -  enabling-condition evidence | Resources or conditions that may permit enactment; not enactment itself. |
| GVE  -  governance, authority or responsibility evidence | Rights, actual authorisation, explanation and challenge. |
| OCE  -  outcome or performance evidence | Consequences; keep their values distinct from baseline capability evidence. |
| RSE  -  risk-signal or failure evidence | Possible weakness requiring bounded interpretation and alternative explanations. |
| LAE  -  learning, persistence or adaptation evidence | Changed or retained later enactment, with its temporal link. |

These are source functions, not eight numerical subscales or an evidential ranking. A source may serve several roles but must not be counted as independent corroboration each time. Document shared owners, databases, reporting incentives and copied narratives. Two managers repeating one dashboard figure are not two independent outcome measurements. Shared sources can affect observed relationships; source or occasion separation helps but does not guarantee removal of all method bias. [M7]

For a later predictive study, declare each observation's analytic role in advance. The same datum cannot supply both a predictor and its criterion merely under different labels. For example, when testing whether baseline handoff integrity predicts later service outcomes, use earlier eligible episodes for the predictor and independently specified subsequent outcomes for the criterion. If retained capability is the outcome in RI01-H5, RI02-O8 belongs to that outcome window rather than to a contemporaneous “OI predictor” that already contains it.

## 6. Availability and judgement: preserve distinct states

Evidence availability and the judgement about the specified behaviour are separate fields. Apply availability states to each requested source or opportunity; a card may have accessible evidence, unavailable evidence and contradictory sources simultaneously.

| Availability state | Assessor rule |
| --- | --- |
| **Available** | The source or observation is accessible and sufficiently interpretable to inspect. Availability does not establish accuracy or relevance. |
| **Missing** | A relevant requested record or evidence element cannot be located after the documented search, or a responsible source confirms it was not created. State which applies. Do not infer non-performance automatically. |
| **Inaccessible** | Evidence may exist but access is barred, technically unavailable or not permitted. Record the reason and possible access-related bias; do not score it as a failure. |
| **Respondent cannot know** | This person's role, timing or visibility does not permit the requested judgement. Retain that response, seek a suitably positioned source if authorised, and do not force a neutral or favourable answer. |
| **Not applicable** | The criterion is structurally outside the agreed boundary or response class. Give a positive rationale, approved independently of whether the case looks successful. A missing handoff is not “not applicable” merely because documentation is absent. |
| **No opportunity yet / not yet observable** | The relevant event or follow-up has not occurred, or the outcome lag has not elapsed. Record censoring and a review date where feasible; do not treat this as evidence of persistence or failure. |

For each predeclared assertion/facet, code **supported**, **counterevidence**, **mixed**, or **unresolved**, and give a short source-linked rationale. “Supported” means that the available evidence supports this bounded assertion; it is not a statement that the whole capability is validated. “Counterevidence” requires evidence inconsistent with the assertion, not merely absence of a document. “Mixed” preserves materially conflicting evidence about the same assertion and period. “Unresolved” means the available material cannot determine it. These are nominal judgements, not a four-point rating scale.

Add a separate **contradiction flag** whenever material sources disagree, including when one source eventually receives greater evidential weight. Record the conflict, source timing and access, possible explanations and disposition. Do not settle it automatically by seniority, majority vote or the appearance of a system record. If apparently conflicting sources concern different times, versions or facets, split the assertions and explain the distinction.

## 7. Assessor procedure

1. **Freeze the contract and codebook.** Record version, unit, opportunity rules, sampling and data-access limits. Translate terms for the setting with source-linked definitions, recording every change. Do not silently tailor criteria after seeing favourable or unfavourable results. Transparency makes such decisions inspectable; it does not itself establish validity. [M6]
2. **Select episodes using the recorded rule.** Log every eligible episode and exclusion, including inaccessible and unresolved cases. Avoid owner-selected exemplars as the only evidence. Keep episode counts, observation opportunities and people interviewed as different denominators.
3. **Build an event chronology.** Preserve what was knowable at each point. Identify trigger, interpretation, decision, transfer, execution, feedback and any later-use opportunity. Do not force every episode to traverse all stages.
4. **Request proportionate evidence.** Start with existing authorised records and relevant actors. Ask respondents only about what they could know. Record missingness and burden, including search effort and permission barriers. A low-documentation unit may use legitimate observable routines; absence of formal paperwork is not automatically low capability.
5. **Code independently.** Where the pilot studies assessor consistency, assessors first receive the same defined evidence package and code each assertion separately without discussion. Store each original code, rationale, source set, timestamp and assessor ID. A separate evidence-acquisition exercise may study differences in what assessors retrieve; do not confound that with coding consistency on identical material.
6. **Compare and adjudicate transparently.** Retain all pre-adjudication codes unchanged. Create a separate adjudicated record with reason, additional evidence and who decided. Agreement on an adjudicated answer is not independent-rater reliability. Choose agreement/reliability estimands for the actual categorical, nested design; this specification supplies no universal threshold. [M4]
7. **Challenge explanations.** For each material finding, consider task difficulty, workload, staffing/resources, prior capability, changing policy, external conditions, reporting incentives, measurement reactivity, luck, selection and source dependence. Identify which alternatives remain unresolved rather than manufacturing a causal explanation.
8. **Return a bounded profile for factual checking.** Allow source owners and affected participants to correct factual errors or clarify access limits. Keep disagreement and an audit trail; the workflow owner does not gain a veto over substantiated counterevidence. Record revisions separately.

The assessment lead must distinguish three different issues: same-source perceptions may inflate or obscure relationships; aggregation may change a claim's level; evidence access may determine what can be observed. Adding more respondents does not automatically solve any of the three.

## 8. Profile output and minimum data structure

The output comprises the boundary contract, episode selection log, source register, observation records, conflict log and a concise narrative. Use a table of the eight cards showing observed facets, evidence references, unresolved issues and applicability. Do not add a total row that implies an overall score. An operational count such as “three of five eligible handoffs had receiving acceptance evidenced” may be reported with its exact denominator and missing cases; it is not a percentage of OI or proof of handoff quality in the wider organisation.

The minimum observation record contains:

`assessment_id; codebook_version; focal_system_id; episode_id; opportunity_id; local_card; assertion_facet; existing_OIBOK_IDs; criterion_in_context; period; eligibility; evidence_IDs; evidence_roles; availability_states; respondent_knowledge_boundary; judgement; contradiction_flag; alternative_explanations; assessor_id; pre_adjudication_timestamp; adjudication_id; limits; analytic_role`.

The event log records actual outcome values and denominators separately from the judgement table. Preserve differences in benefit, burden and voice where ethically and practically collectable. The narrative may identify a recurring issue but must state episode coverage and access limits, and must not turn the absence of a sampled failure into proof of system-wide capability.

## 9. Connection to RI-01 hypotheses and later research

The profile is compatible with RI-01's six candidates without claiming to test them merely by producing a completed form. OI-IP-009 and the full scope of OI-IP-011 remain existing working propositions; the assessment does not replace them with new permanent IDs. [O1, O5]

| RI-01 candidate | Useful proposed observations | Required extension and limit |
| --- | --- | --- |
| **H1: Incremental validity** | Baseline observations O1-O4 and appropriately defined other baseline evidence. | Compare with organisational AI capability, readiness, absorptive/dynamic capacity and credible coordination measures at compatible levels. Separate subsequent outcomes; examine added explanatory/predictive value and precision. A useful profile is not evidence of construct distinctiveness. |
| **H2: Transition integrity conditional on interdependence** | O4, linked to O1/O2/O5. | Define interdependence independently of observed failures, measure later realised outcomes, and model competing task/resources explanations. Sender-only evidence is insufficient. |
| **H3: Reciprocal coevolution** | Repeated O1-O8 profiles and AI-condition records. | Observe several occasions, distinguish changes in AI use from organisational routines and external shocks, and separate temporal ordering from causal identification. |
| **H4: Oversight calibration** | O2/O3/O5 plus explicit AI acceptance, intervention and override records. | Judge appropriate acceptance and intervention against a credible task reference, including missed problems and needless intervention. Approval or override frequency alone is not calibration. |
| **H5: Retained capability** | O7/O8 and OI-QUAL-ADP-033. | Observe later representative performance, transfer or safe recovery with declared support. Do not equate unaided work with capability in every role; specify which human or organisational capability must remain available. |
| **H6: Diversity, distribution and collective effects** | Source and voice records in O2/O3/O6; distributional outcomes logged separately. | Distinguish variety of input from actual consideration, integration and benefit. Examine who is excluded or burdened, with suitable consent and contextual denominators; no assumption that more diversity guarantees a better outcome. |

For AI episodes, add a condition record to the existing cards: the AI task and version, human/system authority, source/context provision, intervention opportunity, independent task reference where available, and fallback or exit arrangements. This is an application module, not a claim that technical model performance is equivalent to organisational AI capability.

## 10. Clearly fictional worked example

**Everything in this example is invented for illustration. It is not an observed organisation, field result or validation exercise.** “Harbour Service Unit” handles repair requests. The agreed inquiry concerns whether a dispatch handoff preserves responsibility and completion evidence. One fictional episode is followed from a request to dispatch and a later reopened case.

| Fictional evidence | Content and knowledge boundary |
| --- | --- |
| F-E1 | A request log records a material leak report at 09:10 and routing at 09:18. The predeclared useful dispatch window is two hours. |
| F-E2 | Dispatch records acceptance at 09:24, identifying the receiving role. The responsible dispatcher confirms the location detail was understood. |
| F-E3 | The work system marks the repair complete at 11:00. The record contains no inspection or customer acceptance evidence. |
| F-E4 | At 14:30 a customer reports that the leak remains. The customer's report concerns experienced conditions; it does not independently identify whether the original repair was attempted or a new fault occurred. |
| F-E5 | A manager says service quality improved over the month but cannot observe this repair or supply a denominator. Code the episode-level knowledge boundary explicitly. |
| F-E6 | A later revised dispatch instruction is available. No later eligible episode has yet occurred in the observation window. |

An assessor can support the receipt/timing facet of O1 using F-E1/F-E2 and the acceptance facet of O4 using F-E2. O5 remains unresolved or mixed depending on the precise assertion and independent checks: a system closure conflicts with the later report, but neither alone establishes the full physical sequence. Preserve the contradiction. Missing completion verification is recorded separately; it does not prove that no repair action occurred. F-E5 is not substituted for episode outcome evidence. O7 is **not yet observable**: a revised instruction documents a proposed change, not later application.

Suppose assessor A initially codes O5 “mixed” and assessor B “unresolved”. Retain both codes and their reasons before discussion. An adjudication can clarify the assertion or request permitted evidence, but its eventual consensus cannot be reported as initial agreement. No numerical reliability, capability improvement or organisation-wide score is inferred from this fictional case.

## 11. Review and pilot gates

Before field use, intended assessors and affected users should examine whether the cards are understandable, relevant, answerable from their roles, and proportionate; investigate omitted content and terminology as well as apparent agreement. Domain definition, existing-instrument review and pretesting precede claims about measurement properties. [M5]

The separate pilot protocol should specify feasible access arrangements, independent coding, the expected data structure, opportunity denominators, burden outcomes and how imprecise findings will be handled. Study size must follow the desired precision and clustering, rather than treating many episodes in one organisation as many independent organisations. No recruitment, participant collection or assessor reliability calculation has occurred in phases A-C.

An acceptable feasibility result would justify revising or retaining parts of this procedure for further study, not declaring OIBOK validated. Persistent misunderstanding, inability to obtain relevant evidence, systematic “cannot know” responses, unresolved source conflicts or very high burden can justify dropping or narrowing a card. If the intended use requires comparison across contexts or time, test whether meanings and observation opportunities remain comparable; a profile needs qualitative equivalence examination, while any later quantitative scale requires the appropriate additional tests. [M8]

## 12. Sources and evidential status

### Existing OIBOK synthesis and working documents

**[O1]** Project OI, *Integrated and Responsible Organisational Intelligence*, Chapter 10 v0.4, working research edition, 28 December 2026: §§7, 19, 21, 23-25, 29 and RI-01 working amendments. [Working chapter](https://oibok.org/knowledge/integrated-and-responsible-organisational-intelligence/archive/0-4/). Local source: `oibok_publish/content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.4.md`.

**[O2]** Project OI, DIAG-001 v0.2, *Consolidated Failure Mode, Quality and Indicator Index*: §§12-16, source ID records and machine-readable release inventories. [Diagnostic index](https://oibok.org/research/diagnostic-index/). Use the reconciled CSV/JSON quality inventory when the historic Markdown appendix is incomplete.

**[O3]** Project OI, OPEN-001 v0.3 working register, cited IQ identifiers. [Working open questions](https://oibok.org/research/open-questions/archive/0-3/). Original questions remain open where empirical work is required.

**[O4]** *OIBOK-RI02-Baseline-Audit-2026-12-28.md* and `OIBOK-RI02-Baseline-Manifest-2026-12-28.json`, 28 December 2026, companion working files. Inventory reconstruction is not empirical validation.

**[O5]** *OIBOK RI-01: Organisational Intelligence and AI Transformation*, manuscript and hypothesis annex, 28 December 2026. [RI-01 research](https://oibok.org/research/organisational-intelligence-ai-transformation/). Hypotheses remain candidates; this specification adds no new data.

### Methodological literature

The shared RI-02 methods ledger records primary-source access and limits. These sources support the design choices at the stated level; none evaluates this OIBOK profile. No third-party scale items have been reproduced or adapted here.

**[M1 / MET01]** Kane, M. T. (2013). Validating the interpretations and uses of test scores. *Journal of Educational Measurement, 50*(1), 1-73. https://doi.org/10.1111/jedm.12000. Publisher abstract accessed; used only for the broad interpretation-and-use principle.

**[M2 / MET02]** Jarvis, C. B., MacKenzie, S. B., & Podsakoff, P. M. (2003). A critical review of construct indicators and measurement model misspecification in marketing and consumer research. *Journal of Consumer Research, 30*(2), 199-218. https://doi.org/10.1086/376806. Relevant full-text sections and Table 1 inspected in the methods stream; transfer to OIBOK requires separate justification.

**[M3 / MET03]** Chan, D. (1998). Functional relations among constructs in the same content domain at different levels of analysis: A typology of composition models. *Journal of Applied Psychology, 83*(2), 234-246. https://doi.org/10.1037/0021-9010.83.2.234. Relevant full-text composition-model sections inspected.

**[M4 / MET04]** LeBreton, J. M., & Senter, J. L. (2008). Answers to 20 questions about interrater reliability and interrater agreement. *Organizational Research Methods, 11*(4), 815-852. https://doi.org/10.1177/1094428106296642. Abstract/metadata accessed; no uninspected formula, recommended threshold or detailed procedure is imported.

**[M5 / MET05]** Boateng, G. O., Neilands, T. B., Frongillo, E. A., Melgar-Quiñonez, H. R., & Young, S. L. (2018). Best practices for developing and validating scales for health, social, and behavioral research: A primer. *Frontiers in Public Health, 6*, 149. https://doi.org/10.3389/fpubh.2018.00149. Relevant domain/content and pretesting sections inspected; this profile is not presumed to be a scale.

**[M6 / MET06]** Flake, J. K., & Fried, E. I. (2020). Measurement schmeasurement: Questionable measurement practices and how to avoid them. *Advances in Methods and Practices in Psychological Science, 3*(4), 456-465. https://doi.org/10.1177/2515245920952393. Relevant full-text transparency discussion inspected.

**[M7 / MET07]** Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. *Journal of Applied Psychology, 88*(5), 879-903. https://doi.org/10.1037/0021-9010.88.5.879. Relevant full-text procedural-remedy and discussion sections inspected; source separation is not a guarantee of bias removal.

**[M8 / MET08]** Putnick, D. L., & Bornstein, M. H. (2016). Measurement invariance conventions and reporting: The state of the art and future directions for psychological research. *Developmental Review, 41*, 71-90. https://doi.org/10.1016/j.dr.2016.06.004. Relevant full-text review sections inspected; CFA procedures are not automatically applicable to this qualitative profile.
