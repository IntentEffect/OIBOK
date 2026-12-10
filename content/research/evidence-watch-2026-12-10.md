# OIBOK evidence watch · 10 December 2026

**Assessment date:** 10 December 2026 (Australia/Sydney). **Editorial evidence supplement:** 0.1. **Publication:** deployed 10 December 2026 at 21:35:38 AEDT; live pages and downloads verified at 21:36:57 AEDT. The [publication record](#publication-and-implementation-record) retains preparation history and records what is now published.

This targeted update appraises five primary sources on delegated authority, knowledge representations, agent teamwork and concurrent changes to shared plans. Four were published or submitted on 6–9 December. The fifth, submitted on 4 December, was not covered in the [previous watch](/research/evidence-watch-2026-12-04/). Publication dates are distinguished from the periods in which data were collected.

The practical additions concern how an organisation changes a delegation, tests a representation on unfamiliar work, compares the full effort of alternative arrangements and investigates coordination failures. They are OIBOK editorial applications to evaluate. The research release remains **1.0**, and its eleven propositions retain their existing wording and evidential status.

## Source appraisals

### EW-1210-01

**Daniel Feulner et al., [Task Delegation towards AI Agents: An Organizational Perspective](https://link.springer.com/article/10.1007/s10796-026-10847-8). Published 9 December 2026, Information Systems Frontiers.**

Two literature reviews and 14 expert interviews develop an organisational delegation framework, including monitoring and reclaiming decision rights. This qualitative synthesis does not test intervention effects. Publisher full-text methods, framework and conclusion inspected.

### EW-1210-02

**UTS Human Technology Institute, [The State of AI Governance in Australia 2026](https://www.uts.edu.au/globalassets/shared-media/documents/research/hti/uts_hti-saga-report.pdf). Released 7 December 2026; [official announcement](https://www.uts.edu.au/news/2026/12/the-state-of-ai-governance-in-2026-what-australian-organisations-can-learn-from-their-peers).**

The report combines survey evidence and operational guidance. Its main survey sampled 419 decision-makers in late 2025, with larger organisations overrepresented; the comparison with 2023 does not track the same firms. Guidance addresses authority, intervention, remedy and review triggers. Official methodology and printed pages 34–36 inspected. This supplies governance recommendations, not causal evidence that a specified recovery process works.

### EW-1210-03

**Yisen Gao et al., [OntologyBench: Benchmarking How Agents Construct, Utilize, and Refine Ontologies for Enterprise Data](https://arxiv.org/abs/2612.10226v1). Submitted 7 December 2026; preprint. [Full text](https://arxiv.org/html/2612.10226v1), construction, downstream evaluation and repair results inspected.**

The benchmark contains 109 data units and 311 audited analytical questions. Verified reference ontologies improved tested solvers by 8.2–13.2 percentage points. Automatically constructed versions produced no significant downstream gain under the tested conditions; inaccurate mappings and joins could impair results. Repair improved some familiar cases without significant overall gains on withheld questions. These findings concern selected structured-data tasks, model configurations and a particular ontology format. They do not establish general superiority of ontologies, demonstrate organisational learning or compare complete operational costs in a deployed organisation.

### EW-1210-04

**Zihan Chen, Di Zhu and Lei Nico Zheng, [Do AI Agent Teams Earn Their Keep? What Recursive Collective Intelligence Can Take Over from Human Oversight](https://arxiv.org/abs/2612.09314v1). Submitted 6 December 2026; working-paper preprint. [Full-text](https://arxiv.org/html/2612.09314v1) methods, comparisons and limitations inspected.**

The observational analysis covers 45,471 software-work episodes from 463 developers, January–September 2026. Delegation was associated with fewer subsequent failure reports, while steering corrections did not detectably decline. An estimated-cost comparison favoured giving a single agent further feedback over one delegated attempt. Publicly shared sessions, one coding-agent family and non-random delegation limit inference. The next developer message is an outcome proxy; human inspection time was not measured. Proposed mechanisms are partly inferred. This is neither a randomised field trial nor evidence that agent teams universally increase or reduce total work.

### EW-1210-05

**Shun Cao, [Diagnosing Coordination Failures in Multi-Agent LLM Systems: Plan Visibility, Revision Timing, and Task-Specific Remedies](https://arxiv.org/abs/2612.06884v1). Submitted 4 December 2026; preprint. [Full-text](https://arxiv.org/pdf/2612.06884) experimental design, results and limitations inspected.**

Experiments involved 1,817 simulated organisations of 14 agents. Effects of shared visibility depended on revision timing and task: simultaneous changes could undermine coordination, while sequential revision helped in selected tasks. These are computational results from two model families in low-deliberation settings. Agents were homogeneous within each organisation, lacked independent persistent memory and were not explicitly told how many others would revise concurrently. The main design used eight paired worlds per condition. The results do not establish a universal information-sharing policy or show that human organisations should abandon transparency or parallel work.

## OIBOK implications and revision status

### Editorial judgement

The sources justify focused questions and comparisons within the existing account. They do not require a new definition of organisational intelligence, a new capability or a new overall score. Conceptual frameworks, descriptive field observations, controlled computational tasks and governance recommendations supply different kinds of support. None independently validates OIBOK.

The following mappings were checked against the [ten research chapters](/knowledge/#the-ten-chapters) and [eleven proposition notes](/research/integrated-evidence-notes/). Chapter numbers refer to the research chapters, not the Guide's eight chapters. The practical changes are original OIBOK applications; their effectiveness remains to be tested.

### Recommended changes and preparation status

**Priority.** Apply R01 and R02 first because they sharpen consequential delegation and knowledge-use decisions. R03 refines the existing evaluation comparison. R04 remains an exploratory computational exercise; it supplies no general instruction for human-team cadence. These priorities are editorial judgements about relevance, not a ranking of causal evidence strength.

| Recommendation | Evidence and OIBOK mapping | Practical amendment | Status at preparation, 10 December 2026 |
| --- | --- | --- | --- |
| **EW-1210-R01. Change delegation and recover the work** | EW-1210-01 and 02. Research Chapters 4–6, 9–10; OI-IP-004, 005, 008, 010 and 011. | Existing guidance covers authority, accepted handoffs and fallback. Add a worked distinction between future permission, unfinished action states and continuing obligations. Rehearse an owner change and check whether the receiving person has usable context, authority and capacity. | Evidence-note applications 04, 08 and 10 prepared in 0.7. Guide, Companion and Silvergum amendments prepared for edition 0.7.2: [return delegated work safely](/guide/decisions-and-handoffs/#return-delegated-work-safely), [Companion ownership transfer](/guide/companion/#record-an-exception-and-transfer-ownership) and [case-pack follow-up](/guide/silvergum/#8-proposed-follow-up-exercise-return-work-and-check-its-representation). The related [blog article](/blog/taking-work-back-from-ai/) is prepared as editorial commentary. |
| **EW-1210-R02. Test representations beyond the repaired example** | EW-1210-03. Research Chapters 2, 3, 7 and 8; OI-IP-003, 006, 007 and 011. | Existing guidance compares representation usefulness, accuracy and upkeep. Add cases withheld from construction and repair. Compare the revised representation with current practice and a credible simpler option on those cases, including failures and maintenance effort. | Note 03 application prepared in 0.7. Addition prepared in [Guide independent checks](/guide/work-and-knowledge/#reserve-work-for-an-independent-check), with [Companion knowledge-map prompts](/guide/companion/#check-a-shared-knowledge-map), for 0.7.2. No claim of generalisable organisational learning is made. |
| **EW-1210-R03. Compare the whole work arrangement** | EW-1210-04. Research Chapters 5, 7 and 10; OI-IP-005, 006 and 011. | Existing guidance measures the whole workflow and credible alternatives. Where agent teams are proposed, explicitly include a simpler arrangement with further feedback among the alternatives. Observe human clarification, inspection, waiting and rework alongside technology costs and recipient outcomes. | Note 06 application prepared in 0.7. Addition prepared in [Guide evaluation comparisons](/guide/evaluate/#compare-plausible-alternatives), with related Companion prompts, for 0.7.2. Comparable budgets are a design question, not proof that human effort is equivalent. |
| **EW-1210-R04. Examine who can revise a shared plan and when** | EW-1210-05. Research Chapters 5–6; OI-IP-005 and 009. | Existing guidance asks which coordination function an arrangement serves. Add a safe computational rehearsal tracing concurrent revisions. Compare feasible change arrangements while preserving necessary information, authority and response time. | Note 05 application prepared in 0.7. A proposed rehearsal is prepared in [Guide shared-plan revisions](/guide/decisions-and-handoffs/#rehearse-how-shared-plans-are-revised) and the Companion for 0.7.2. Its transfer to real organisational work remains untested. |

### Earlier recommendations with material developments

The [4 December assessment](/research/evidence-watch-2026-12-04/#oibok-implications-and-revision-status) remains the record of its original recommendations and publication stages. Only the following developments are carried forward here:

| Earlier recommendation | Material development in this edition | Limit on the status change |
| --- | --- | --- |
| **4 December R05, ontology and memory clarification** | EW-1210-03 adds a new computational comparison; the previously proposed note 03 addition is prepared in evidence notes 0.7, with a focused Guide comparison under EW-1210-R02. | This advances the representation-evaluation work. It does not establish that all proposed memory clarifications or any organisational learning intervention have been implemented or validated. |
| **4 December R01, agent coordination example, and R02, policy-change rehearsal** | EW-1210-R01 extends the connected booking into changed delegation and recovery. The prepared Guide package separates case states and preserves ownership while the arrangement changes. | This is a related, bounded extension. It does not declare the complete earlier R01 or R02 scope finished, and a prepared exercise is not evidence of a successful field rehearsal. |

Other earlier items are not re-reported as new findings. Their prior dispositions are not altered by omission from this watch. No independent review, pilot result or final publication of a previously abstract-only candidate is inferred.

### Publication and implementation record

**Prepared, 10 December 2026.** This editorial edition comprises the five source appraisals, the mapping and status assessment above, targeted additions to evidence notes 0.7, the related blog article 1.0 and linked practical amendments for Guide, Working Companion and Silvergum case pack 0.7.2. The practical publications retain their draft status. Preparation includes source checking and editorial consistency review; it is not independent subject review or field validation.

**Status terms.** *Prepared* means the specified amendment exists in the publication working copy. *Merged* means it is present in the publication source. *Published* requires a checked live page, its version and a dated verification record. No deployment or live-page check is claimed by this preparation entry. Record subsequent verified publication below, preserving this stage of the history.

**Published and verified, 10 December 2026.** [PR #25](https://github.com/IntentEffect/OIBOK/pull/25) merged as [53e3073](https://github.com/IntentEffect/OIBOK/commit/53e307310d9653635001de502e6f60a0b759e43f). The [publication workflow](https://github.com/IntentEffect/OIBOK/actions/runs/48526305614) completed deployment at **21:35:38 AEDT (10:35:38 UTC)**. Live verification completed at **21:36:57 AEDT**, covering 35 page, catalogue and download checks. The agent catalogue identifies that deployed commit. All nine current Markdown, Word and PDF downloads matched the verified publication files byte for byte.

| Recommendation | Verified publication |
| --- | --- |
| EW-1210-R01 | Blog article 1.0, evidence-note applications 04, 08 and 10, and the Guide, Companion and proposed Silvergum handback exercise are published. |
| EW-1210-R02 | Note 03 and the Guide and Companion reserved-case checks are published. |
| EW-1210-R03 | Note 06 and the Guide and Companion total-work comparisons are published. |
| EW-1210-R04 | Note 05 and the bounded Guide and Companion coordination rehearsal are published. |

The practical publications are **Guide, Working Companion and Silvergum draft 0.7.2**; the evidence notes are **0.7**. Publishing these amendments completes their editorial implementation. It does not establish that a local trial, independent subject review or field validation has occurred. Earlier recommendations retain the bounded dispositions recorded above.

The [research release 1.0](/research/release-record/), archived research components and canonical propositions are unchanged. The new watch and practical editions do not silently promote the proposed research 1.1 amendments.

## Follow-up implementation, 11 December 2026

The [11 December implementation record](/research/evidence-watch-2026-12-04/#implementation-update-11-december-2026) records verified publication of the remaining 4 December editorial scope in Guide, Working Companion and Silvergum draft 0.7.3, evidence notes 0.8 and workforce pilot and records 0.2. It extends the connected booking, clarifies boundary and source-validity choices, refines access-to-practice checks and adds the specific prediction-timing appraisal. The four 10 December amendments and their verified 0.7.2 publication above remain the dated record. No earlier paper is presented as newly published; field evaluation and the operational-legibility candidate retain their stated limits.

## Questions for a local trial

Choose a consequential case and specify the claim to examine before trying an amendment. For a booking, the desired outcome might be a usable appointment accepted by the recipient, with fewer returns and tolerable effort for the people delivering it. A successful tool action is only one observation within that inquiry.

If a delegation changes midway, record which future actions are now permitted, which pending actions must be resolved and which promises already require a response. Then ask a different responsible person to continue. Capture the help they needed and compare the result with ordinary recovery practice. Capacity limits, simpler rules or different staffing may explain the result better than the proposed record.

For a representation or agent-team comparison, retain inconvenient cases and failures. Keep assistance and task difficulty visible, and record the costs carried by colleagues or customers. A local improvement supports a local conclusion over the conditions observed. It does not establish a universal architecture, validate a maturity score or demonstrate durable capability beyond the cases and period examined.

## Source discovery and editorial method

This is a targeted evidence watch, not an exhaustive systematic review. This edition relies on publisher papers, primary preprints and an official university report. Public LinkedIn posts, blogs and newsletters can identify useful leads or challenges; claims used as evidence should be traced to an inspectable source and appraised at the appropriate level. This edition does not imply comprehensive access to LinkedIn feeds or private discussions.

Material AI assistance supported discovery, inspection of accessible primary passages, comparison with the current OIBOK publication, drafting and consistency checks. Source identity, dates and the claims retained here were checked at the access scope recorded above. The underlying datasets and analyses were not independently reproduced. There was no independent subject reviewer or organisational field validation for these amendments. Hypothetical examples and proposed exercises remain distinguished from findings reported by the sources.
