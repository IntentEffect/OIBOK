# Your AI needs to know what ‘done’ means

Imagine an AI assistant that sends an invoice as soon as a job is marked complete. The field team has finished the work, the record contains every required field and the automation runs exactly as configured. There is one awkward detail: in this business, billing requires customer acceptance, and the customer has not accepted the job. “Complete” meant the crew could pack up. The system treated it as permission to send the bill.

That is an uncomfortable time to discover how much meaning you have squeezed into a status field. The people involved may understand the distinction perfectly well. They may even resolve it every day through a phone call, a quick check with the account manager or knowledge of a particular customer. Give software the next action, and those quiet human contributions become requirements someone has to make explicit.

This is where organisational ontologies become interesting. They offer a way to describe the things a business works with, the relationships between them and the distinctions that matter when work moves from one person or system to another. OIBOK’s [RI-06 review](/research/ri-06/) asks how that representation can contribute to organisational intelligence. The invoice example gives the question some teeth: can the system explain what happened, what remains uncertain and what permits the next action?

## One word is carrying three meanings

In our hypothetical service business, the technician is recording that the physical work has finished. The account manager needs evidence that the customer has accepted the result. Finance needs to know whether the conditions for billing have been met.

An ontology could represent the job, the work performed, the acceptance evidence, the responsible people and the applicable billing conditions. It could make the relationships between them explicit enough to query or check. “Work performed”, “customer acceptance recorded” and “invoice authorised” would then have their own meanings, with a place to record the evidence for each transition.

The authority question still needs an answer. A record saying someone is an account manager does not, by itself, establish that they can approve this invoice today. You need the actual delegation or policy, its scope, any conditions and whether it is still in force. A source can also tell you where an assertion came from while leaving its accuracy unresolved. RI-06 treats these as distinct questions about [representation, provenance and authority](/research/ri-06/representation-specification/).

A tidy model can encode a muddled agreement with impressive precision. The useful work starts when somebody asks what each relationship actually entitles the next person or system to conclude.

## Give the ontology a job you can recognise

“Build an ontology of the organisation” is a generous invitation to spend time. A more useful brief might be: **“For this job, what acceptance evidence was available when the invoice was authorised?”** Now there is something specific to build towards. You can identify the records needed, the missing information and the people who can judge an answer.

Ontology engineers call questions like this *competency questions*. They make it possible to check whether the model answers the questions it was built for. In the reviewed TOVE methodology, they connect the questions an ontology should answer with its design and evaluation. The practical attraction is straightforward: the representation has a job description. [The RI-06 source review](/research/ri-06/sources/) explains the method and its limits.

This also gives simpler options a fair hearing. A shared glossary and a few well-designed fields might resolve the problem. Existing database queries might already expose the necessary relationships. A formal ontology might earn its place where different systems need explicit shared meanings or more complex relationships. Put those options beside one another and ask what each enables, what it leaves unresolved and who will maintain it.

## Six questions to ask before the demo becomes the workflow

It is tempting to treat a successful query as the end of the conversation. The invoice example shows why the conversation needs to continue. A record can satisfy its structural checks while relying on an expired approval, and a consistent model can still represent the wrong interpretation of “complete”.

RI-06 separates six questions. Use them to examine a proposed representation in the work where it is meant to help:

1. **Have we represented what the question needs?** Can the model distinguish work performed, customer acceptance and billing authority? If one of those concepts is missing, a polished answer may conceal the gap. This is the question of representation coverage.

2. **Do the formal rules hold together?** For a formal ontology, check logical consistency under its declared assumptions and semantics. Be clear about which rules were tested. Consistency alone cannot tell you whether the customer actually accepted the work.

3. **Do the records meet the stated requirements?** Check the required fields, relationships and other constraints against the actual records. An acceptance field can be filled in even when the evidence behind it is wrong or out of date. Record conformance and factual accuracy need their own evidence.

4. **Does the meaning survive the handoff?** When the job moves from the service system to finance, does “accepted” retain the intended meaning? Check the mapping, the relevant versions and what the receiving system can infer. A familiar label is a poor substitute for that conversation.

5. **Does it help people complete the work?** Compare the proposed arrangement with a feasible alternative. Look at whether invoices are released at the right time. Track avoidable delays, errors, review effort and corrections, including the work of explaining and maintaining the representation.

6. **Does the benefit last when conditions change?** Examine what happens when a different person takes over, a policy changes or another team uses the records. A useful result in one episode leaves the question of durable organisational capability open.

These questions require different evidence. They are not a maturity ladder or a score to total up. Their value is in making it harder to slide from “the model passed a technical check” to “the organisation now makes better decisions” without examining what happened in between. The [representation specification](/research/ri-06/representation-specification/) sets out the distinctions in more detail.

## Count the work around the representation

Imagine the demonstration of this invoicing workflow. The person running it knows which customer has an unusual contract, which approval is old and which status can be trusted. Each time they fill in a gap, the demonstration gets a little smoother. Before handing the workflow to someone else, ask how much of that understanding is available to the next operator or system.

This is a useful way to read the industrial evidence. The [Statoil and Siemens reports reviewed in RI-06](/research/ri-06/sources/) describe semantic access arrangements that combine ontologies, mappings, query interfaces and existing data. They offer bounded evidence about particular information tasks. Some reports also reuse the same small pilot samples, so the papers cannot simply be counted as separate demonstrations of an organisational effect.

The practical implication is to assess the whole arrangement. Someone must define the terms, resolve disputed mappings, inspect source changes and decide what to retire. If the query gets quicker while that work expands elsewhere, you need to see both sides of the result. Put the review and maintenance effort on the same page as the benefit you hope to achieve.

AI assistance belongs in that calculation too. The reviewed LLM studies show ways to draft candidate ontologies and help elicit questions, while leaving modelling and evaluation errors to address. A small manufacturing-log preprint did not establish an overall advantage from richer ontology structure in the task it tested. Those findings support inspecting the generated model and comparing alternatives; they do not settle the value of ontologies across other tasks. [Evidence and limitations](/research/ri-06/review/).

## Start with the handoff that keeps coming back

Take one recurring problem into the next conversation: an invoice released too early, a booking repeatedly returned, a request that changes meaning between teams. Bring a few actual records and the people who produce and receive them. Ask each person what the key status means, what evidence supports it and what they believe it permits someone else to do.

Write one question that would help them decide the next action. Then compare a small change to the existing records with the more structured option you are considering. Agree in advance what would count as useful improvement, how you will capture extra effort and what would make you revise or stop the change. The [Guide and Companion](/guide/) and [RI-06 worksheets](/research/ri-06/) provide places to record that inquiry.

Return to the invoice. A useful system should be able to distinguish a crew finishing its work from a customer accepting it, show the evidence available at the relevant time and identify the authority for billing. When something is missing, it should make the gap visible so the right person can resolve it. The next action depends on what “complete” allows the business to do. That is a consequential definition to leave to guesswork.

---

*Research note: This article draws on OIBOK RI-06, an AI-assisted bounded review of 18 source records. The invoicing scenario is hypothetical. The worksheets and study pathway are proposed aids; independent human methodological review and field validation remain open. Read the [full review](/research/ri-06/review/), [source appraisals](/research/ri-06/sources/) and [study plan](/research/ri-06/study-design/).*
