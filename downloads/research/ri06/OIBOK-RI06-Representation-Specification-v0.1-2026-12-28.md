# Organisational ontologies: a candidate representation and evaluation specification

**Research initiative:** RI-06  
**Working publication edition:** 0.1, 28 December 2026, Australia/Sydney  
**Status:** OIBOK design synthesis for independent review and pretesting. This document specifies a candidate approach. It is not a deployed ontology, an executable access-control policy, a conformance certification or a validated organisational-intelligence instrument.

## 1. Intended use

Use this specification when a recurring work problem depends on incompatible meanings, missing relationships or loss of context across people or systems. Examples include different interpretations of a completed handoff, uncertain responsibility for an exception, and difficulty establishing which source or rule applied to a decision.

Begin with the work question. A glossary, a table with stable identifiers, a conventional data schema or a better process may be sufficient. Introduce more formal structure only when its additional contribution can be explained and tested. The existing Guide already makes this comparison; RI-06 makes its semantics, evidence boundaries and test record more explicit. The [review](/research/ri-06/review/) and [source appraisals](/research/ri-06/sources/) distinguish the supporting literature from these proposed design decisions.

Use existing case, decision, handoff and outcome identifiers. Link to authorised evidence in its controlled location instead of copying confidential material into a public model. Select the relevant fields from the [blank evaluation record](/downloads/research/ri06/OIBOK-RI06-Representation-Evaluation-Template-v0.1-2026-12-28.json); a completed record need not use every field.

## 2. Establish the representational commitment

A representation profile should state its purpose, users, scope, questions, concepts, relationships, assumptions and supported operations. The profile is a documented agreement about interpretation within a declared setting. It does not imply that every participant agrees about all organisational matters.

| Design decision | What to make explicit |
| --- | --- |
| Work boundary | The workflow, organisational unit, participants, recipients, decisions and period covered; relevant exclusions. |
| Competency questions | Questions the representation should help answer, including expected unknown, disputed or out-of-scope responses. |
| Meaning | Local labels, definitions, examples, counterexamples, units and relationships; distinguish an entity from an assertion about it. |
| Evidence | Source identifier and version, who asserted or transformed the information, access restrictions and verification status. |
| Time | When a statement applies, when it was observed or recorded, and when it was superseded. |
| Authority | The separate evidence for a role, appointment, delegation, action permission and review decision. |
| Change | Who may propose, review and release a change, how affected mappings and consumers are identified, and how old interpretations remain traceable. |
| Evaluation | Simpler alternatives, independent criteria, reserved cases, total effort, adverse outcomes and the decision that the comparison will inform. |

Competency questions follow an established ontology-engineering approach, while this organisational recording convention is an OIBOK proposal [RI06-F01]. Do not infer an empirical benefit from completing the table.

## 3. Candidate concepts and distinctions

The following concepts are a starting profile, selected for a bounded application. They are not a claim that OIBOK has discovered the only correct enterprise ontology. Existing domain models and standards should be reused where their semantics fit. Local terms may remain distinct when a common label would conceal a consequential difference.

| Concept or distinction | Candidate interpretation |
| --- | --- |
| Organisation and organisational unit | A named collective or unit with a declared boundary. Organisational identity and changes require explicit local rules. |
| Person or software agent | An actor that participates in an activity. Agent type does not establish competence, responsibility or permission. |
| Role, post and membership | A role describes a function; a post can exist without a current occupant; membership connects an actor with an organisation for a scope and time. |
| Work episode and activity | A bounded instance and the work performed within it. A process specification is separate from evidence that the activity occurred. |
| Claim and evidence reference | An assertion with its source, status and scope, linked to evidence. A recorded assertion is not automatically a verified fact. |
| Decision and decision-time context | The choice made and the information, rules, alternatives and authority available when it was made. Later knowledge must remain distinguishable. |
| Delegation and action permission | A separately evidenced, scoped and time-sensitive basis for an actor to act. Reporting lines and technical ability are insufficient substitutes. |
| Commitment and handoff | An undertaking and transfer of responsibility, with a named receiving party and criteria where relevant. Submission, receipt and acceptance are different events. |
| Output, acceptance and outcome | Produced work, evidence of acceptance by the relevant recipient, and the later consequence being evaluated. Do not collapse these into a single success flag. |
| Mapping and version | A reviewable relationship between terms or records, with scope, direction, justification and lifecycle. Similar labels are not a sufficient basis for identity. |

