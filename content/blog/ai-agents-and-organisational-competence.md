# Beyond AI adoption: What makes an organisation intelligent?

*Eight recent research contributions invite us to look beyond individual productivity and model performance towards the organisational capacity to understand, coordinate, exercise judgement and learn.*

An AI agent can read a customer's accepted quote, find a free appointment in a scheduling system and send a confirmation in seconds. Each technical operation succeeds. But the technician has not accepted the assignment, a recently changed policy requires approval, and the customer has been promised something the business may not deliver.

This fictional example poses a question that becomes more important as AI moves from producing information to taking action. What exactly has improved? The speed of a task, the performance of a team, the experience of the customer, or the capacity of the organisation to respond effectively?

The Organisation Intelligence Body of Knowledge (OIBOK) began with the question of how organisations can improve their ability to use AI effectively. That question led to a broader investigation of how organisations make sense of their circumstances, use expertise, decide, coordinate and learn.

Research appearing in the week ending 3 December 2026 provides several complementary perspectives on this challenge. It does not establish a unified theory or validate OIBOK. It does, however, provide useful grounds for questioning an assumption that frequently accompanies AI adoption: that better technology necessarily produces a more capable organisation.

The booking, junior-employee, finance and forecasting examples below are hypothetical applications. They illustrate OIBOK's interpretation of the research and do not report observed organisational results.

## 1. The productivity paradox: developing tomorrow's expertise

