# OIBOK Weekly Evidence Watch: 4 December 2026

**Reporting period: 27 November–3 December 2026 (Sydney) · Editorial evidence supplement 0.1 · 4 December 2026**

Eight sources inform this targeted update. Selected primary full-text passages were inspected for seven; the operational-legibility candidate remains limited to its accepted abstract. The [source-check follow-up](#source-check-follow-up) records improvements over the initial appraisal. This was a targeted search, not a systematic review of all newly published research. The [27 November supplement](/research/evidence-watch-2026-11-27/) already addressed implicit coordination, shared understanding, task-grounded knowledge representation and persistent learning. This week's findings refine those topics. Research release 1.0 and its eleven propositions remain unchanged.

The priority order below reflects relevance to OIBOK and the usefulness of the possible refinement, separately from strength of causal evidence. Source identifiers remain stable across the appraisals and revision record.

| Priority | Source | Evidence type and significance |
| --- | --- | --- |
| 1 | EW-1204-01 · Organisational boundaries | Systematic conceptual synthesis; high relevance to context and coordination. |
| 2 | EW-1204-08 · Expertise and AI adoption | Interim qualitative report; high relevance to sustained capability, with limited causal inference. |
| 3 | EW-1204-02 · Cooperation Bench | Industry technical benchmark; concrete simulated coordination failures. |
| 4 | EW-1204-03 · CoworkerBench | Preprint benchmark; complementary separation of technical and organisational criteria. |
| 5 | EW-1204-05 · Continual orchestration | Preliminary computational experiment; targeted questions about adaptation. |
| 6 | EW-1204-04 · Olympia statement | Expert architectural agenda; theoretical context for representation and memory. |
| 7 | EW-1204-06 · Prediction and performance | Observational study; qualified empirical context and a useful appraisal example. |
| 8 | EW-1204-07 · Operational legibility | Accepted conceptual abstract; candidate pending fuller appraisal. |

**Implementation published, 11 December 2026:** the [amendment and verification record](#implementation-update-11-december-2026) records completion of the defined editorial scope of R01–R06 and the retained R07 deferral. The reporting period and source appraisals below retain their original dates.

## Ranked source appraisals

### EW-1204-01 · Organisational boundaries

Ian Hedges, Neil Turner and Kate Davis. [From vertical levers to horizontal effects: a conceptual model of multilevel inter-group boundary work within organizations](https://link.springer.com/article/10.1007/s11846-026-01083-0). Review of Managerial Science, **27 November 2026**. Peer-reviewed systematic literature review; publisher full-text methods, framework and limitations inspected.

The search reduced 4,742 records to 70 articles, including 33 primary to the synthesis. The framework distinguishes **enhancing, connecting and disrupting** boundaries and allows these modes to coexist. Compared with the prior shared-understanding discussion, it adds a multilevel account of boundary arrangements. This is conceptual synthesis, not a causal estimate. English-language, terminology and journal-ranking restrictions constrain coverage; leadership, incentives, identity and power remain competing explanations. The research gap is comparative field testing across task dependencies. **OIBOK interpretation:** Chapters 2 and 5, propositions 03, 05 and 09 can use the framework to ask which boundaries protect expertise or responsibility and which obstruct work. It does not validate Connection Quality.

### EW-1204-02 · Cooperation in agent workflows

Dumitru et al. [Cooperation Bench: Tools Are Easy, People Are Hard](https://labs.scale.com/papers/cooperation-bench). Scale Labs technical report, **1 December 2026**. [Full report](https://static.remotasks.com/uploads/6a8dcf7f9a28fc4d7f8ba553/cooperation_bench_tech_report.pdf), task design, results and limitations inspected; not treated as a peer-reviewed workplace study.

Across 75 tasks in one simulated property-management company and 22 models, the leading model passed 57.3% of individual runs and 38.7% of tasks in all three repetitions. Those are distinct measures. The benchmark extends solo task evaluation through consultation, waiting for decisions and informing others. Evidence is bounded to the simulation: colleagues were not validated against human behaviour, three repetitions give limited reliability information, and the company norms, model judge and serving speed may affect results. Field comparison across organisations remains needed. **OIBOK interpretation:** Chapters 4–6 and propositions 04, 05, 09 and 11 gain examples of coordination requirements, not deployment reliability estimates or validation of OIBOK.

### EW-1204-03 · CoworkerBench

Victor Barres et al. [CoworkerBench: Evaluating AI Agents as Coworkers in a Living Organization](https://arxiv.org/abs/2611.36650v1), preprint submitted **26 November 2026, 21:12 UTC (27 November Sydney)**. [Primary full text](https://arxiv.org/html/2611.36650v1), experimental setup, results, validation and limitations inspected.

The authors report 100 simulated tasks and validation involving 54 professionals. Average check success was 92.8% for technical criteria and 69.7% for organisational criteria. These are check-level rates, not whole-task success or directly comparable Cooperation Bench scores. The distinction adds preliminary evidence about conduct around task execution. Candidate tasks were selected partly because earlier models failed them; simulated colleagues, English-language single-day scenarios, check difficulty and possible judge leniency constrain inference. Independent replication and workplace comparison remain needed. **OIBOK interpretation:** Chapters 4, 5 and 10, propositions 04, 05, 10 and 11 should distinguish permission to decide, promise or disclose from technical completion.

### EW-1204-04 · Ontologies and hybrid memory

Tzitzikas et al. [Towards Trustworthy AI Agents through Ontologies, Knowledge Graphs and Agent Memory Management](https://arxiv.org/abs/2611.41223v1). Submitted **30 November 2026**; expert joint statement from the Olympia summit of 4–5 November. [Primary full text](https://arxiv.org/html/2611.41223v1), reference view, vocabulary and open questions inspected.

The statement proposes ontology and graph support within hybrid memory architectures. It explicitly separates logical consistency from factual correctness and acceptable action. Compared with AutoOntologyBench in the prior watch, this supplies an architectural research agenda, not another measured performance gain. Comparative effectiveness, maintenance costs and responsibility for correctness remain unresolved; simpler relational representations, retrieval and procedural controls are alternatives. **OIBOK interpretation:** Chapters 2, 3, 8 and 10, propositions 03, 07 and 11 gain theoretical context for testing representation quality and applicability. This does not establish a required architecture or universal ontology benefit.

### EW-1204-05 · Adaptation when policies change

Rajesh et al. [Benchmarking Continual Learning in Orchestration Agents](https://arxiv.org/abs/2612.00604v1). Submitted **1 December 2026**; NeurIPS CLEA workshop preprint. [Primary full text](https://arxiv.org/html/2612.00604v1), evaluation, results and limitations inspected.

Eight workflow families and 128 requests test memory under policy change. Evaluated memory methods closed at most 30% of the reward gap from a memoryless baseline to maximum reward; this is not a task-success rate. A privileged control also declined after change, but it excluded old-policy examples, making cold start a distinct explanation. The design uses one run per method/model on each stream and only eight post-change occurrences per family; it does not isolate stale-memory interference from policy difficulty or ordering. This extends prior retention questions to computational adaptation. Repeated trials, noisy feedback and field comparison remain needed. **OIBOK interpretation:** Chapters 6, 8 and 9, propositions 05, 07 and 08 gain a reason to test applicability and correction. Transfer to human organisational learning remains untested.

### EW-1204-06 · Prediction and performance

Xuejun Ma, Huicai Chen and Yongshan Zhang. [Employee behavior prediction and organizational performance in AI-driven work settings](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1923574/full). Frontiers in Psychology, **30 November 2026**. Peer-reviewed observational study; publisher full-text methods, results and limitations inspected.

Three waves in April, July and October **2024** cover 213 Chinese enterprises and 1,067 respondents. The study reports associations involving predictive capability, collaboration and performance, but the rated performance window overlaps with and largely precedes predictive-capability measurement. The predictor and proposed mediator also share a respondent/time point. Temporal mediation or causal improvement cannot be inferred. Reverse causation, resources and management quality are alternatives, and the digitally experienced eastern-coastal sample limits transfer. The addition is qualified empirical context for collective use of prediction. Prospective objective measures, replication, privacy and fairness outcomes remain gaps. **OIBOK interpretation:** Chapters 5 and 7, propositions 06 and 09 should preserve the separation of prediction, action and outcome; this is not an endorsement of employee surveillance.

### EW-1204-07 · Operational legibility

Paul LaPosta. [Operational Legibility in Agent-Mediated Business Workflows](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.2029967/abstract). Frontiers in Artificial Intelligence, **accepted 28 November 2026**; this is an acceptance date, not a confirmed final-publication date. Accepted abstract inspected; formatted article pending.

The conceptual proposal asks whether accountable people can understand, challenge and reach legitimate authority in time to affect consequential work. It adds a possible way to examine existing oversight questions, but reports no controlled organisational validation. Ordinary assurance, training and role clarity may explain the same phenomena. Its incremental value needs comparative testing. **OIBOK interpretation:** Chapters 4, 6 and 10, propositions 04 and 10 are relevant. Retain as a candidate pending full-text appraisal; do not adopt a validated score or claim empirical corroboration.

### EW-1204-08 · Expertise and AI adoption

Kai Riemer and Sandra Peter. [Work in Progress: Leading the AI transition (Snapshot)](https://plus.sydney.edu.au/leading-ai-transition), University of Sydney, **3 December 2026**; [official dated announcement](https://www.sydney.edu.au/news-opinion/news/2026/12/03/making-ai-work-for-australia-will-take-experimentation.html). The report page confirms DOI [10.25910/sb0q-0980](https://doi.org/10.25910/sb0q-0980). The complete [snapshot PDF](https://plus.sydney.edu.au/sites/default/files/2026-12/leading-ai-transition-2026-snapshot.pdf) was accessed; scope, expertise and collaboration sections inspected.

This university–industry interim report draws on over 50 interview hours with more than 75 GenAI-using knowledge workers. It identifies concerns about expertise, collaboration, output and employee experience, alongside learning opportunities. It extends the prior workforce-development discussion with Australian qualitative accounts, without establishing prevalence, causal skill loss or long-term effects. Selection, changing skill needs and AI-supported learning are competing explanations. Prospective judgement and supervisory-capacity measures remain needed. **OIBOK interpretation:** Chapters 3, 5, 7 and 9, propositions 01, 06, 08 and 11 can use these questions in the existing pilot. The snapshot is not a longitudinal skill study.

## OIBOK implications and revision status

**Assessment date: 4 December 2026 (Australia/Sydney). Editorial recommendations; preparation and implementation recorded in [PR #23](https://github.com/IntentEffect/OIBOK/pull/23) and the dated record below.**

### Editorial judgement

The findings support updated evidence notes and focused refinements to existing practice guidance. OIBOK already covers authority, accepted handoffs, supersession, expertise development and the limits of knowledge representations. The proposed changes add evidence, discriminating examples and tests. No material development in this watch warrants changing the released definition, Orient–Coordinate–Improve structure, six capabilities or eleven propositions. Connection Quality remains a hypothesis.

The mappings below are editorial judgements, not claims that the studies tested OIBOK. Detailed findings, competing explanations and limitations remain in the source appraisals above. The [current Guide](/guide/), [evidence notes](/research/integrated-evidence-notes/) and [workforce pilot records](/tools/workforce-development-review/) supply the existing coverage.

### Recommended changes and current progress

| Recommendation | Evidence and verified OIBOK mapping | What changes from existing coverage | Verified status, 4 December 2026 |
| --- | --- | --- | --- |
| **R01. Agent coordination example** | EW-1204-02 and 03; simulated benchmarks. Chapters 4–6; OI-IP-004, 005, 011. | Extend the existing booking example to observe technical completion, permission, consultation, recipient acceptance and communication separately. | Supporting notes 04, 05 and 11 published in evidence notes 0.6. Guide and Companion example amendments proposed. |
| **R02. Policy-change rehearsal** | EW-1204-05; preliminary computational evidence. Chapters 8–9; OI-IP-007, 008. | Develop the existing supersession and changed-conditions checks into a case where old guidance remains retrievable after a rule changes, then test whether correction influences later action. | Supporting notes 07 and 08 published in evidence notes 0.6. Worked rehearsal amendment proposed. |
| **R03. Expertise-development follow-up** | EW-1204-08; interim qualitative research. Chapters 3, 7 and 9; OI-IP-006, 008, 011. | Extend the existing workforce pilot's rationale: who practises consequential judgement, receives feedback and progresses to responsibility? Examine possible learning gains and lost practice. | Source context published in note 08, evidence notes 0.6. Pilot refinement proposed; existing measures retained. |
| **R04. Boundary-choice prompt** | EW-1204-01; systematic conceptual synthesis. Chapters 2 and 5; OI-IP-003, 009. | Ask which boundary to preserve, bridge or change and which expertise, responsibility or dependency justifies it. Assess coordination effort and consequences. | Supporting note 09 published in evidence notes 0.6. Guide prompt proposed. |
| **R05. Ontology and memory clarification** | EW-1204-04; expert research agenda. Chapters 2, 3 and 8; OI-IP-003, 007, 011. | Clarify that consistency alone does not establish current truth or legitimate action. Retain comparisons with simpler representations and maintenance costs. | Note 11 context published in evidence notes 0.6. Focused addition to note 03 and linked commentary proposed. |
| **R06. Prediction appraisal** | EW-1204-06; observational evidence. Chapters 5 and 7; OI-IP-006, 009. | Illustrate the existing distinction between prediction quality, collective use and subsequent outcomes, including measurement timing and alternative explanations. | Measurement timing corrected in this watch. Addition to note 06 proposed. |
| **R07. Operational-legibility candidate** | EW-1204-07; accepted conceptual abstract. Chapters 4, 6 and 10; OI-IP-004, 010. | Relate the proposal to existing oversight and contestability questions. Its incremental value remains unestablished. | Candidate only. Consider a qualified note 10 pointer; adoption of a separate construct or score deferred. |

Chapter numbers refer to the [verified ten-chapter structure](/knowledge/#the-ten-chapters). These recommendations refine current concepts; they do not establish validated interventions or a new Organisation Intelligence measure.

### Source-check follow-up

**4 December 2026, following the initial appraisal.** Selected primary full-text methods, results or conceptual arguments and limitations were inspected for the boundary review, Cooperation Bench, CoworkerBench, continual orchestration, the Olympia statement and the prediction study. The complete University of Sydney [snapshot PDF](https://plus.sydney.edu.au/sites/default/files/2026-12/leading-ai-transition-2026-snapshot.pdf) became accessible and relevant sections were inspected; it remains an interim interview-based report. Operational Legibility remains an accepted abstract awaiting its formatted article. This access improvement is not independent replication.

**Publication preparation, 4 December 2026.** The source entries above replace the initial abstract-only and announcement-only descriptions with the inspected primary passages. The initial recommendation rationale is retained. Benchmark check-level, individual-run and repeated-run success remain distinct; the continual-orchestration percentage refers to a reward gap. The prediction appraisal now states that the performance window overlaps with and largely precedes predictive-capability measurement, and distinguishes 2024 data collection from 2026 publication. Fuller access strengthens the appraisal's detail without establishing replication or validation of OIBOK.

### Publication and implementation record

This dated assessment accompanies the watch so readers can inspect the reasoning before or alongside the amendments. The initial recommendations remain available; dated implementation updates or changed decisions follow below.

- **Proposed** means a recommendation; **draft prepared** means the specified amendment exists in a linked draft. A supporting note does not establish that the associated practice change has been made.
- **Merged** means present in the publication source. Use **published** only after checking the live page and recording its version and publication date.
- **Deferred** and **no change warranted** record editorial decisions and their reasons.

**Initial draft record, 4 December 2026.** At the initial assessment, PR #23 contained the watch, blog, index links and selected evidence-note additions and was a draft, unmerged proposal. The Guide, Companion and workforce-pilot refinements were proposed. This records that stage, not a claim about later publication.

**Publication scope, 4 December 2026.** The prepared edition contains this watch, its revision assessment, the expanded blog and supporting evidence-note additions 04, 05, 07, 08, 09 and 11. It does not implement the proposed Guide, Companion or workforce-pilot refinements, or the additional note 03, 06 and 10 proposals. Research release 1.0 is unchanged. Live publication is recorded only after verification.

**Publication verified, 4 December 2026.** [PR #23](https://github.com/IntentEffect/OIBOK/pull/23) was merged and its [production deployment](https://github.com/IntentEffect/OIBOK/actions/runs/47247990700) completed at 12:59:52 AEDT (01:59:52 UTC). The live watch and this assessment, [blog article 1.0](/blog/ai-agents-and-organisational-competence/) and [evidence notes 0.6](/research/integrated-evidence-notes/) were checked, together with their indexes, RSS entry and agent catalogue. The catalogue identified publication commit [a199202](https://github.com/IntentEffect/OIBOK/commit/a199202a276bf21129db1a40568156ce98cd8b6e). The supporting-note portions of R01–R05 are published; the remaining practice and additional-note amendments retain their proposed or deferred status. R06's measurement-timing correction is published in the watch and blog. The initial assessment and draft-stage record above are preserved.

For each later update, record the recommendation ID, date, actual amendment, document/version, implementation link and verified publication link. Explain any departure from the recommendation. Revisit an earlier item in a subsequent watch only when evidence, disposition or implementation status materially changes.

## Implementation update, 11 December 2026

**Prepared amendment record, 11 December 2026 (Australia/Sydney).** The remaining editorial work from R01–R06 is prepared in Guide, Working Companion and Silvergum draft **0.7.3**, evidence notes **0.8**, and workforce pilot and records **0.2**. The earlier assessment, source dates and publication stages above remain the historical record. This update implements applications of the sources already appraised; it is not a new research search or a completed field evaluation. A verified publication entry follows only after the live pages and downloads are checked.

### Amendments and dispositions

| Recommendation | Concrete amendment and location | Verified mapping retained | Disposition at preparation |
| --- | --- | --- | --- |
| **R01. Agent coordination** | The [Guide handoff checks](/guide/decisions-and-handoffs/#observe-the-whole-booking-handoff), [blank Companion rehearsal record](/guide/companion/#record-the-connected-booking-rehearsal) and [connected Silvergum exercise](/guide/silvergum/#8-proposed-follow-up-exercise-return-work-and-check-its-representation) distinguish technical completion, permission, consultation, recipient acceptance and communication. The exercise retains the 10 December distinction between future permission, actions underway and continuing obligations. | Research Chapters 4–6; OI-IP-004, 005 and 011. | Editorial amendment prepared in 0.7.3. The rehearsal has not been conducted. |
| **R02. Policy-change rehearsal** | The same booking exercise keeps old guidance retrievable as clearly superseded history, makes the authorised replacement available and checks correction reuse on a later unfamiliar case. [Guide follow-up](/guide/retain-learning/#rehearse-a-rule-change-and-later-reuse) and [note 07](/research/integrated-evidence-notes/#07--persistent-learning) distinguish source applicability, service recovery and evidence of later reuse. | Research Chapters 8–9; OI-IP-007 and 008. | Editorial amendment prepared in 0.7.3 and notes 0.8. No claim that the computational study demonstrated stale-memory interference or that the exercise validates human learning. |
| **R03. Expertise development** | [Pilot 0.2](/research/workforce-development-pilot/#examine-learning-and-future-staffing) and [records 0.2](/tools/workforce-development-review/#5-plan-how-experience-will-develop) refine existing checks of eligibility, actual practice, feedback, support and progression. Record opportunities gained, lost or unchanged, and separate participant counts from case counts. Initial, unfamiliar-case and succession checks are retained. | Research Chapters 3, 7 and 9; OI-IP-006, 008 and 011. | Protocol and blank-record amendment prepared. No participants, learning result or causal deskilling claim introduced. |
| **R04. Boundary choice** | The [Guide prompt](/guide/work-and-knowledge/#choose-which-boundaries-to-preserve-bridge-or-change) and Companion ask which boundary to preserve, bridge or change, which expertise, responsibility, confidentiality or dependency warrants it, and what effort and consequences to observe. | Research Chapters 2 and 5; OI-IP-003 and 009. | Editorial amendment prepared in 0.7.3. The choices are practical interpretations of the review, not validated interventions or a connection score. |
| **R05. Ontology and memory** | [Guide clarification](/guide/work-and-knowledge/#check-consistency-currency-and-authority), Companion questions and [note 03](/research/integrated-evidence-notes/#03--evidence-bearing-orientation) separate internal consistency, current factual applicability and legitimate action. Source periods, authority, correction and maintenance link to the existing reserved-case comparison and the later-use rehearsal. | Research Chapters 2, 3 and 8; OI-IP-003, 007 and 011. | The remaining clarification is prepared in 0.7.3 and notes 0.8, building on 10 December R02. No required ontology architecture or organisational benefit is inferred. |
| **R06. Prediction appraisal** | [Note 06](/research/integrated-evidence-notes/#06--consequence-and-evaluative-feedback) now uses the prediction study's measurement periods to distinguish later data collection from a genuinely subsequent outcome. It records overlapping retrospective performance and common-wave predictor/mediator measurement. | Research Chapters 5 and 7; OI-IP-006 and 009. | Specific appraisal example prepared in notes 0.8. The watch and blog's earlier timing correction remains. No causal mediation or worker-monitoring endorsement is implied. |
| **R07. Operational legibility** | [Note 10](/research/integrated-evidence-notes/#10--responsible-exercise) adds a qualified pointer to the accepted conceptual abstract and existing oversight and contestability questions. A narrow publisher recheck found no material development that warrants changing the disposition. | Research Chapters 4, 6 and 10; OI-IP-004 and 010. | Candidate pointer prepared. Adoption of a separate construct, indicator set or score remains **deferred**. |

### Editorial decision and remaining evaluation

Accept the specified amendments as proposed practice and bounded source interpretation. The existing fictional case observations remain unchanged; the connected follow-up is explicitly an unperformed exercise. Workforce record response fields remain blank. Comparing total effort, examining rival explanations and reporting no added value remain part of the inquiry.

The changes complete the defined editorial scope of R01–R06 once published. They do not complete a local trial, independent subject review, the bibliography audit or validation of OIBOK. R07 remains a monitored candidate. No material development in this implementation check warrants revising the core definition, Orient–Coordinate–Improve, the six capabilities or the eleven propositions. Connection Quality remains a hypothesis, and research release 1.0 retains its status.

**Source recheck and AI assistance.** Selected primary passages of the Olympia statement and Ma et al. were reopened to check the retained clarification and timing claims; the operational-legibility publisher abstract was rechecked for its status. These checks did not reproduce analyses or supply new organisational findings. Material AI assistance supported drafting, source inspection, comparison with the current text and publication checks. The [10 December implementation record](/research/evidence-watch-2026-12-10/#publication-and-implementation-record) remains the separate record of its four amendments.

### Publication verified, 11 December 2026

[PR #26](https://github.com/IntentEffect/OIBOK/pull/26) merged as [a7b9fd3](https://github.com/IntentEffect/OIBOK/commit/a7b9fd3b709bf4e44b5a21a3f2c325d6f8c35201). The [publication workflow](https://github.com/IntentEffect/OIBOK/actions/runs/48666103415) completed deployment at **09:49:43 AEDT on 11 December 2026 (22:49:43 UTC on 10 December)**. Live verification completed at **09:50:32 AEDT**: 17 pages, the deployed source catalogue and all 15 current Markdown, Word and PDF downloads passed 33 checks. Every download matched the reviewed file byte for byte, and the catalogue identified the deployed merge commit.

| Recommendation | Verified editorial implementation | Evaluation still outstanding |
| --- | --- | --- |
| **R01 and R02** | The connected booking exercise, separate handoff observations, changed-rule and later-use checks are published in Guide, Companion and Silvergum draft **0.7.3**, with the note 07 clarification in **0.8**. | Conducting the rehearsal, assessing usefulness and observing later field use. |
| **R03** | Workforce pilot and records **0.2** are published, with the related Guide and Companion references. | Recruitment, participant observations, comparative findings and later judgement or succession evidence. |
| **R04 and R05** | Boundary-choice and consistency, currency and authority guidance is published in **0.7.3**; the focused note 03 clarification is published in **0.8**. | Evaluating these applications and any claimed organisational contribution. |
| **R06** | The specific prediction-study timing appraisal is published in note 06, **0.8**. | This appraisal adds no causal estimate or intervention result. |
| **R07** | The qualified candidate pointer is published in note 10, **0.8**. | Fuller appraisal and incremental value remain unresolved. A separate construct, indicator set or score remains **deferred**. |

This completes the defined editorial amendments for R01–R06. It does not convert the published exercises into observed results or change the research release. The preparation record and original recommendation history above are retained.

## Editorial applications to test

- In the existing workforce pilot, specify the judgement people still need, record permitted and actual assistance, and examine practice, error detection and later use alongside assisted output. Include possible learning benefits and losses; this is a proposed test, not a demonstrated intervention.
- In a cross-team handoff, identify which boundaries protect expertise, confidentiality or authority and which obstruct accepted completion.
- In an AI-assisted booking, distinguish completing a system update from having legitimate authority, consulting the necessary person and informing the affected parties.
- On a later booking after a policy change, check whether prior guidance remains valid; compare stale retrieval with current source checking and record the outcome.
- Evaluate total work, exceptions and consequences, not prediction accuracy alone.

These are OIBOK applications, not validated interventions. The evidence does not establish a validated organisation intelligence scale, causal benefits from an ontology, long-term AI deskilling or superiority of OIBOK-guided interventions. No material change to the canonical model is warranted. Independent subject review, fuller technical appraisals and field validation remain outstanding.

Related editorial perspective: [Beyond AI adoption: What makes an organisation intelligent?](/blog/ai-agents-and-organisational-competence/).

## Editorial method and AI assistance

Material AI assistance was used for source discovery, inspection of accessible passages, comparison with current OIBOK text, drafting and editorial checks. Source identity, dates and the reported claims were checked against the linked primary publications at the access scope stated above. The experiments, underlying data and complete bibliography were not independently reproduced or audited. Independent subject review and field validation remain pending. The practical applications and chapter mappings are OIBOK interpretations, and the booking examples are hypothetical.
