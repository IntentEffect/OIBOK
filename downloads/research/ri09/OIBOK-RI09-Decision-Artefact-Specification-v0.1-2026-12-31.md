# RI-09: Decision artefact and acceptance specification

**Working edition 0.1. 31 December 2026, Australia/Sydney.**

## Purpose and status

This is an optional way to extend an existing decision, handoff or case record when it is difficult to tell what a document enables or who has accepted the next responsibility. It connects a particular artefact and version to its claimed use, the decision and authority, applicable criteria, the receiving response and later review. It is an original OIBOK design proposal informed by the [critical review](/research/ri-09/review/) and [source appraisals](/research/ri-09/sources/). It has not been independently reviewed by people, tested with intended users or validated against organisational outcomes.

Use the existing case identifier, decision record, evidence references and [Outcome and Learning Record 0.4](/tools/outcome-and-learning/). Add only information that the work needs. A conversation with a short attributable record may be sufficient. A separate document, formal gate or additional approval is not required by this specification. Confidential evidence can remain in its permitted location, with a reference and any access limitation recorded.

## 1. Define the unit before making the map

An artefact is a representation used in work, such as a brief, drawing, estimate, model card, decision record, dashboard or generated summary. Its existence, readability, factual adequacy, actual use and consequences answer different questions. Count these units separately when evaluating the proposal.

| Unit | What the record identifies |
| --- | --- |
| Case or work episode | The existing bounded inquiry or piece of work, with its scope and time |
| Artefact version | A particular representation, including relevant sources and changes |
| Decision | The question or commitment, its holder and the basis of authority |
| Receiving dependency | The specified contribution to be undertaken, or delivered work being assessed by its recipient |
| Disposition event | An attributable response, its scope, conditions, time and remaining work |
| Later observation | What was done or received, with its evidence, burden and limits |

One artefact may inform several decisions, and one decision may depend on several artefacts. A repeated link is not another document or another independent observation. For exploratory, reference, learning or assurance uses, state that purpose. An immediate decision link is needed only when decision-enabling use is claimed. This conditional rule prevents useful background material being labelled waste solely because no immediate decision can be named.

## 2. Use five questions within the existing record

**What is this for?** State the purpose and intended user. Where a decision is involved, name its question, scope, timing and holder. Identify who may recommend, decide, accept the work and act. These roles may coincide, but authorship or attendance does not itself establish authority. Link the actual delegation, role or applicable rule when the distinction matters.

**Which material is being used?** Identify the artefact and version, relevant evidence, custodian or author, and as-of time. Note important uncertainty, absent evidence and a source the recipient cannot inspect. Distinguish an observed fact, a reported account, an inference and a recommendation. The existence of a source link does not establish the accuracy of its content. Where AI helped produce material, identify the relevant generated version and accountable review when these affect the decision; the model is not thereby the decision holder.

**What would make it adequate for this use?** Record the applicable criterion and its owner before the relevant judgement where feasible. Distinguish a check that material arrived from a condition for accepting work, a threshold for authorising action and a criterion for later success. Criteria may be qualitative. Where new information changes them, preserve the earlier version, reason, authority, effective time and affected decisions. In an urgent situation, capture the actual sequence honestly; do not reconstruct a prospective criterion after seeing the result.

**What response occurred, and who now owns the work?** Record what was accepted, conditioned, deferred, returned, refused or withdrawn using the local terms that fit the work. Distinguish accepting responsibility for a future contribution from accepting work already delivered against a criterion. State the scope and conditions, whether action is authorised, and which obligations remain. A recorded refusal can settle that handoff attempt while the underlying dependency remains unmet. Name the person or role responsible for resolving it under the actual working arrangement. Do not assume that transmission transfers responsibility or that refusal always sends it to the same role. Where the record is entered later, distinguish the event time from the recording time.

**What needs to remain usable?** Identify the next action or review trigger, the records affected by material change, and the person responsible for maintaining them. Supersession of a representation does not automatically cancel a decision or discharge an accepted obligation. Preserve enough history to reconstruct the relevant decision, while following the organisation's retention and access arrangements. Observe the effort of creating, checking, receiving and maintaining the record; remove duplicate or unused detail when its purpose no longer warrants the cost.