W3C ORG supplies reusable structural concepts but explicitly leaves important accountability and empowerment nuances outside its core coverage [RI06-F03]. The additional decision, commitment and acceptance distinctions above are OIBOK application choices. They need domain review and must align with the actual organisation's rules.

## 4. Claims, sources and uncertainty

Preserve at least the distinction between an assertion and its current assessment. A local implementation may use states such as asserted, corroborated, disputed, superseded and withdrawn, but it should define who can assign each state and on what evidence. These labels are candidate conventions rather than a validated universal scale. A confidence number supplied by an AI system is not a substitute for the evidence record.

When two sources disagree, retain the two claims and their scope. Do not silently overwrite one with the other, merge entities solely because their names match, or convert a model's preferred answer into an official decision. Where publication or retention is inappropriate, record a controlled reference and the applicable restriction rather than exposing the underlying content.

Provenance can identify the source and transformation of an assertion [RI06-F06]. RI-06 additionally requires an explicit appraisal of whether that source is relevant, current, trustworthy and authorised for the intended use. Provenance and authority are separate relationships.

For a significant inference, retain the inputs, applicable rule or model version, producing activity and review status. If a consumer cannot inspect the supporting evidence, it should receive a bounded answer with that limitation. A richly connected graph does not remove uncertainty.

## 5. Time, scope and changing rules

Represent the time a statement concerns separately from the time it entered the record. This can be implemented using simple date columns; a specialised database is not required by this specification. Record timezone and precision where they change interpretation. Unknown dates remain unknown.

For example, a delegation recorded on Tuesday may have taken effect on Monday. Distinguish retrospective evidence about what authority was valid on Monday from evidence the actor could access when deciding. A later record can inform the first question without establishing the second. If the effective date is disputed, the model must preserve that dispute.

For a changed rule or definition, identify the superseded version, transition date, affected cases and consumers, required revalidation and accountable owner. Decide whether historical queries need the old interpretation. A new definition should not silently rewrite the meaning of previously evaluated outcomes. Retirement, deletion and retention are explicit organisational decisions, with controlled handling of sensitive data.

## 6. Authority and action

The representation may record evidence that authority exists. It does not create that authority. An operational system must enforce the organisation's actual access and action policies at execution time, including relevant scope, conditions, expiry and revocation. This specification does not replace that enforcement system.

A conservative operational rule may stop an action when required authorisation evidence is absent. That does not mean the representation has proved that no authorisation exists anywhere. Record both the operational decision and the evidential limitation. Consultation, notification, recommendation, approval and acceptance should have separate meanings where they affect the work.

Authority tests should include an expired delegation, a role without a current occupant, a change in policy, a disputed source and an attempted action beyond the stated scope. Use authorised simulations or test fixtures where a real action would be inappropriate. Successful simulations establish only the tested behaviour.

## 7. Mapping and interoperability

Specify each exchange as a producer, consumer, profile version, input record and intended interpretation. Test that the receiving implementation preserves the distinctions that matter, including identifiers, units, time, missing values, disagreements and the status of authority evidence. Check round trips where loss in a return exchange could affect the work.

Use mapping relations deliberately. A broader concept, a narrower concept, a close conceptual match and an identity assertion do different work. A mapping can depend on a workflow or period; it may require review after either source changes. SKOS offers defined conceptual mapping relations, but neither label similarity nor a conceptual match establishes that two real-world records identify the same entity [RI06-F04].

Record unmapped cases and information lost in translation. A standards implementation report can document historically reported support for specified features and exchanges [RI06-F08]; the organisation still needs to test its own producer-consumer pair and interpretation. If an automatic mapping is uncertain, retain a review path rather than treating the exchange as successful because the file parsed.

## 8. Separate the evaluation questions

These six questions describe different claims. They are not a maturity scale, a required sequence of scores or a basis for calculating overall intelligence.

