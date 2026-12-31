# The work hiding behind your AI inventory

**Clayton Read · 31 December 2026**

Imagine a service business reviewing its AI rollout. Two applications are available, staff have completed the training, and the demonstration looked convincing. A booking assistant prepares a response in seconds. Just before that response goes out, an experienced coordinator checks a separate calendar, repairs the proposed time and phones a colleague who knows which jobs need extra preparation. The response reaches the customer because that work happens too.

This is an invented example, but it exposes a practical assessment problem. Calling the arrangement an autonomous booking capability would hide work on which it depends. Calling it a failed capability because a person repairs the output would hide something equally consequential: the organisation may already have a functioning, assisted service. The useful inquiry starts with the configuration that actually does the work, its limits and the cost of sustaining it.

That is the focus of [RI-08](/research/ri-08/), OIBOK's review of capability awareness and gap classification. It builds on the existing capability chapter and corrects a passage that treated manual repair and expert support too categorically as evidence of non-capability. The revised question is more useful for an operator: **what can this arrangement do, under which conditions, and what evidence supports that claim?**

## Give the count a purpose

Return to the imagined business. Both applications use the same model. One application has a test deployment and a production deployment; the other has a production deployment. They support booking and follow-up work. An inventory could therefore contain several perfectly reasonable counts:

| What is counted | Count in this invented example | What the entry helps identify |
| --- | --- | --- |
| Underlying model | 1 | A shared technical dependency |
| Applications | 2 | The tools staff encounter |
| Deployments | 3 | Separate operating configurations, including the test environment |
| Workflows | 2 | The work affected by the tools |

Each count answers a different question. Adding them produces a number with no clear organisational meaning. A procurement review needs to know what is bought and supported. A deployment review needs to know which configuration is live. A capability review needs to know whether the required work can be performed within the conditions that matter. The relations between the entries help connect those questions.

Established guidance already recognises relevant distinctions. The UK Algorithmic Transparency Recording Standard separates an algorithmic tool from the broader operational process and allows a tool to contain multiple models. The OECD classification framework includes context, data, models and tasks among its dimensions. RI-08's practical inference is to put the inventory's purpose, unit, boundary and date beside its count. That makes the number inspectable before it travels into an executive slide. [Source appraisals RI08-I06 and RI08-I08](/research/ri-08/sources/).

## Keep the person in the picture

The coordinator in our example is doing knowledge work, checking dependencies and resolving exceptions. If that support is reliable and available, it can form part of the service's actual capability. It also creates questions about workload, authority, continuity and whether another team can use the arrangement. These questions deserve their own evidence.

The distinction matters because a resource and an organisational ability are different objects. Helfat and Winter's conceptual account separates reliable performance of an activity from economic superiority, and treats organisational ability as more than possession of an isolated asset or individual skill. Other capability theories set different thresholds. A practical assessment needs to declare its criterion instead of borrowing the word capability as if every reader means the same thing. [Helfat and Winter, 2011](https://doi.org/10.1002/smj.955).

Workarounds also deserve investigation before judgement. Ferneley and Sobreperez's two-case study describes adjustments that helped work proceed and adjustments that distorted formal records. The interpretation depended on the work and the people affected. That finding offers a reason to ask who performs the repair, what it achieves, what it conceals and who carries its cost. It supplies no blanket approval for informal work. [Ferneley and Sobreperez, 2006](https://doi.org/10.1057/palgrave.ejis.3000629).

For the booking example, an honest claim might be quite narrow: this team can prepare and check these requests with the coordinator's support, during these hours. Unassisted operation and use by another team remain separate claims. Naming that boundary gives someone a concrete decision about support or further testing.

## A gap needs an explanation worth testing

Suppose the business wants faster responses and proposes more training. Training might help. It might leave the actual constraint untouched if the coordinator is compensating for stale availability data, an unclear rule or a missing handoff. Several of those conditions could coexist, and the first visible symptom may not identify the cause.

Write down the observed problem before selecting the remedy. Then separate possible explanations from the evidence needed to distinguish them. For this invented case, inspecting corrected bookings could show whether errors cluster around outdated calendar entries, unusual preparation requirements or misunderstanding of the tool. That inquiry could support a change to data, the process, training or the technology. It could also show that the current human check is a useful part of the arrangement and needs proper support.

RI-08 proposes a record for that investigation. It remains an unvalidated candidate, with comparison and intended-user testing still to come. Established work-system approaches already examine connected people, activities, information and technology; OIBOK needs to demonstrate that its particular prompts add useful information at an acceptable cost. [Alter, 2013](https://doi.org/10.17705/1jais.00323).

## Carry the claim beyond the demonstration

A successful demonstration gives you evidence about a demonstrated configuration. Decisions about live work require attention to the conditions that can change its behaviour. D'Amour and colleagues showed that models with similar standard test performance could differ on application-relevant stress tests. That is a bounded computational finding, but it gives a clear reason to specify which behaviours matter beyond the headline benchmark. [D'Amour et al., 2022](https://jmlr.org/papers/v23/20-1335.html).

The booking service also needs ordinary continuing support. Who notices that the calendar feed has stopped updating? Who can change the arrangement when the coordinator is unavailable? What dependent work remains if a supplier is replaced? NIST's AI RMF 1.0 includes monitoring, non-AI alternatives, disengagement and decommissioning among its recommended practices. Those recommendations inform the questions; writing the answers down does not establish that the arrangements work. [NIST, 2023](https://doi.org/10.6028/NIST.AI.100-1).

Start with one consequential claim and a short review:

1. **Describe the work.** Name the activity, unit, conditions and criterion.
2. **Show the configuration.** Include people, tools, information, manual support and dependencies.
3. **Separate the evidence.** Record what was reported, observed or tested, plus failures and unknowns.
4. **Investigate the constraint.** Keep the symptom, competing explanations and proposed remedy distinct.
5. **Set the next check.** Identify what would justify keeping, changing or retiring the arrangement, including the effort required.

Use existing records wherever they already answer the question. The [Capability Evidence Record](/research/ri-08/specification/) is there to help make a decision, and its fields can be reduced to fit the work.

The coordinator should be visible in the capability claim before anyone plans around their absence. Once the real support is visible, the business can decide whether to strengthen it, redesign it or test an alternative. That is a more useful starting point for investment than a larger total on the AI inventory.

## Research and status

This article uses an invented example and draws on the [RI-08 review](/research/ri-08/review/), [source appraisals](/research/ri-08/sources/) and [qualified claim ledger](/research/ri-08/claims/). The associated records are proposed practice aids. Independent human review, intended-user testing and prospective field validation remain outstanding.
