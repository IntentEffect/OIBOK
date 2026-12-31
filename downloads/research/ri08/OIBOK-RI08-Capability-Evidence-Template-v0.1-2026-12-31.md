# RI-08 Capability Evidence Record: blank template

**OIBOK working edition 0.1. 31 December 2026, Australia/Sydney.**

An optional candidate aid for a bounded case. This template contains no observations and is not a validated score, required sequence or evidence of completed review. Independent human review and field comparison remain future work. Use the relevant prompts and existing records; leave unnecessary detail out. The companion specification explains the distinctions and the study plan describes proposed future tests. RI08-CL13 and RI08-CL14 define this design status.

## Case and decision

| Field | Entry |
|---|---|
| Case identifier and title | |
| Existing Outcome and Learning Record identifier, if used | |
| Capability claim identifier and related record links | |
| Decision to be made, responsible person and authority | |
| Recorder, date, version and next review | |

## Six prompts for the case discussion

| Prompt | Entry and evidence references |
|---|---|
| **1. Work claim and criterion.** What can this unit do, for whom, under which conditions and over what horizon? What is outside the claim? | |
| **2. Purpose, unit and boundary.** If inventory is relevant, what is its purpose, counting unit, inclusion rule, scope, date and version? How complete is discovery? | |
| **3. Actual configuration.** Which people, tools, data, routines, manual support and dependencies make the work possible? What demand and capacity are relevant? | |
| **4. Evidence, uncertainty and constraints.** What was observed, reported or tested? What failed under which conditions? What remains unknown? Which explanations might overlap? | |
| **5. Remedy, comparison and check.** What response is proposed, why might it address the constraint, what feasible alternative is considered, and what would challenge the proposal? | |
| **6. Continuing support and review.** Who supports the work, what changes trigger review, what fallback is available, and what must remain possible after supplier exit or retirement? | |

## Keep these judgements separate

| Judgement | Current assessment, evidence and limits |
|---|---|
| Ability to perform the claimed work | |
| Adequacy of evidence for that claim | |
| Capacity for the relevant volume and timing | |
| Authority, legitimacy and acceptability | |
| Sustainability, cost and burden | |
| Benefit and comparison with an alternative | |

No opportunity to observe is not an unsuccessful attempt. An unused capability may exist; its evidence still needs examination. Expert or manual support can be part of a real configuration. Record its availability and consequences rather than treating it as automatic incapacity. These boundaries follow RI08-CL02 and RI08-CL03. [RI08-F08](https://doi.org/10.1177/1476127008100132); [RI08-I09](https://doi.org/10.1057/palgrave.ejis.3000629).

## Optional detail: observation, explanation and response

Repeat a row only when it helps the decision. Several rows may refer to the same observation; they are not independent failures.

| Requirement and observation identifier | Observation, source, date and conditions | Missing evidence and possible explanations | Candidate response, alternative and discriminating check |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

## Optional detail: follow-up, change and exit

| Question | Entry and evidence references |
|---|---|
| What evaluation question, comparator and acceptable work criterion apply? | |
| Which population, task, inputs, demand, assistance and time horizon were examined? | |
| Which data, model, service, instructions, access or workflow versions matter? | |
| What result occurred, with what burden, cost and unresolved conditions? | |
| Which signal or change triggers action, by whom and when? | |
| How can fallback or rollback restore acceptable work, and what evidence supports it? | |
| What supplier dependencies, records and continuing obligations affect exit? | |
| What work and capacity must remain after the change, using which retained resources? | |

## Decision and learning

| Field | Entry |
|---|---|
| Decision, rationale, unresolved disagreement and evidence limits | |
| Next action, responsible person and due date or trigger | |
| What would require changing the claim or decision? | |
| Link to the updated Outcome and Learning Record, if used | |

## Structured versions

Three paired CSV and JSON files support the same optional record. CSV files contain headers only. Each JSON file is one blank object with null values and empty arrays. They contain no case facts, assumed decisions or default success states.

- `OIBOK-RI08-Capability-Inventory-Relation-Template-v0.1-2026-12-31.csv` and `.json`: one bounded claim or one explicitly named entity relationship linked to it.
- `OIBOK-RI08-Gap-Remedy-Evidence-Template-v0.1-2026-12-31.csv` and `.json`: one observation linked to a candidate explanation/remedy combination.
- `OIBOK-RI08-Evaluation-Maintenance-Exit-Template-v0.1-2026-12-31.csv` and `.json`: one bounded evaluation or subsequent review event.

Reuse local case, claim, observation and record identifiers. In the inventory file, `record_unit` distinguishes a claim row from a relationship row; do not add these kinds together as an entity count. A repeated identifier is a link, not a new counted entity. The `related_record_ids`, `evidence_refs`, `constraint_tags` and `alternative_explanations` fields, where present, are arrays in JSON; encode arrays as JSON text within a CSV cell if exporting structured values. Other fields accept case-specific text. Use an explicit time zone for timestamps and identify versions that affect interpretation. Evidence references should resolve to permitted records containing source, custodian or recorder, method, time and conditions.

Blank means unfilled, not absent, false or not applicable. Use plain descriptions for unknowns and a short reason when a field does not apply. Do not enter confidential evidence into an unsuitable shared copy. Select fields proportionately and preserve version history when the claim, evidence or decision changes.
