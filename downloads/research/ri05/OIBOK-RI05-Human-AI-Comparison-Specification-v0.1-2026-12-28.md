# RI-05: Candidate human-AI comparison specification

**Version:** 0.1, working publication edition
**Date:** 28 December 2026, Australia/Sydney
**Status:** Proposed recording conventions for review and pretesting. No validated scale, universal threshold, selected organisation, participant data or field result is supplied.

## 1. Intended use

Use this specification when a decision concerns how people and AI should share a bounded piece of work. It supplements the existing RI-02 capability observations, RI-03 decision criteria and RI-04 performance records. Retain the same case and evaluation identifiers. Select fields that could change the decision instead of completing every field as a mandatory assessment.

The unit is the **work arrangement**: people, roles, tools, information, authority, support and the path to a useful result. A model benchmark alone does not describe that arrangement. One person's assisted task score does not establish the capability of an organisation.

The specification supports three separate questions: whether an arrangement improves the declared work outcome; whether required human and organisational capabilities remain available or develop; and whether the arrangement meets the organisation's stated responsibilities to affected parties. A single aggregate score would hide disagreements between them.

## 2. Define the comparison before collecting results

Name the decision, intended recipient and acceptable completion. Specify the eligible work population, intake and follow-up periods, unit receiving the change, observed units, analysis unit and intended level of inference. Keep unfinished, unavailable, disputed and withdrawn observations visible under prespecified rules.

Describe each feasible arrangement rather than treating AI as a binary exposure. Possibilities include ordinary work without the proposed AI, AI-assisted individual work, human teams, agent-mediated work and mixed arrangements. An AI-only comparison is relevant only where it represents a feasible and appropriate alternative. Do not expose recipients to unsuitable work simply to complete a comparison matrix.

For each arrangement, record who performs, checks, decides, acts and receives the work; tools and model versions; interfaces and permitted data; time and support; task allocation; and who can change the arrangement. Record assignment or offer, access received, actual use and crossover separately. Randomised assignment effects and estimates of effects among users answer different questions.

Distinguish improvement over the current human arrangement from improvement over the best feasible component or alternative. Equivalent output quality does not imply equivalence of cost, accountability, relationships, learning or recovery. A bundled intervention identifies the bundle unless the design separately varies its components.

## 3. Candidate observation families

These families organise observations. They are not subscales, required indicators or new permanent OIBOK capability identifiers.

| Family | Record when relevant | Main interpretation limit |
| --- | --- | --- |
| Arrangement and exposure | People and roles, allocation, model/interface/tools, relevant context, version dates, assignment/access/use, changes during observation | A tool name or availability does not establish use or describe the whole intervention. |
| Work result and total effort | Independent quality and recipient criteria, accepted completion, elapsed time, review/correction/coordination effort, waiting and unresolved cases | Generation speed and output volume do not establish useful completion or realised value. |
| Oversight and intervention | Named authority, information available, competence/support, time, intervention point, escalation, correction and recovery evidence | Human sign-off, confidence or an explanation does not by itself establish effective oversight. |
| Learning and required capability | Required judgement, practice and feedback received, later unfamiliar cases, all permitted support, retention, transfer, succession or fallback where relevant | Assisted output, an immediate unaided test and organisational persistence are different criteria. |
| Distribution and dependence | Benefits and burdens by role, expertise and recipient; work shifted downstream; learning access; provider and specialist dependencies | An average gain does not settle fairness, responsible use or the acceptability of a dependency. |
| Evidence lifecycle | Exact report/model/workflow version, access and provenance, observation window, material changes and review trigger | A study at one version and setting is not continuing evidence for every later deployment. |

### Work results

Use the RI-04 outcome record for independently specified quality, purpose, denominator, resources and observation horizon. Count all relevant stages, including work contributed by people outside the immediate trial. Record whether more detected errors reflect worse work, better detection or both. Prespecify the comparator and material trade-offs; this review supplies no universal acceptable error rate or minimum benefit.

