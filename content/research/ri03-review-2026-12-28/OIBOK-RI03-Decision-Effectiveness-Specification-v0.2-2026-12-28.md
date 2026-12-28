# OIBOK RI-03: Candidate decision-effectiveness specification

**Version:** 0.2 | **Date:** 28 December 2026 | **Status:** Published candidate measurement specification for review and pretesting. No field data, validated scale or organisational score is reported.

**Companion:** RI-03 evidence review and proposed study design. **Baseline:** published OIBOK commit `89ecb73be8f1dfd651ea32756aa76609da2b88d9`; RI-03 protocol 0.1, with execution amendments recorded separately.

**Publication edition:** Version 0.2 changes publication status and integration presentation from the [preparation edition 0.1](https://oibok.org/downloads/research/ri03/preparation/0-1/OIBOK-RI03-Review-Package-v0.1-2026-12-28.zip). It introduces no new studies, field results or validation claims. The [publication and editorial decision record](https://oibok.org/research/ri03-publication-record/) identifies the accepted working-edition changes and release verification.

## 1. Purpose and intended use

This specification defines a small menu of decision-related criteria that could be assessed independently of selected RI-02 capability observations. It is intended for a named decision class within a bounded workflow. It does not supply a universal measure of organisational intelligence, establish that a process causes good outcomes, or authorise ranking organisations.

The first design question is which claim needs an outcome. A study of whether context available at commitment predicts a defensible choice needs a decision-time criterion. A study of whether work produced the intended benefit needs a later consequence criterion. Those questions can share an episode identifier, but their measures, populations and interpretation remain separate.

Labels RI03-C1 to RI03-C5 below are local research labels. They do not create permanent OIBOK indicator or proposition identifiers. Every card is a design proposal, requiring domain review and pretesting before use.

## 2. Keep the five assessment concepts separate

| Concept | Question | Analytic treatment |
| --- | --- | --- |
| Process quality | How were evidence, alternatives, authority and challenge handled? | Candidate explanatory observations or process outcomes, depending on the study. |
| Decision-time reasonableness | Was the chosen commitment defensible using the information and constraints available then? | RI03-C1, when an independent reference can be specified. |
| Implementation | What was accepted, transferred and carried out? | Potential outcome or mediator; do not automatically adjust it away. |
| Realised consequences | What happened to the stated purpose and affected parties over the declared horizon? | RI03-C2 to C4, with attribution limits retained. |
| Revision and learning | Was an appropriate response made to new evidence, and was learning used in a later eligible situation? | RI03-C5, with an explicit opportunity denominator. |

A reasonable decision can have adverse consequences. A favourable result can accompany weak reasoning. Keeping both cases visible is essential to the proposed design. A confidence or satisfaction rating is a perception measure and must retain that label.

## 3. Shared record and timing requirements

The unit is one identifiable choice or commitment, including eligible decisions to stop, defer or take no action. Define the workflow, decision class, trigger, responsible role and eligibility window before selecting cases. Specify how linked or repeated decisions are separated. Keep organisation, team, workflow, episode, person and report identifiers distinct.

| Time label | Evidence to preserve | Boundary |
| --- | --- | --- |
| T0: before or at commitment | Available information, chosen action, alternatives relevant to the criterion, constraints, uncertainty and actual authority. | Retrospectively reconstructed information must be marked. Later corrections cannot establish earlier knowledge. |
| T1: implementation | Handoff, acceptance, execution, deviations and constraints. | These may be mediators or outcomes; a later handoff is not a baseline observation. |
| T2: declared follow-up | Purpose completion, correction, costs, burdens and other specified consequences. | Record event time, observation time and whether the horizon has matured. |
| T3: revision or reuse opportunity | New evidence, response, and later eligible application. | No opportunity is different from a missed opportunity. |

These are analytic labels, not a linear model of all work. Each record also needs source identity, creation time, acquisition time, assessor identity/role, permitted access and the information visible to that assessor.

Use distinct missingness states: not applicable; no opportunity; not yet observable; unavailable; not recorded; unable to adjudicate; and withdrawn or otherwise unavailable under the study arrangements. Do not convert them all to zero or silently discard them. Retain stopped and incomplete work where the original eligibility rule includes it.

## 4. RI03-C1: Decision-time error or defensibility

**Purpose.** Assess the selected determination against an independently specified technical, evidential or domain reference. This is suitable only where a reference can support the intended judgement. Some strategic choices have several defensible options and no unique correct answer.

**Population and denominator.** All eligible T0 decisions in the named class. Report the number adjudicated and the number eligible separately. A binary error proportion uses confirmed errors divided by adjudicated cases; it must be accompanied by adjudication coverage and the unresolved-case count. If defensibility is ordinal, preserve the categories rather than inventing an error threshold after seeing results.

Fix applicability using a predeclared rule, independently of the observed capability rating and result. Where binary error classification is meaningful, let N be applicable eligible decisions, n adjudicated decisions, e confirmed errors and u = N - n unresolved decisions. Report e/n alongside the unresolved-case range from e/N to (e + u)/N. This range treats all unresolved cases as non-errors at one end and errors at the other; it is not a confidence interval and assumes the adjudicated classifications stand. Report adjudication coverage by predictor level and setting. Stronger O2 documentation may itself make a decision easier to adjudicate.

If n is zero, the adjudicated error rate is unavailable. If N is zero, report no applicable eligible cases rather than calculating a rate or range.

**Reference and source.** Specify the admissible options, evidence boundary, applicable constraints and severity definitions before outcome inspection. Use technical records, case facts or another defensible reference independent of the RI-02 profile. A panel can be a reference procedure, but its agreement alone does not establish truth. Preserve conflicting judgements and reasons.

**Assessor and horizon.** A suitably qualified assessor reviews the T0 case without the O2/O3 rating and, where feasible, without later consequences. Record unavoidable disclosure. For a reconstructed case, identify each fact that was unavailable at the original decision time.

**Independence rule.** Do not award criterion points for the same provenance, rationale, authority or challenge features scored as predictors. If lawful authority itself defines the criterion, an authority predictor tests a partly shared construct and cannot support an independent outcome claim. Keep normative compliance questions visible under their own interpretation.

Actual authority can constrain the feasible action set. That does not justify awarding criterion points for recording or assigning authority when the same feature is already an O3 predictor.

**Uncertainty and revision.** Use defensible, error, unresolved and inapplicable states as appropriate to the reference. A later technical finding may revise an adjudication only under the predeclared revision rule; keep the original judgement and version. Do not label a previously reasonable choice erroneous solely because a bad result occurred.

## 5. RI03-C2: Avoidable decision-related correction or rework

**Purpose.** Record corrective work attributable to the original choice, where the relevant information or constraint was available or reasonably obtainable at T0 under the declared decision standard. New conditions, a new fault and execution failure are different explanations.

Fix what counts as reasonably obtainable information independently of the observed capability score. Otherwise a higher score could change the standard against which the same decision is judged.

**Population and denominator.** Eligible decisions whose follow-up horizon has matured. Report episodes with at least one attributable correction per matured episode, alongside incomplete follow-up. Also retain the number of corrective events and their burden; these are different quantities and must not be substituted for one another.

**Reference and source.** Link the corrective event to the original decision and corroborate its reason with operational records, affected workers or recipients. A changed document or reopened ticket alone is insufficient. Classify the primary explanation as original decision error, new information, changed conditions, implementation problem, mixed, or unresolved. Allow multiple causes when the evidence supports them.

**Assessor and horizon.** Fix a decision-class-specific follow-up horizon H before reviewing outcomes. A separate adjudicator sees the original T0 facts and corrective-event evidence but not the capability score where feasible. Preserve assessor disagreement and the uncertainty of causal attribution.

**Independence rule.** O3's reconstructable rationale is not itself evidence that rework was avoidable. The adjudicator must assess the relationship between the choice, the information boundary and the corrective work. Absence of documentation may prevent adjudication; report that missingness rather than treating the episode as successful.

**Limit.** This is a candidate attributed-outcome measure, not a causal estimate of what a different decision would have achieved. An organisation that detects problems well may record more corrections. Record detection opportunities and reporting changes.

Use a common follow-up and ascertainment procedure across compared episodes. Where feasible, inspect a sample of apparently correction-free cases rather than relying only on volunteered reports. Keep detected incidence and the opportunity to detect a problem separate; better observation can increase recorded rework without increasing underlying error.

## 6. RI03-C3: Completion against an agreed purpose

**Purpose.** Assess whether the expected result was delivered and usable for its intended purpose within the stated constraints. Administrative closure and technical deployment are possible evidence sources, not automatic completion criteria.

**Population and denominator.** Eligible decisions that call for a defined delivered result. Predefine how partial delivery, cancelled purposes, justified deferral and an authorised decision to do nothing are handled. Report those categories separately. Do not restrict the denominator to work marked complete in a system.

**Reference and source.** Record purpose, acceptance conditions, relevant constraints and affected recipient at T0 or at a separately documented legitimate scope change. Verify against operational evidence and recipient use or acceptance, with disagreement retained. Later relaxation of acceptance conditions cannot silently rewrite the original outcome.

**Assessor and horizon.** Use the fixed delivery or follow-up window for the decision class. Record whether acceptance was observed, self-reported, inferred or disputed, and whether the result remained usable at the specified point.

**Independence rule.** If O4 records initial acceptance of a handoff, C3 must concern a distinct delivered result at a later specified event. Using the same acceptance event on both sides is circular. O5 already contains actual effect/acceptance evidence and cannot be used unchanged as a predictor of those same effects.

**Limit.** Completion establishes a specified implementation or purpose result. It does not establish that the original choice was optimal or that OIBOK caused it.

## 7. RI03-C4: Consequence profile

**Purpose.** Describe benefits, costs, delays, burdens and unintended effects for the parties affected by the decision. Keep the evaluative reference explicit, especially when benefits and burdens fall on different people.

**Population and denominator.** All eligible episodes for each prespecified outcome, with separate opportunity and follow-up denominators. For example, time to service resolution, repeat visits and recipient burden can have different observable populations. An unobserved burden is not zero burden.

**Reference and source.** Define the metric, direction of preference, unit, baseline or comparison where relevant, source and horizon. Prefer operational or independently corroborated evidence appropriate to the consequence. Preserve stakeholder disagreement. Do not combine financial value, quality and burden into one total without an independently justified weighting rule fixed beforehand.

**Assessor and horizon.** Record actual observation dates and concurrent events. A series of horizons can be justified prospectively, but choosing the most favourable follow-up after inspection is not acceptable. Distinguish administrative absence of an event from confirmation that it did not occur.

**Independence rule.** Keep consequences out of the baseline capability profile. A feedback document may contain both process observations and the outcome itself; classify its contents, not merely its document type.

**Limit.** Consequences can be observed without attributing them to capability. Resources, demand, task difficulty, incentives, selection and external events remain alternative explanations.

## 8. RI03-C5: Appropriate revision and retained learning

**Purpose.** Assess whether a decision was appropriately revised when qualifying new evidence appeared, and whether a later eligible decision used retained learning. Revision frequency by itself is not a quality criterion.

**Population and denominator.** Use a defined opportunity rule. For revision, the denominator is decisions receiving qualifying new evidence within the window. For learning reuse, it is later episodes to which the prespecified lesson is applicable. Report total monitored decisions and opportunity counts so zero opportunities are visible.

Separate monitored episodes, independently ascertained signals where feasible, recognised signals and qualifying opportunities. A capability may affect whether new evidence is detected or recognised, which changes the opportunity denominator. Use a common ascertainment procedure and do not interpret a higher revision rate conditional on recognised opportunities as causal learning superiority.

**Reference and source.** Specify the trigger, what would constitute a justified response, acceptable timing and possible legitimate non-revision before coding. Use records of new evidence, the response and the subsequent decision. Merely storing a lesson or attending a retrospective does not establish later use.

**Assessor and horizon.** A domain assessor evaluates whether the response fits the new information and constraints. Retain the date on which the evidence became available, when it was recognised and when action followed. Keep cases with no defensible reference unresolved.

**Independence rule.** O6/O7/O8 observations from the same episode may already contain feedback, reuse or later performance. They cannot be treated as independent baseline predictors of those same events. An earlier episode can be used to predict a later one only with an explicit cut-off and no information crossing it.

**Limit.** Appropriate revision is a bounded response criterion. It is not evidence that the organisation possesses a generally transferable learning capability.

## 9. Candidate links and comparator design

| Proposed link | Initial role | Required separation |
| --- | --- | --- |
| O2 context facets to C1 | Prospective or reconstructed observational relationship. | T0 provenance/time/uncertainty observations versus an independently judged choice; audit missingness caused by weak records. |
| O3 authority/rationale/challenge facets to C2 | Observational relationship with a later corrective-work criterion. | Actual choice-to-correction linkage; no rationale points in the criterion; new information distinguished from initial error. |
| O4 handoff to C3 | Separate implementation analysis, potentially a mediator. | Initial transfer and later delivered-result acceptance must be distinct. |
| O2/O3 to C4 | Consequence analysis with explicit contextual alternatives. | Later benefits/burdens excluded from the baseline profile. |
| Earlier learning observations to C5 | Longitudinal, opportunity-based relationship. | Separate episodes, fixed prediction cutoff and independent reuse opportunities. |

Start with context-only and simple operational comparisons, then an established process comparator appropriate to the decision class, then the specified O2/O3 extension. The comparator is chosen for use and construct fit. A questionnaire about decision processes may be a comparator; its internal consistency does not make it a gold-standard outcome.

Record expertise, task difficulty, urgency, workload, resources, prior performance, incentives and environment where they have a justified role. Avoid adding every available variable mechanically. In a causal question, define whether implementation is a mediator before adjustment. In a predictive question, only information available at the prediction point is eligible.

For an AI-assisted decision, distinguish whether reliance was reasonable using the information available then from whether the AI output happened to be correct. A criterion based only on accepting correct advice and rejecting incorrect advice is a result-based measure; it does not by itself establish decision-time reasonableness. Record the available signal, task and permitted authority before applying either interpretation.

## 10. Clearly fictional worked example

An equipment-service team chooses immediate dispatch, a scheduled visit or remote advice. For illustration only, suppose the proposed follow-up window is 30 days. This is a design example, not evidence that 30 days is optimal.

At commitment, the study would preserve the fault report and information available then. O2/O3 assessors code selected context and authority/rationale facets. A separate technical assessor evaluates whether the selected response was defensible using a previously specified reference, without awarding points for the O2/O3 documentation features.

During follow-up, an avoidable repeat visit, a newly arising fault and an execution error receive different explanatory codes. Recipient confirmation that the service problem is resolved informs C3; time, cost and disruption populate C4. A new diagnostic result may create a C5 revision opportunity. If the initial response was defensible but an unforeseeable fault emerged, C1 and C4 can legitimately differ.

No episode counts, accuracy estimates or improvements are asserted by this illustration.

## 11. Readiness requirements and stopping rules

Before a field version is fixed, a domain reviewer and intended users must check the decision class, references, consequences that matter and collection burden. Test whether assessors can obtain the required information without seeing outcome information prematurely. Preserve original independent judgements before adjudication and report both agreement and unresolved cases.

Pause a proposed relationship if the criterion repeats the predictor, the reference cannot be justified, access systematically removes important cases, or timing cannot be reconstructed. The remaining criteria can still be developed. Do not repair a weak criterion by adding more arithmetic or by increasing the number of sources.

The later study protocol must set eligibility, horizons, primary criterion, secondary criteria, missingness handling, sample-size/precision rationale and analysis before confirmatory outcome inspection. This candidate specification is complete as a design proposal; its empirical suitability remains to be established.