These prompts are design choices, not validated dimensions or a universal sequence. Their claim-level evidence and boundaries appear in [RI09-CL01 to RI09-CL12](/research/ri-09/claims/).

## 3. Keep the meanings of acceptance explicit

| Question | An observation that may answer it | What it does not establish on its own |
| --- | --- | --- |
| Was it received? | Identified recipient and delivery evidence | Understanding, agreement or a transferred obligation |
| Was it understood sufficiently? | Relevant discussion, questions or another suitable demonstration | Factual correctness, consent or authority |
| Was there agreement? | Attributable assent to a stated proposition or proposal | Acceptance of every task or permission for every action |
| Was responsibility accepted? | A commitment to undertake a specified contribution, with scope and conditions | Completion of that contribution or acceptance of the whole service |
| Was delivered work accepted? | An appropriate recipient's assessment of a stated output against an applicable criterion | Correctness beyond the assessment, acceptance of wider work or a later benefit |
| Was action authorised? | A decision within a stated mandate, scope and conditions | Execution or a beneficial outcome |
| What happened afterwards? | Independent observation of action, receipt, consequences and burden | Proof that the artefact caused that result |

These questions can be answered in different orders, revisited or combined in a work system. Some do not apply. An explicit readback can help in a particular setting, but is not a universal requirement. A missing response is recorded as unknown or pending; it becomes acceptance only if a valid, applicable arrangement establishes that consequence. The record should identify that basis rather than silently manufacture agreement.

## 4. Optional structured records

Three pairs of blank CSV and JSON files accompany the [template](/downloads/research/ri09/OIBOK-RI09-Decision-Artefact-Template-v0.1-2026-12-31.md). They support a compact record or more detailed linkage when existing tools require it.

| Record | Row meaning | Main fields |
| --- | --- | --- |
| Artefact-decision relation | One specified relation between a versioned artefact and its claimed use | Existing case and record IDs; purpose; artefact ID/version; decision ID/question/holder; authority; relation role; evidence and limits |
| Criterion-disposition event | One applicable criterion or response event, with related IDs | Criterion/version/owner; event and recording times; response actor and type of acceptance; scope; conditions; action authority; unresolved work; responsible owner and next check |
| Change-follow-up event | One material change or later observation | Affected records; trigger; previous/current version; changed authority or obligations; action and outcome references; maintenance effort and review |

JSON uses null values and empty arrays in the blank files. CSVs contain headers only. Neither contains a success state, fictitious case facts or defaults that imply approval. Arrays should be encoded as JSON text within a CSV cell when exported. Include a time zone in a timestamp. A blank means unfilled, not absent, false, failed or not applicable. Use a short explanation for an unknown, an access limitation or a question that does not apply.

The files are interchange aids, not a production workflow, validated ontology or executable authority system. They do not enforce permissions, infer the correct response or replace the judgement of people responsible for the work. Link to existing records instead of copying sensitive or frequently changing content into another uncontrolled location.

## 5. A short fictional application

Imagine a service booking with a customer scope at version 2 and a scheduling pack still at version 1. The pack looks complete. The scheduling lead asks which scope the decision covers and identifies the mismatch. That question may lead to a corrected pack, a bounded acceptance of unaffected work, or a return for clarification, depending on actual authority and consequences.

A useful record would state which version was considered, what the scheduling lead accepted or declined, who owns the discrepancy and when it will be revisited. It would keep later service delivery separate. This is an invented illustration, not an observed Silvergum result or evidence that the proposed record works.

## 6. Proposed evaluation and stopping rules

Compare the prompts with competent existing practice using the same underlying work and proportionate support. Test correct interpretation, justified decisions, unresolved dependencies, actual actions, recipient consequences and total effort. A neat record or increased acceptance rate is not the success criterion: refusing an unsafe or unready request may be the appropriate result.

Revise or remove the addition if it duplicates existing controls, hides informal coordination, increases delay without useful information, encourages unsupported approval or shifts recording work onto people without benefit. Independent human critique, intended-user testing and prospective comparison are still required. The [study and integration plan](/research/ri-09/study-design/) specifies how to investigate these questions without treating publication as validation.