| Evaluation question | Evidence and boundary |
| --- | --- |
| Can the representation express the required distinction? | Competency questions, examples and counterexamples. Coverage depends on the selected questions and reference interpretation. |
| Are the relevant axioms logically consistent? | Reasoner, declared semantics, imports and version. Consistency does not establish truth or the presence of every required record. |
| Does the supplied record conform to declared requirements? | Schema or shape validation, targets, input and rule versions, errors and warnings. Conformance is relative to what was checked. |
| Does an exchange preserve intended meaning? | Producer-consumer cases with independently checked interpretation, including incomplete and conflicting records. Parsing alone is insufficient. |
| Does use improve a bounded task or workflow? | Comparative accuracy, useful completion, accepted handoffs, effort, error and distribution, using independent criteria. Identify the whole intervention. |
| Does the change support durable organisational capability or outcomes? | Repeated and later cases, different personnel or settings, independent outcomes, costs and competing explanations. A task result does not establish this claim. |

OWL's open-world semantics and SHACL's graph-validation role motivate the distinction between logical and record checks [RI06-F05; RI06-F07]. The complete six-question framework is RI-06's proposed synthesis and remains open to revision.

## 9. Minimum test design

Create competency questions from the work before adding model structure. Each question should have an intended user, decision or task, expected answer type, reference evidence, relevant time and scope, an acceptable abstention or unknown response, and a planned assessment method. Keep the reference judgement independent of the system's own output wherever feasible. Record disagreement between domain assessors instead of forcing a single label without explanation.

Reserve representative cases that model builders do not use to develop or tune the representation. Include ordinary work, meaningful exceptions, missing or contradictory information and changed rules. Once a reserved case is used for repair, mark it as exposed and obtain fresh evaluation cases. A repeated question about the same underlying case is not necessarily a new independent observation.

Compare feasible alternatives rather than assuming the richest model is the treatment of interest. Examples are current practice, improved source records, a shared vocabulary, vocabulary with definitions, and relationships or constraints. Hold source access, training, interface, model version and information budget comparable where the question is the incremental contribution of representation. If they must differ, describe the treatment as a package and measure its total contribution.

The [competency-question worksheet](/downloads/research/ri06/OIBOK-RI06-Competency-Question-Worksheet-v0.1-2026-12-28.csv) is blank. The separate [illustrative test scenarios](/downloads/research/ri06/OIBOK-RI06-Illustrative-Test-Scenarios-v0.1-2026-12-28.csv) contain proposed expected behaviour only. No test has been run by creating those files.

## 10. Effort, usability and governance

Count source cleaning, elicitation, domain participation, model construction, mapping, training, operation, review, correction, migration and retirement. Keep creation cost separate from ongoing cost and identify who bears each. A retrieval-time improvement may coexist with more preparation or downstream review. Estimate uncertainty and disclose missing cost categories.

Give affected practitioners a route to challenge definitions, mappings and exclusions. The representation should allow a legitimate local view to remain different where that difference affects responsibility or consequences. Governance needs an accountable semantic owner, domain reviewers and a way to resolve material disputes; the appropriate roles depend on context and should not become an unnecessary standing committee for a small workflow.

LLM assistance may generate candidate terms, questions and mappings. Record the relevant model and source versions, then subject the candidates to the same domain, technical and operational tests as manually prepared material. AI generation is a construction method, not an evidence grade or permission to publish organisational truth.

## 11. Optional record and interpretation rules

The JSON template has sixteen optional groups: scope; competency question; representation; sources; mappings; time; authority; claim assessment; technical checks; exchange; comparison; exposure; task/workflow observations; effort and distribution; change; and review. All observation values are null. Null means unspecified, not false, failed or zero. The metadata describes the blank template and is not an organisational observation.

Use the minimum subset needed for the decision. Do not require a new form when the same information is already present in an authorised case or evaluation record. An identifier can refer to that record. The template is not a JSON Schema, a SHACL shape or a formal ontology; selecting an implementation requires a separate engineering decision.

Adopt, revise, simplify, defer or retire the representation based on the declared purpose and evidence. Set domain-specific acceptance conditions before the comparison where possible. No universal accuracy threshold, graph size, ontology completeness percentage or return-on-investment claim is supplied here.

## 12. Research status and connected material

The [study pathway](/research/ri-06/study-design/) specifies independent review, feasibility, comparison and persistence work. RI-02's assessment boundaries, RI-03's decision criteria, RI-04's performance evaluation and RI-05's human-AI comparisons remain relevant. RI-06 supplies a candidate mechanism and a way to inspect it; none of these specifications independently validates the full OIBOK model.

Original OIBOK text is licensed under CC BY-SA 4.0, subject to the project's [licensing policy](/licensing/). Source citations do not relicense third-party material. The [publication record](/research/ri-06/publication-record/) identifies the accepted working integration and checks completed.