On 3 December, the University of Sydney [announced interim findings](https://www.sydney.edu.au/news-opinion/news/2026/12/03/making-ai-work-for-australia-will-take-experimentation.html) from its AI & Work Project, a three-year collaboration with major Australian employers. The [snapshot report](https://plus.sydney.edu.au/sites/default/files/2026-12/leading-ai-transition-2026-snapshot.pdf) draws on more than 50 hours of interviews with over 75 knowledge workers already using generative AI. Its emerging concerns span professional development, collaboration, work quality and employee experience.

One concern deserves particular attention: if AI performs tasks through which people traditionally develop expertise, how will they acquire the judgement needed to assess its outputs? Experienced professionals may also lose opportunities to maintain skills they seldom use.

The researchers also describe employees using AI to explore ideas, learn unfamiliar subjects and undertake work previously beyond their capabilities. AI might create better forms of apprenticeship. Interview evidence cannot determine which trajectory will dominate or establish the rate of skill loss. Relevant sections of the complete snapshot were inspected for this article; the report remains interim qualitative research, with reported experiences rather than longitudinal measurements of expertise.

Consider a junior employee who previously prepared a recommendation for a senior colleague. An agent now produces the first draft. The employee could spend the saved time testing assumptions, explaining the recommendation and exploring exceptions with a mentor. Alternatively, the employee might simply forward the draft. Both arrangements may improve immediate throughput, but they create different opportunities to develop judgement.

OIBOK's interpretation is that an improvement should be assessed against both today's output and the capabilities the organisation will need later. A pilot might compare assisted performance, review effort and later judgement on an unfamiliar case, recording the tools and support available. Unaided checks may be useful where the workflow requires independent judgement or continuity during an outage. These are suggested measures, not established predictors of future organisational intelligence.

The relevant question is not whether every employee must retain every previous skill. It is whether the organisation can still develop, access and mobilise the expertise needed to perform and oversee consequential work. See [Knowledge and Expertise](/knowledge/knowledge-and-expertise/) and the [workforce-development pilot](/research/workforce-development-pilot/).

## 2. The connectivity paradox: some boundaries are valuable

A [systematic literature review by Ian Hedges, Neil Turner and Kate Davis](https://link.springer.com/article/10.1007/s11846-026-01083-0), published on 27 November, examines how management decisions influence interactions between organisational groups. Its framework distinguishes enhancing, connecting and disrupting boundaries: strengthening distinctions, creating connections and reshaping group arrangements.

These modes may operate concurrently. For example, an organisation might preserve an independent quality function, improve communication between that function and delivery teams, and reorganise a separate service where existing responsibilities no longer fit. A policy intended to improve cooperation may have unintended effects if local incentives conflict with wider objectives.

The review extends established boundary-work research. Its English-language and journal-ranking restrictions limit coverage, and its theoretical framework requires empirical testing. Incentives, leadership, identity and power remain plausible explanations for differences in coordination.

For AI adoption, the implication is that removing a barrier to information is not always equivalent to improving coordination. A finance agent might need the status of an approved purchase but not the confidential deliberations that preceded it. A scheduling agent may need to consult a specialist without being able to override that specialist's decision. Conversely, a restriction that prevents relevant information reaching an authorised decision-maker can undermine the work.

Rather than ask whether an organisation is sufficiently connected in the abstract, investigate what each connection allows people to accomplish and which protections must survive. Connection Quality is an existing OIBOK hypothesis, not a validated score. This review helps refine the questions used to investigate it. See [Organisational Context](/knowledge/organisational-context/) and [Coordination and Collective Action](/knowledge/coordination-and-collective-action/).

## 3. Technical intelligence is not organisational competence

Scale Labs' [Cooperation Bench](https://labs.scale.com/papers/cooperation-bench), released on 1 December, evaluates 22 models across 75 assignments in a simulated property-management company. The tasks require agents to communicate with colleagues and adjust to changes that alter the appropriate outcome. The leading model passed 57.3% of individual runs, but succeeded on all three attempts for 38.7% of tasks. Those are distinct measures of performance.

A complementary preprint, [CoworkerBench](https://arxiv.org/html/2611.36650v1), submitted on 26 November UTC, reports average technical-check success of 92.8%, compared with 69.7% on organisational checks. These are check-level results, not overall task success rates. The paper reports additional difficulties with discretion and fairness. Selected primary full-text methods, results and limitations were inspected.

These results cannot be combined: the evaluations use different environments, criteria and methods. Model harnesses, task construction, simulated colleagues and grading also influence outcomes. CoworkerBench selected tasks partly because earlier models had failed them; Cooperation Bench uses one company's simulated authority and disclosure conventions. Neither benchmark establishes real-world failure rates.

What makes these experiments interesting is the definition of success. An agent might have the technical ability to alter a contract, disclose a record or approve a transaction but lack the organisational permission to do so. It may need to seek clarification when two apparently legitimate requests conflict. It may need to stop rather than complete an action.

These are not exclusively AI problems. Human organisations already rely on differentiated responsibilities, escalation, consultation and commitments. Introducing AI changes who or what performs some of that work, but it does not eliminate the need for those arrangements.

In the booking example, the organisation should evaluate whether the promise was authorised, whether the affected colleague accepted the commitment and whether the customer received a usable outcome. Model accuracy alone cannot answer those questions. See [Decision and Authority](/knowledge/decision-and-authority/) and [Execution and Operational Reliability](/knowledge/execution-and-operational-reliability/).

## 4. Giving AI a useful account of its organisational context

A [joint white paper arising from the Olympia AI Data Infrastructure Summit](https://arxiv.org/html/2611.41223v1) was submitted on 30 November. Its authors advocate combining structured knowledge representations, agent memory and assurance. The paper develops a research agenda for enterprise ontologies, knowledge graphs and hybrid memory, including the need to check evidence and versions as well as logical consistency.

An ontology describes concepts and relationships in a domain. For the booking workflow, it could distinguish an accepted quote from an authorised appointment, a technician's availability from a confirmed assignment, and a proposed commitment from an accepted one. A graph could represent relationships between records, roles, policies and responsible parties.

The value of such a representation would depend on whether it helps participants make sense of actual cases. A technically elegant ontology could still misrepresent informal work, omit an important exception or become expensive to maintain. Simpler structured data and explicit process rules might suffice for a bounded workflow.

The summit statement is an expert proposal, not evidence that a particular architecture outperforms those alternatives. Its relevance to OIBOK lies in the distinction between representing organisational knowledge and having a persistent capability to use that knowledge appropriately.

A useful evaluation could compare competing representations on the same real cases: can participants identify the applicable policy, resolve a contradiction, explain a decision and revise the representation when the work changes? Include maintenance cost and error recovery, not just retrieval precision.

## 5. Keeping memory useful when conditions change

A [1 December preprint by Rajesh and colleagues](https://arxiv.org/html/2612.00604v1) introduces Continual Orchestration Bench. It examines agents handling repeated workflows while policies governing services change. Across eight workflow families and 128 requests, evaluated memory approaches recovered at most 30% of the gap between the memoryless baseline and maximum reward. This is a reward-gap comparison, not a 30% task-success rate. Even the control given particularly relevant past successes struggled after policy changes.

The privileged control excluded old-policy transcripts and initially had no eligible successes under the new policy. Its decline therefore cannot demonstrate interference from old-policy examples; the authors describe a cold start for this control. The wider evaluation uses one run per method and model on each tested stream, with a short recovery horizon, and cannot isolate possible stale-memory effects from policy difficulty or stream order. Immediate accurate feedback is also more favourable than many deployments. Transfer to human organisational learning requires testing.

For an organisation, the analogous question is whether the knowledge retained from one episode remains applicable to another. A booking procedure may be superseded by a new safety rule. A workaround that once resolved a shortage might be unnecessary after staffing changes. An archived decision may explain past practice without authorising its repetition.

This suggests separating the retention of knowledge from its validity and use. People and AI systems need ways to identify relevant changes, trace the authority behind a rule and establish when an exception applies. Historical records should not necessarily be deleted when their operational status changes; they can remain useful for understanding why earlier decisions were made.

OIBOK treats persistent learning and adaptation as distinct from simply accumulating information. Testing that distinction after a changed condition is a practical application of this week's research, not direct validation of the model. See [Organisational Memory, Reflection and Learning](/knowledge/organisational-memory-reflection-and-learning/) and [Capability Development and Adaptation](/knowledge/capability-development-and-adaptation/).

## 6. Better predictions do not automatically produce better outcomes

A [peer-reviewed study by Ma, Chen and Zhang](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1923574/full), published in Frontiers in Psychology on 30 November, examines AI-enabled employee behaviour prediction in 213 Chinese enterprises. Its reported relationships differ across performance dimensions, and statistical analysis identifies team collaboration as relevant to the association.

The study has an important temporal limitation. Data were collected in April, July and October 2024, and executives rated performance over a period that overlaps with and largely precedes the July measurement of predictive capability. Stronger organisations might have greater resources to invest in prediction, or existing management practices might account for both. The analysis cannot establish that introducing predictive technology caused improved performance. It is also not an endorsement of employee surveillance.

Nevertheless, it illustrates a distinction worth investigating. A forecast might correctly identify that a service team faces increased demand. Whether this information improves an outcome depends on someone interpreting it, having authority to respond, arranging resources and subsequently checking the effects.

A more accurate forecast may accomplish little if nobody is responsible for the response, or if the proposed response creates difficulties elsewhere. Conversely, a modest improvement in forecasting might be valuable when the organisation has a well-functioning response arrangement.

The OIBOK [Outcomes, Feedback and Evaluation](/knowledge/outcomes-feedback-and-evaluation/) chapter invites examination of the result for those affected, alternative explanations and the effort required. Predictive accuracy is one possible contribution, not a substitute for that wider evaluation.

## 7. Accountability requires a usable understanding of work

An [article by Paul LaPosta](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.2029967/abstract), accepted by Frontiers in Artificial Intelligence on 28 November, proposes operational legibility as a way to examine whether people responsible for agent-mediated workflows can obtain an adequate account, challenge it and reach legitimate authority in time to influence a decision. The accepted abstract is available; the formatted article remains forthcoming.

The proposal is conceptual and has not been established through controlled organisational research. Existing assurance, audit and role-clarity practices may already provide the relevant capability in some settings. Its incremental value needs testing.

The question becomes especially pertinent where automation links several systems and teams. A complete event log may record what happened without explaining why a decision was appropriate. A manager may be nominally accountable without practical access to the evidence or the ability to correct an outcome.

Consider the person who inherits the erroneous booking. Can they determine whether a policy was current, identify who approved the commitment, contact the technician, revise the appointment and notify the customer before further harm occurs? That is a richer test than asking whether the agent recorded its actions.

Meaningful oversight need not require a human to reconstruct every internal model computation. The required account should be proportionate to the consequences and useful for the people who must act on it. This is an OIBOK interpretation consistent with the responsible exercise proposition, not a validated measurement instrument.

## 8. What these findings mean together

The sources differ considerably: a literature review, interim interview findings, a correlational organisational study, technical benchmarks and conceptual proposals. They should not be treated as eight independent tests of the same hypothesis.

Yet they motivate a coherent research programme. OIBOK describes organisational work through three recurring activities:

- **Orient:** recognise relevant signals, understand current circumstances and draw on appropriate expertise.
- **Coordinate:** make legitimate commitments, mobilise people and systems, and deliver work within applicable constraints.
- **Improve:** examine consequences, retain useful learning and change capabilities when necessary.

AI can contribute to each activity. It can also shift costs or risks between them. Faster generation may increase review effort; broader access may compromise a useful boundary; reuse may preserve an obsolete rule. Equally, well-designed AI assistance may strengthen learning, make relevant knowledge accessible and improve cooperation. Which effect occurs is an empirical question about the working arrangement.

The central proposition for investigation is that improving one part of this system need not improve the whole. It is not established that AI adoption reduces organisational intelligence, or that every apparent trade-off is unavoidable.

## 9. How leaders can investigate their own organisation

Start with a recurring workflow and a specific outcome that matters. Trace one ordinary case and one exception before designing the AI contribution.

| Examine | Practical question |
| --- | --- |
| Expertise | Who can recognise a plausible but incorrect recommendation, and how will successors acquire that judgement? |
| Boundaries | Which restrictions protect legitimate interests, and which obstruct necessary cooperation? |
| Authority | Who may make the commitment, and when must an agent stop or escalate? |
| Knowledge | Can participants distinguish a relevant fact, a current policy and a historical precedent? |
| Coordination | Did the receiving party accept the handoff, and did the affected person receive a usable result? |
| Evaluation | What happened to total effort, quality, exceptions and the outcome, compared with the existing arrangement? |
| Learning | Can another person use what was learned on a later case, including after a change in conditions? |

These are proposed investigation prompts, not a checklist whose completion establishes intelligence. Choose measures appropriate to the workflow and compare them over time. Record the competing explanations for improvements and deteriorations. The [OIBOK Guide](/guide/) provides a starting point for this kind of inquiry.

## 10. What remains to be established

The research does not validate OIBOK's six capabilities as necessary or sufficient, establish a universal organisational intelligence metric, demonstrate long-term AI-driven deskilling, or prove a causal benefit from adopting an ontology. The benchmarks also cannot establish the reliability of agents in an actual workplace.

The next step is to investigate bounded organisational claims through prospective comparisons and independent review. Are the people and systems involved better able to recognise exceptions, make appropriate commitments and recover when circumstances change? Does improved immediate performance persist when an experienced employee or technology is replaced? Are the benefits retained without transferring unacceptable costs to others?

OIBOK investigates how organisations can become more capable of using AI well, while retaining the human and organisational capacities on which their future performance depends.

The accompanying [OIBOK implications and revision status](/research/evidence-watch-2026-12-04/#oibok-implications-and-revision-status) records what this evidence suggests changing, what OIBOK already covers and the progress of each amendment. Publishing this article does not establish that the proposed Guide, Companion or pilot refinements have been implemented.

## Sources and evidence status

- Hedges, Turner and Davis (27 November 2026), [inter-group boundary work](https://link.springer.com/article/10.1007/s11846-026-01083-0), peer-reviewed systematic review; selected primary full-text methods, argument and limitations inspected.
- Riemer and Peter (3 December 2026), [Work in Progress: Leading the AI transition, snapshot](https://plus.sydney.edu.au/leading-ai-transition), University of Sydney interim qualitative report; relevant sections of the complete snapshot PDF inspected.
- Dumitru et al. (1 December 2026), [Cooperation Bench](https://labs.scale.com/papers/cooperation-bench), Scale Labs technical report; selected primary full-text methods, results and limitations inspected.
- Barres et al. (26 November 2026 UTC; 27 November Sydney), [CoworkerBench](https://arxiv.org/abs/2611.36650), preprint; selected primary full-text methods, results and limitations inspected.
- Tzitzikas et al. (30 November 2026), [Olympia joint statement](https://arxiv.org/abs/2611.41223), expert white paper; primary full-text conceptual argument and open questions inspected.
- Rajesh et al. (1 December 2026), [Benchmarking Continual Learning in Orchestration Agents](https://arxiv.org/abs/2612.00604), preprint; selected primary full-text methods, results and limitations inspected.
- Ma, Chen and Zhang (30 November 2026), [employee behaviour prediction and organisational performance](https://doi.org/10.3389/fpsyg.2026.1923574), peer-reviewed observational study; selected primary full-text methods, findings and limitations inspected.
- LaPosta (accepted 28 November 2026), [Operational Legibility in Agent-Mediated Business Workflows](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.2029967/abstract), accepted abstract; formatted article pending. Acceptance is not a verified final publication date.

This is an editorial research synthesis. For individual appraisals, alternatives, access limitations and proposition mappings, see the [4 December evidence watch](/research/evidence-watch-2026-12-04/).

**Editorial and AI-assistance disclosure, 4 December 2026.** This article expands an earlier draft prepared for the same evidence watch. AI assistance was used for source discovery, comparison, synthesis, drafting and source checks. Links, dates, reported measures and limitations were checked against the selected primary-source passages described above. These checks do not constitute independent subject review, reproduction of the analyses or field validation. Hypothetical examples and proposed applications are identified as editorial contributions, and the OIBOK research release remains unchanged.
