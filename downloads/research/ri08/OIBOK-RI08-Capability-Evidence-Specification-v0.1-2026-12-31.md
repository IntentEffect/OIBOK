# RI-08 Capability Evidence Record: practical specification

**OIBOK working edition 0.1. 31 December 2026, Australia/Sydney.**

## Status and purpose

The RI-08 Capability Evidence Record is an optional aid for a bounded decision about organisational ability, an inventory boundary, a work shortfall or continuing support. It connects an existing case and, where used, its Outcome and Learning Record to evidence and follow-up. It adds no permanent capability category or proposition identifier, and does not change OIBOK's existing architecture.

This specification is an original design proposal informed by a critical integrative review. It is not a validated instrument, universal taxonomy, readiness score or required sequence. Internal AI critique is not independent human review. Specialist review, intended-user testing and field comparisons remain future work. RI08-CL13 and RI08-CL14 record these boundaries in the RI-08 claim ledger.

Use the smallest portion that can change a real decision. Reuse evidence and identifiers already held in issue, service, assurance or capability records. A short note may suffice. Do not complete three forms merely to obtain a completion status. Omit irrelevant fields; if deliberately marking a field not applicable, add a brief reason. If evidence is unavailable, preserve that uncertainty.

## 1. Start with a bounded claim

Write what the organisational unit is claimed to be able to do, for whom, to what criterion, under which conditions and over what horizon. Identify exclusions and dependencies. This is a working definition for the case: the selected theories do not supply a single settled performance threshold. A tool, resource or individual skill can contribute to the configuration without establishing its collective ability. RI08-CL01 is the relevant qualification. [RI08-F07](https://doi.org/10.1002/smj.955); [RI08-F05](https://doi.org/10.1002/smj.613).

Keep the following judgements visible separately. They can be linked in a particular claim, but should not silently substitute for one another.

| Judgement | Practical question |
|---|---|
| Ability | Can the stated configuration perform the specified work under the claimed conditions? |
| Evidence adequacy | What supports that claim, what challenges it, and which conditions remain untested? |
| Capacity | What volume, timing and variation of demand can the configuration support? |
| Authority and legitimacy | Who may authorise the work, and how are affected parties' rights, requirements and acceptability addressed? |
| Sustainability | Can the required people, support, dependencies and effort continue over the relevant horizon? |
| Benefit | What useful result occurs, for whom, compared with which alternative and at what cost? |

One episode does not establish all of these judgements. Neither does no recent episode establish inability. Unused, reserve or rarely needed ability is possible; inspect retained dependencies and use a suitable rehearsal, historical record or bounded test where appropriate. State its transfer limits. Record an unsuccessful attempt under its actual conditions rather than converting it into a claim about every setting. RI08-CL02 distinguishes ability, frequency of use and evidence. [RI08-F08](https://doi.org/10.1177/1476127008100132).

## 2. Make the inventory boundary explicit

If an inventory is relevant, begin with its purpose. A procurement list, public transparency record, model register and account of work can legitimately count different things. Record the inclusion rule, organisational scope, counting unit, deduplication rule, date, version and discovery coverage. A reviewed list does not establish discovery of everything outside it. RI08-CL04 is a design inference from purpose-specific guidance. [RI08-I06](https://www.oecd.org/en/publications/oecd-framework-for-the-classification-of-ai-systems_cb6d9eca-en.html); [RI08-I08](https://www.gov.uk/government/publications/guidance-for-organisations-using-the-algorithmic-transparency-recording-standard/algorithmic-transparency-recording-standard-guidance-for-public-sector-bodies).

Use stable local identifiers to link relevant entities: models, applications, deployments, workflows, people or teams, supplier services and capability claims. These are prompts, not an exhaustive ontology. One model may support several deployments; one workflow may depend on several tools and people. A relationship row counts a relationship, not another capability. State how composite systems and shared components are handled before presenting totals.

When the inventory concerns AI, name the definition and version used. Do not use learning from data as a universal inclusion gate: the OECD definition also accommodates knowledge-based approaches. This does not make every rule-based programme an AI system. Record difficult boundary decisions rather than silently changing the denominator. [RI08-I05](https://www.oecd.org/en/publications/explanatory-memorandum-on-the-updated-oecd-definition-of-an-ai-system_623da898-en.html).

## 3. Record the configuration and its evidence

Describe the people, expertise, routines, tools, data, permissions, relationships and manual work needed for the claim. Expert support and manual repair can be real components of capability. They may also expose fragility, cost, unauthorised practice or a narrower ability than advertised. Their presence alone does not establish inability. RI08-CL03 requires investigation of the actual configuration. [RI08-F03](https://doi.org/10.2307/3556620); [RI08-I09](https://doi.org/10.1057/palgrave.ejis.3000629).

Separate direct observation, system trace, document, participant report, retrospective reconstruction and bounded test. These descriptions may overlap and are not maturity levels. Record the source, collector or custodian, relevant time, conditions, method and configuration version. Preserve exceptions, assistance and contrary evidence. Do not label a participant account as directly observed work.

Use precise uncertainty descriptions, such as no opportunity to observe, inaccessible evidence, stale evidence after a change, untested demand, conflicting accounts or unsuccessful performance under specified conditions. Where justified, the conclusion is **“not demonstrated in this assessment”**. Missing evidence is not automatically a performance gap. If collecting evidence is itself an agreed requirement, failure to meet that requirement can be recorded separately.

Readiness beliefs, resource composites and observed work answer different questions. If readiness is assessed, name the particular change, respondent group and time. Do not average individual reports into an organisational property without examining the measurement basis and aggregation evidence. RI08-CL05 preserves this distinction. [RI08-I02](https://doi.org/10.1007/s12599-020-00676-7); [RI08-I04](https://doi.org/10.1186/1748-5908-9-7).

## 4. Investigate the shortfall before selecting the remedy

Keep four entries distinct: the requirement, the observation, possible explanations and the proposed response. An observation can support several explanations. Use multiple local tags where useful, covering performance or fit, data and context, skills, handovers, authority, oversight, demand and resources, or continuing dependencies. These are investigation prompts, not validated or mutually exclusive diagnostic categories. RI08-CL06 separates observation from causal attribution. [RI08-L03](https://www.microsoft.com/en-us/research/publication/software-engineering-for-machine-learning-a-case-study/); [RI08-L04](https://research.google/pubs/everyone-wants-to-do-the-model-work-not-the-data-work-data-cascades-in-high-stakes-ai/).

For each material candidate remedy, explain how it would address the suspected constraint and what would challenge that explanation. Consider feasible changes to work, support, data, staffing, training or technology, alongside non-AI options, scope reduction, deferral and no change. Do not infer a training need from every error or a platform need from every coordination problem. Include time pressure, incentives and delayed benefits among plausible contextual explanations where relevant, without assuming that they explain every case. RI08-CL07 is a proposal for disciplined comparison, not an empirically validated diagnosis-to-remedy method. [RI08-R01, November 2000 working draft](https://web.mit.edu/nelsonr/www/SelfConfAttErrors_v1.0.html.pdf); [RI08-I07, January 2023 AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10).

Record the expected benefit, effort, displaced burden, decision authority, comparison and follow-up. Retaining the current arrangement can be a reasoned decision. Ordinary work, specialised change routines and ad hoc responses have different purposes and carrying costs; change is not inherently preferable. RI08-CL10 preserves this qualification. [RI08-F01](https://doi.org/10.1002/smj.318).

## 5. Evaluate the claimed work and continuing support

A demonstration or benchmark describes its tested conditions. Before extending the claim, examine relevant inputs, recipients, workflow, infrastructure, assistance, exceptions, demand and time horizon. State a suitable comparator and what acceptable performance means for this decision. A computational stress test and a field deployment offer different forms of evidence; neither validates this record as a whole. RI08-CL08 limits transfer beyond the tested configuration. [RI08-L06](https://jmlr.org/papers/v23/20-1335.html); [RI08-L05](https://research.google/pubs/a-human-centered-evaluation-of-a-deep-learning-system-deployed-in-clinics-for-the-detection-of-diabetic-retinopathy/).

For AI-supported work, record material model or service versions, instructions, retrieval sources, data changes, access settings and human support. Use existing controlled references where possible instead of copying sensitive content. State which changes would require renewed examination. The record should distinguish a documented check from a response that actually occurred. RI08-CL09 concerns continuing dependencies and effort. [RI08-L01](https://papers.nips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf).

Assign responsibility for a useful signal and the action it can trigger. Examples include changed demand, staff turnover, missing data, supplier changes, deteriorating work, unacceptable burden or altered authority. Select signals and review intervals for the case. Monitoring also consumes resources and can create false alarms; more monitoring is not automatically better. [RI08-F05](https://doi.org/10.1002/smj.613).

Record fallback and rollback arrangements, who may invoke them and the evidence that acceptable work can resume. An older version may no longer fit the current context. A capable configuration may remain dependent on a specialist or supplier; extra substitutes and fixed repetition counts are not universal requirements. A rehearsal leaves its untested conditions visible. RI08-CL11 is a claim-dependent review, not a generic pass mark. [RI08-L02](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/).

For supplier exit or retirement, identify dependent work, access and contractual dependencies, records that need retention, continuing obligations, ownership and resources needed afterwards. Continuation might use another service, a simpler method, manual work or a reduced service; deliberate cessation may also be appropriate. Check the ability required after the change using the resources expected to remain. Do not infer retained organisational capability simply because a component was retired. RI08-CL12 remains an open empirical question. [RI08-L07](https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government).

## 6. Use and maintain the records

The companion blank Markdown template provides a six-prompt summary for a case discussion. Three paired CSV and JSON templates allow more structured records when needed:

| Record | Unit of a row | Use |
|---|---|---|
| Capability and inventory relation | One bounded claim or one explicitly named relationship linked to that claim | Describe the configuration, inventory boundary, evidence and separate judgements |
| Gap and remedy evidence | One observation linked to one candidate explanation/remedy combination | Preserve competing explanations, alternatives and a discriminating check |
| Evaluation, maintenance and exit | One bounded evaluation or subsequent review event | Record results, support, triggers, fallback and what must remain after change |

For the inventory file, use `record_unit` to state whether a row describes the claim itself or a relationship. Do not sum these two kinds as one entity count. Rows may share claim, observation and case identifiers. Do not count those repeated references as independent capabilities, failures or tests. CSV templates contain headers only. JSON templates contain null values and empty arrays only. They record no case observations. Dates, evidence references and decisions must be supplied by the user. Optional fields may be omitted; a deliberate “not applicable” entry should explain its reason.

Preserve earlier versions or a clear change history when evidence or scope changes. Update the linked decision and Outcome and Learning Record instead of creating a competing outcome history. The practical test is whether a consequential claim, choice or follow-up becomes clearer at acceptable effort. More fields completed does not establish value. Competent work-system and existing assurance approaches are relevant comparators, as RI08-CL14 requires. [RI08-R02](https://aisel.aisnet.org/jais/vol14/iss2/1/).

**Current conclusion:** this package supplies a reviewable candidate design. It supplies no completed field observation, independent expert endorsement or causal evidence of organisational improvement. The separate study and integration plan defines the proposed next tests.
