# When an organisational ontology helps

Suppose two teams agree that a job is "complete". One means the work has been performed. The other means the customer has accepted it, the evidence has been filed and the invoice can be issued. The same word hides several different claims.

This hypothetical example shows a problem an organisational ontology might help address: making selected meanings and relationships explicit. It also shows why the model alone is insufficient. Someone still has to establish what happened, who can accept the work, which conditions apply and what to do when the records disagree.

OIBOK's [RI-06 review](/research/ri-06/) examines this relationship between organisational intelligence and organisational ontologies. Its practical conclusion is to give a representation a specific job, then test whether it helps people do that job. More formal structure is a design option whose value needs evidence.

## Begin with a question that matters

A useful starting question might be: "For this job, what evidence of acceptance was available when the invoice was authorised?" Answering it may require a job identifier, an acceptance record, a responsible person, the applicable authority, a timestamp and a source.

That is more precise than asking for a model of the whole organisation. It also makes comparison possible. Could a small shared glossary and a structured record answer it adequately? Does the existing database already contain the necessary relationships? Would formal rules or shared mappings solve a recurring problem that those alternatives leave unresolved?

The competency-question approach has a long history in ontology engineering. The reviewed TOVE methodology links intended questions to ontology design and evaluation. It offers a way to make scope examinable, not evidence that any particular ontology improves an organisation's outcomes. [Source RI06-F01; review and access limits](/research/ri-06/sources/).

## Keep different kinds of success separate

A representation can be logically consistent while containing an outdated assertion. A record can satisfy its required fields while being wrong. A query can return the expected example while leaving the real user's question unanswered.

RI-06 separates six evaluation questions: coverage of the selected representation, logical consistency, record conformance, meaning preserved in exchange, utility for the task or workflow, and durable organisational capability or outcomes. They are different questions, not levels of intelligence. The representation specification explains what evidence could address each one. [RI-06 specification](/research/ri-06/representation-specification/).

This distinction matters when selecting technical components. The W3C organisational vocabulary represents aspects of organisational structure; it does not supply a complete account of empowerment or accountability. OWL's logical interpretation and SHACL's record constraints serve different purposes. Provenance records where a claim came from; it does not certify its truth or the source's authority. [Sources RI06-F03, F05, F06 and F07](/research/ri-06/sources/).

## Do not erase disagreement to create a tidy model

An organisation can have more than one legitimate definition of a term. A service team, finance team and customer may interpret completion differently because their work and obligations differ. A useful representation can preserve those scopes and record the conditions for moving between them.

Carlile's study of knowledge boundaries in a manufacturing organisation describes how shared objects can support representing, learning about and changing knowledge across functions. It is one qualitative organisational study, not a controlled test of a formal ontology. Its relevance here is the attention it gives to practice and interests when knowledge crosses a boundary. The Enterprise Ontology report also records uneven practical use and trade-offs between the quality of descriptions and the effort of producing them. [Sources RI06-R02 and F02](/research/ri-06/sources/).

For OIBOK, this supports keeping a claim's source, scope, time and uncertainty visible. A mapped term should not silently become proof that two records describe the same thing. A modelled role should not silently become permission to act.

## Compare the whole arrangement

Industrial work on ontology-based access at Statoil and Siemens offers useful evidence about specified information tasks. However, the reviewed papers describe related pilots and bundled arrangements, including query interfaces, mappings and existing data. Some reports reuse the same small user samples. Counting those papers as separate organisational replications would exaggerate the evidence. [Sources RI06-E01 to E03](/research/ri-06/sources/).

The comparison should therefore include the effort to create, explain, review, correct and maintain the representation. It should also ask who can challenge an assertion and what happens when a mapping or source changes. A quicker query may be valuable, but it is only one part of the work.

Recent LLM studies add another reason to inspect the result. They demonstrate ways to generate candidate ontologies or help elicit questions, while retaining limitations in modelling adequacy and evaluation. A small manufacturing-log preprint did not establish an overall advantage for its ontology condition in the particular task studied. That is a bounded result, not a universal verdict on ontologies. [Sources RI06-E05 to E07](/research/ri-06/sources/).

## What changes in OIBOK

RI-06 extends existing guidance on shared vocabulary and evaluation. The working chapters and glossary make the technical distinctions clearer. Guide 0.7.11 adds a compact prompt to examine the six questions separately, and the Companion offers blank rows for recording the relevant evidence. The research package includes an optional evaluation template, a blank competency-question worksheet and hypothetical scenarios for planning future checks.

No new field study was conducted. The templates are blank, the scenarios have not been executed and the proposed comparisons remain future research. The current contribution is a more explicit way to decide what a representation is for, test its limits and avoid treating a well-formed model as evidence that an organisation has become more intelligent.

[Read the complete RI-06 publication](/research/ri-06/) · [Read Guide 0.7.11](/guide/) · [Review the proposed evaluation pathway](/research/ri-06/study-design/)