### Oversight that can be examined

Identify the accountable role and its actual intervention opportunity. Record what the person sees before acting, whether the underlying evidence can be checked, and the time, competence and support available. Log whether a review occurred, what it detected, what changed and what remained unresolved. Keep AI confidence, human confidence, appropriate reliance and output correctness separate.

For consequential delegation, state the authorised scope, tool permissions, stop or escalation conditions, and the recipient of transferred responsibility. Use a proportionate authorised rehearsal where a live failure would create unacceptable consequences. A successful rehearsal is evidence about that scenario and support, not general assurance of safety or regulatory compliance.

### Later human and organisational capability

First decide which human judgement the arrangement still needs and why. Then specify a later observation that examines it. Relevant checks may use unaided work, ordinary permitted support, unfamiliar cases, a different model, another trained person or a controlled fallback. Reproducing every task without technology is not a universal requirement.

Record actual practice opportunities, attempts, feedback and supervision between observations, including missed opportunities. Keep experience, case difficulty, changed support, attrition and testing effects visible. A no-gain result is not a decline; a short decline does not establish inevitable long-term erosion. Continued tool dependence can be acceptable for some tasks while recovery or interpretation remains necessary elsewhere.

The existing workforce-development pilot supplies practical records for practice allocation, supervision, later judgement and succession. Reuse those records when appropriate. Do not create a second fictional result or treat a scheduled later check as a completed observation.

### Distribution and evidence renewal

State who is eligible, who participates, whose outcomes are observed and whose perspective is missing. Follow contributions from novices, experienced staff, reviewers and recipients. Examine the diversity of useful alternatives separately from their average assessed quality. Keep distributional and rights judgements explicit; empirical averages do not decide them.

Record model and interface identity as far as the setting permits, provider-controlled changes, tool access, instructions, retrieval/context arrangements and human support. Trigger a review when a material component, population, task, authority or failure pattern changes. An unknown version should be recorded as unknown. Evidence does not expire on an invented universal calendar date, but a material change can make a previous inference unreliable.

## 4. Evidence and inference record

For a consequential observation, keep its source, date, assessor, access level, independence, missingness and permitted inference. Preserve the evidence available at the decision time separately from later results. Record plausible alternative explanations and an observation that would weaken the proposed interpretation.

Use descriptive, associational, predictive, causal or normative labels only when justified. Prospective prediction requires inputs available before the outcome and evaluation on genuinely reserved periods or units. Causal evaluation requires a suitable allocation or identification strategy and treatment of clustering, spillover and concurrent changes. Masking an assessor cannot repair shared outcome content in a capability definition.

Do not use a completed record to infer a validated OI score, maturity level, universal sufficiency or a general causal benefit. The record itself needs independent review, intended-user testing and a burden assessment before confirmatory use.

## 5. Blank record and decision

Every observation field in the companion JSON template starts as null; descriptive metadata and candidate categories are separate. Null means unspecified, not zero, absence, a failed test or a successful result. Candidate categories guide recording but do not predetermine a conclusion.

At the agreed review, decide whether to continue, modify, stop or collect specific missing evidence. Record the accountable owner, accepted trade-offs, unresolved limits, next observation and review trigger. A local decision may be justified while broader claims remain unresolved.

## 6. Relationship to existing research

This specification operationalises the comparisons already proposed in Chapter 10 section 29.6 and RI01-H3 through H6. It extends the existing Outcome and Learning Record rather than replacing it. Source-specific support, contrary evidence and limits are recorded in the [RI-05 critical review](https://oibok.org/research/ri-05/review/) and its 12-claim ledger. The [study and integration plan](https://oibok.org/research/ri-05/study-design/) identifies the accepted editorial changes and the proposed empirical sequence. The specification's fields remain editorial proposals regardless of whether an underlying source has strong evidence for a narrower intervention.
