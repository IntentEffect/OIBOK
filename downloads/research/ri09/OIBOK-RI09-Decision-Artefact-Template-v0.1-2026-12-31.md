# RI-09: Decision artefact and acceptance prompts

**Blank optional record, working edition 0.1. 31 December 2026.**

Use these prompts within your existing case or decision record when a material link is unclear. Complete only what the work needs. The record is an unvalidated candidate, not a mandatory workflow, score or evidence of successful review. The [specification](/research/ri-09/specification/) explains its use and the [study plan](/research/ri-09/study-design/) sets out proposed tests.

## Existing record

| Field | Entry |
| --- | --- |
| Case and decision identifiers; linked Outcome and Learning Record, if used | |
| Recorder, event time, recording time if later, time zone and record version | |

## Five questions

| Prompt | Entry and references |
| --- | --- |
| **Purpose and decision.** What is the artefact for, who needs it, and which decision or receiving contribution does it support? Who may decide and act? An exploratory or reference purpose is valid without an immediate decision. | |
| **Material and evidence.** Which artefact/version and sources were used? What is uncertain, absent, reported, inferred or inaccessible? | |
| **Applicable criteria.** What would make it adequate for this use, who set it, and which version applied? For a change, record its reason, authority, effective time and affected decisions. | |
| **Response and responsibility.** What was actually received, understood, agreed, accepted or authorised? What scope and conditions apply? If returned, refused, deferred or unanswered, who owns unresolved work and the next check? | |
| **Continuing use and burden.** What action or change triggers review? Which versions, decisions and obligations are affected? Who maintains the record, and what effort does it add? | |

These are separate questions, not a required sequence. Distinguish accepting responsibility for future work from accepting an already delivered output. No response means unknown or pending unless an applicable authorised arrangement explicitly gives it another meaning. Record that basis. Acceptance of a bounded task does not establish delivery of the whole service. Keep later actions and outcomes in the existing follow-up record. Where feasible, set criteria before the relevant judgement; describe actual timing honestly when an urgent decision is recorded later.

## Optional relation detail

Use another row only when the connection matters. A document can serve several decisions and a decision can use several documents.

| Artefact/version and decision or use | Relation and applicable criterion | Actual response, scope and conditions | Unresolved work, responsible owner and next check |
| --- | --- | --- | --- |
| | | | |
| | | | |

## Later observation

| Field | Entry |
| --- | --- |
| Action, recipient result, effort and evidence reference; limits or missing observations | |
| Material change, affected records and next review | |

Changing or retiring an artefact does not itself cancel a decision or release an accepted obligation. Preserve appropriate history and permitted access. A source link records provenance, not guaranteed truth. A blank field means unfilled, not failed, passed or not applicable.

## Structured versions

The three paired CSV and JSON templates cover an artefact-decision relation, a criterion-disposition event and a change-follow-up event. CSVs contain headers only; JSON values are null or empty arrays. They contain no observations or assumed approvals. Reuse existing identifiers, encode arrays as JSON text within a CSV cell, and include time zones for timestamps. Keep confidential evidence in its appropriate location and link it where permitted.

The underlying sources and limits are in the [appraisals](/research/ri-09/sources/) and [qualified claims](/research/ri-09/claims/). Human review and comparative field evaluation have not been conducted.
