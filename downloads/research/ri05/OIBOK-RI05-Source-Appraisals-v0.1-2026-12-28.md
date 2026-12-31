# RI-05: source appraisals and lineage

**Working publication edition 0.1. Inspected 28 December 2026.**

These 28 records have different evidence roles. A synthesis and its constituent studies, later versions, follow-ups and reused samples are not independent corroboration. The machine-readable register retains bibliographic metadata, design, allocation and analysis units, exposure, comparator, outcomes, horizon, interests, access and inference limits.

[Full appraisal register, JSON](/downloads/research/ri05/OIBOK-RI05-Source-Appraisal-Register-v0.1-2026-12-28.json) · [CSV](/downloads/research/ri05/OIBOK-RI05-Source-Appraisal-Register-v0.1-2026-12-28.csv) · [Lineage](/downloads/research/ri05/audit/report-and-sample-lineage.json) · [Executed audit](/research/ri-05/audit/)

## RI05-A01

**When combinations of humans and AI are useful: A systematic review and meta-analysis**

Michelle Vaccaro; Abdullah Almaatouq; Thomas W. Malone. 2024. [Primary source](https://www.nature.com/articles/s41562-024-02024-1).

**Status and inspection:** Peer-reviewed, Nature Human Behaviour 8, 2293–2303. Final publication 28 October 2024; inspected author arXiv v2, 29 October 2024, linked to final DOI. Full relevant author text; publisher metadata. Publisher full-text open failed..

**Design and units:** Preregistered systematic review; three-level random-effects meta-analysis. 106 experiments; 370 effect sizes. These are dependent estimates, not 370 independent samples. Analysis: Effect sizes nested within experiments.

**Finding:** Augmentation g=0.64 (95% CI 0.53–0.74); synergy g=−0.23 (−0.39 to −0.07).; Creation subgroup synergy g=0.19 (−0.09 to 0.48), not statistically established; decision subgroup negative.

**Limits and permitted inference:** Very high synergy heterogeneity (I²=97.7%); historical and selected tasks.; Requiring standalone comparators excludes tasks infeasible independently. Comparator-dependent average task performance, not universal synergy or harm.

**Lineage:** RI-01 EMP01; reappraisal of the same synthesis. Review and constituent experiments cannot count as independent corroboration; no new pooled estimate computed.

## RI05-A02

**The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork**

Fabrizio Dell’Acqua; Charles Ayoubi; Hila Lifshitz; Raffaella Sadun; Ethan Mollick; Lilach Mollick; Yi Han; Jeff Goldman; Hari Nair; Stew Taub; Karim R. Lakhani. 2026. [Primary source](https://pubsonline.informs.org/doi/10.1287/orsc.2025.20702).

**Status and inspection:** Peer-reviewed, Organization Science 37(4), 1217–1242. Final article, online 12 June 2026; supersedes NBER working-paper report. Full relevant final publisher text..

**Design and units:** Preregistered 2×2 field experiment. 826 attendees; 791 randomly assigned workshop completers; 550 proposal units. 776 supplied complete post-task surveys. Analysis: Individual or dyad proposal; survey outcomes at participant level.

**Finding:** Assisted individuals and unaided pairs both improved proposal ratings over unaided individuals; authors describe comparable quality. AI proposals showed more balanced technical/commercial orientation.

**Limits and permitted inference:** No formal equivalence test for assisted individuals versus unaided pairs identified in displayed Table 2; similar scores do not establish interchangeability.; One company, newly formed pairs, short task; incomplete dyads reassigned; emotional findings exploratory/self-reported. Local effects of assigned work arrangements on proposal outcomes.

**Lineage:** RI-01 EMP04 already uses final n=791; this is not a newly discovered baseline error. NBER n=776 and final n=791 concern the same workshops. Endnote 8 identifies 776 complete survey cases; do not pool versions.

## RI05-A03

**Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of Artificial Intelligence on Knowledge Worker Productivity and Quality**

Fabrizio Dell’Acqua; Edward McFowland III; Ethan Mollick; Hila Lifshitz; Katherine C. Kellogg; Saran Rajendran; Lisa Krayer; François Candelon; Karim R. Lakhani. 2026. [Primary source](https://pubsonline.informs.org/doi/10.1287/orsc.2025.21838).

**Status and inspection:** Peer-reviewed, Organization Science; online 11 March 2026. Final 2026 article; earlier HBS Working Paper 24-013 reports same experiment. Full relevant final publisher text..

**Design and units:** Preregistered laboratory-in-the-field randomisation. 758 consultants: 385 inside-frontier and 373 outside-frontier participants, without overlap between task arms. Analysis: Participant/task outcomes within the assigned arm.

**Finding:** Inside-frontier output improved. For the single outside case, correctness was 84.5% unaided versus 60.0% and 70.6% in AI arms: about −19 percentage points pooled. Table 7 arm coefficients −0.245 (SE .054) and −0.139 (SE .053).

**Limits and permitted inference:** One firm and one selected outside case; different outcome scales across arms; subjective ratings and incentives restrict transfer. Assigned-package effects for these tasks, not a universal task classifier.

**Lineage:** RI-01 EMP03; current baseline already distinguishes percentage points. Working paper and final report are the same experiment; two task arms are distinct participants within one firm.

## RI05-A04

**Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity**

Joel Becker; Nate Rush; Beth Barnes; David Rein. 2025. [Primary source](https://arxiv.org/abs/2507.09089).

**Status and inspection:** Research preprint; no peer-reviewed final verified. arXiv v2, 25 July 2025. Initial v1 inspection followed by v2 methods/results reconciliation. Full relevant current author preprint text..

**Design and units:** Task-level randomised permission to use AI. 16 developers and 246 tasks; mean prior repository experience five years. Analysis: Task completion time; log-linear model adjusts predicted difficulty, with clustering/bootstrap sensitivity.

**Finding:** AI permission increased completion time by 19% (95% CI +2% to +39%). Developers expected 24% less time beforehand and perceived 20% less afterward.

**Limits and permitted inference:** Small selected developer population; mature familiar repositories; task selection, tool proficiency and time recording limit transfer to other settings or newer tools. Credible bounded negative task result for early-2025 tools; not a late-2026 productivity estimate.

**Lineage:** RI-01 EMP09 inspected v1; RI-05 updates inspection to v2, with unchanged headline result. RI05-A05 includes ten returning developers; it is not independent replication. Versions v1/v2 are one report lineage.

## RI05-A05

**We are Changing our Developer Productivity Experiment Design**

Joel Becker; Nate Rush; Tom Cunningham; David Rein; Khalid Mahamud. 2026. [Primary source](https://metr.org/blog/2026-02-24-uplift-update/).

**Status and inspection:** Primary research-team update; not peer-reviewed. 24 February 2026 official update. Full primary update; underlying data not reanalysed..

**Design and units:** Attempted task-randomised follow-up, with substantial selection and measurement limitations. 57 developers: ten returning and 47 new; 143 repositories; more than 800 tasks. Analysis: Task time, reported separately for returning and new developers.

**Finding:** Estimated time changes favoured AI: returning −18% (95% CI −38% to +9%); new −4% (−15% to +9%). Authors judge these unreliable estimates of current productivity impact.

**Limits and permitted inference:** Avoidance of no-AI work, withheld tasks, changed compensation and concurrent-agent time attribution; both intervals include zero. Evidence of measurement and selection problems, not established reversal or continued slowdown.

**Lineage:** RI-01 EMP10; same primary update reappraised. Ten participants overlap RI05-A04; 47 are new. Later tasks and tools differ; neither full independence nor identical panel assumed.

## RI05-A06

**The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers**

Kevin Zheyuan Cui; Mert Demirer; Sonia Jaffe; Leon Musolff; Sida Peng; Tobias Salz. 2026. [Primary source](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535).

**Status and inspection:** Peer-reviewed final, Management Science 72(11), 9408–9420; detailed inspection uses earlier author manuscript. Final metadata/abstract 27 February 2026; full author manuscript June 2025, whose final equivalence is unverified. Full relevant June 2025 author manuscript; final publisher abstract only..

**Design and units:** Three company-run randomised access experiments; post-registered. 4,867 analysed developers in the June 2025 manuscript: Microsoft 1,521, Accenture 316, anonymous company 3,030 after Appendix A exclusions; three organisations. Analysis: Developer-week; random assignment instruments adoption, weighted by period-specific compliance differences; pooled precision weighting.

**Finding:** Author manuscript's pooled completed-pull-request estimate is +26.08% (SE 10.3 percentage points), a weighted-IV local average treatment effect, not access ITT. Individual trials are noisy.

**Limits and permitted inference:** Final full methods not inspected; ad hoc company designs, post-randomisation exclusions, compliance, changing instrument strength and limited quality proxies. Local adoption effect under IV assumptions, not universal developer acceleration or 26% less time.

**Lineage:** RI-01 ROOT02 was abstract-only. RI-05 extends access through the author version, not new independent evidence. Three trials in one report; manuscript/final same study lineage. Possible organisational overlap with other anonymised software datasets unresolved.

## RI05-A07

**Artificial Intelligence in the Firm: Bottlenecks in Software Production**

Fiona Chen; James Stratton. 2026. [Primary source](https://fion.ac/jellyfish.pdf).

**Status and inspection:** Harvard job market working paper; not peer-reviewed final. Current PDF dated 16 December 2026; first version 7 January 2026. Full relevant current author PDF sections; appendix/data not comprehensively audited..

**Design and units:** Observational firm-adoption difference-in-differences plus calibrated production model. 445 million work events; 720,542 workers at 655 firms. Model-specific analytic samples are smaller. Analysis: Firm-month; firm-clustered errors; not individual events as independent treatment units.

**Finding:** Intermediate coding gains passed through incompletely to final software-output proxies; agent adoption accompanied greater review burden. No clear aggregate employment effect detected.

**Limits and permitted inference:** Parallel-trend/no-confounding assumptions; larger firms adopt earlier; pretrends cannot establish identification. Platform-selected firms and administrative proxies restrict transfer. Conditional evidence for workflow constraints; model simulations are not observed future outcomes.

**Lineage:** November evidence supplement WAI-02 inspected 19 November version introduction; RI-05 updates version and methods depth. No RI-04 appraisal record found. November/December versions use the same dataset lineage. Possible overlap with anonymised employers in other software studies unresolved.

## RI05-A08

**Generative AI at Work**

Erik Brynjolfsson; Danielle Li; Lindsey Raymond. 2025. [Primary source](https://academic.oup.com/qje/article/140/2/889/7990658).

**Status and inspection:** Peer-reviewed, Quarterly Journal of Economics 140(2), 889–942. Final article published 4 February 2025. Full relevant final publisher text through publisher Silverchair host..

**Design and units:** Staggered rollout analysed by difference-in-differences; main sample not fully randomised. 5,172 agents; about 3 million chats; 1,636 agents observed after AI access. Analysis: Agent-month; agent fixed effects and agent-clustered errors.

**Finding:** Reported mean resolved-issues/hour gain 15%; larger gains for less-skilled/experienced agents. Highest-skilled workers had small speed gains and small quality declines; outage results are consistent with learning.

**Limits and permitted inference:** Nonrandom rollout, one workflow and firm-specific training. Outages do not constitute a randomised long-term retention test. Plausible local effects conditional on rollout assumptions; learning evidence remains bounded.

**Lineage:** RI-01 EMP02; baseline already uses final 5,172 and +15%, not earlier working-paper values. Working-paper and final reports are one sample lineage, not independent studies.

## RI05-A09

**Scaffolding Human–AI Collaboration: A Field Experiment on Behavioral Protocols and Cognitive Reframing**

Alex Farach; Alexia Cambon; Lev Tankelevitch; Connie Hsueh; Rebecca Janssen. 2026. [Primary source](https://arxiv.org/abs/2604.08678).

**Status and inspection:** Working-paper preprint. arXiv v2, 19 April 2026; revision changes table placement only according to history. Full relevant v1/v2 author text and current version history..

**Design and units:** Pair-randomised two-arm bundled intervention, confounded with AM/PM session. 388 employees in 194 pairs (97 per arm). Task A produced documents from 93 control/71 treatment pairs; Task B from 123/87 individuals. Analysis: Task A pair document; Task B individual with pair-clustered uncertainty.

**Finding:** Structured arm had lower Task A quality and document production. Task B's prespecified continuous quality comparison was not significant; the positive perfect-score result used a post-hoc binary threshold.

**Limits and permitted inference:** Session confound, severe differential missing production, LLM length sensitivity and carryover prevent clean isolation of mechanisms. Task B binary effect may reflect selection. Adverse/null associations in these bundled conditions; neither universal harm from scaffolding nor validated mindset training.

**Lineage:** No matching source found in searched baseline repository text. v1/v2 and project page are the same experiment. Task B follows Task A in the same participants.

## RI05-A10

**Measuring the Self-Reported Impact of Early-2026 AI on Technical Worker Productivity**

Joel Becker. 2026. [Primary source](https://metr.org/blog/2026-05-11-ai-usage-survey/).

**Status and inspection:** Primary METR survey report; not peer-reviewed. 11 May 2026 official report. Full relevant primary report, including methodology and anomaly exclusion appendix..

**Design and units:** Cross-sectional convenience survey with retrospective and forecast questions. 359 raw unique respondents; ten excluded for response-quality flags, leaving 349. Analysis: Respondent; reported counterfactual productivity rather than observed experiment.

**Finding:** Median reported value multipliers differed by question (1.4–2x), while reported speed was 3x. These are perceptions, not measured causal gains.

**Limits and permitted inference:** Convenience sample, approximately 2% response to emailed invitations, counterfactual recall and selection; internal consistency cannot establish accuracy. Describes selected respondents' beliefs and measurement difficulties, not a current productivity treatment effect.

**Lineage:** No matching source found in searched baseline repository text. Participant overlap with METR experimental samples not established; this is a separate design, not independent confirmation of their effects.

## RI05-B01

**Does AI Assistance Enhance or Erode Expertise? Evidence from a Three-Month Field Experiment in Patent Drafting**

David Autor; Tanya Rodchenko; Josh Martin; Zanna Iscenko; Scott Strand; David Pearl; Melissa Ferere. 2026. [Primary source](https://blueprintcdn.com/wp-content/uploads/2026/10/AI-Assistance-Autor.pdf).

**Status and inspection:** Working paper; peer review not established MIT Blueprint working paper 2026.10, manuscript dated 7 October 2026; NBER rev0 full text inaccessible Relevant primary methods and results inspected.

**Design and units:** Preregistered individual randomisation within firm/experience strata 133 randomised (90 intervention, 43 control); 105 at day 10, 98 at day 90; 91 redlining assessments Analysis: Practitioner; some specifications stack blinded grader ratings

**Finding:** Drafting improved. Unaided redlining gains concentrated among senior practitioners; junior average effect was inconclusive with mixed tails.

**Limits and permitted inference:** Completion samples, small subgroups, no baseline redlining; possible prohibited AI use weakens some estimates. Exposure features changed. Bounded individual task and subsequent unaided assessment evidence; no inevitable junior deskilling or organisation-level learning conclusion.

**Lineage:** WAI-03 in content/research/working-with-ai-evidence-update.md; earlier edition remains historical. NBER, MIT and author/publicity routes concern the same report family; exact NBER/MIT version equivalence not verified.

## RI05-B02

**How AI Impacts Skill Formation**

Judy Hanwen Shen; Alex Tamkin. 2026. [Primary source](https://arxiv.org/html/2601.20245v3).

**Status and inspection:** arXiv preprint v3 submitted 23 November 2026; PDF front matter dated 24 November; v1 also inspected Relevant primary methods and results inspected.

**Design and units:** Individual randomised experiment 53 completed; one preregistered exclusion; 52 analysed, 26 per arm Analysis: Developer

**Finding:** AI arm scored 4.15 marks lower: 15.4 percentage points of the 27-mark maximum (d=.738, p=.010). Time difference was inconclusive (p=.391).

**Limits and permitted inference:** Small selected sample; interaction-pattern clusters observational; immediate assessment cannot establish lasting skill loss. An assistance/learning tradeoff in this task configuration, not universal harm or a causal benefit of any observed prompting style.

**Lineage:** No exact earlier source ID located in the inspected baseline research files. v1 and v3 are the same study, not replication.

## RI05-B03

**Generative AI without guardrails can harm learning: Evidence from high school mathematics**

Hamsa Bastani; Osbert Bastani; Alp Sungu; Haosen Ge; Özge Kabakcı; Rei Mariman. 2025. [Primary source](https://www.pnas.org/doi/10.1073/pnas.2422633122).

**Status and inspection:** PNAS journal article 25 June 2025 article; 20 August 2025 affiliation correction inspected Relevant primary methods and results inspected.

**Design and units:** Classroom-randomised trial Nearly 1,000 students; main table has 2,848 student-session observations, not unique students Analysis: Student-session with study dependence adjustments

**Finding:** Both assistants improved assisted scores. Base worsened subsequent unaided scores; Tutor's unaided difference was inconclusive.

**Limits and permitted inference:** One school; honours classes excluded; Tutor is a bundle; supplement not fully audited. Guarded design can change the observed tradeoff. A nonsignificant Tutor effect is not proof of positive learning or equivalence.

**Lineage:** RI-01 EMP14; the earlier manuscript already distinguishes learning from assisted performance. Article, correction and mirrors belong to one study family.

## RI05-B04

**The Impact of Generative AI on Critical Thinking: Self-Reported Reductions in Cognitive Effort and Confidence Effects From a Survey of Knowledge Workers**

Hao-Ping (Hank) Lee; Advait Sarkar; Lev Tankelevitch; Ian Drosos; Sean Rintel; Richard Banks; Nicholas Wilson. 2025. [Primary source](https://seanrintel.com/publications/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers.pdf).

**Status and inspection:** CHI 2025 conference paper; author manuscript inspected Author manuscript; exact publisher-file equivalence not verified Relevant primary methods and results inspected.

**Design and units:** Cross-sectional survey plus qualitative analysis 319 workers; reported retained total 936 task examples Analysis: Task example; respondent random intercept

**Finding:** Greater task-specific confidence in AI associated with less reported critical thinking; work shifts toward verification/integration.

**Limits and permitted inference:** Self-report and selection; effort/critical-thinking conflation acknowledged; confidence is not objective expertise. Example-cleaning arithmetic is internally inconsistent (957 minus 11 minus 11 versus 936). Mechanism hypotheses and reported work practices, not measured cognitive decline or causal deskilling.

**Lineage:** No exact earlier source ID located in the inspected baseline research files. Author PDF, Microsoft record and CHI DOI represent one paper.

## RI05-B05

**Generative AI enhances individual creativity but reduces the collective diversity of novel content**

Anil R. Doshi; Oliver P. Hauser. 2024. [Primary source](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532/).

**Status and inspection:** Science Advances journal article Published 12 July 2024; PMC full-text copy inspected Relevant primary methods and results inspected.

**Design and units:** Preregistered online randomised experiment 293 analysed writers/stories; 600 separate evaluators Analysis: Story/ratings; evaluator dependence considered

**Finding:** Assisted stories rated better, especially for lower baseline creativity; stories became more similar within assistance arms.

**Limits and permitted inference:** Nonprofessional sample, constrained stories and rating/embedding proxies; no later independent creativity test. A local output-quality/diversity tension. Neither inevitable homogenisation nor loss of creative capability follows.

**Lineage:** RI-01 EMP07; retained as historical lineage, reappraised with contrary RI05-B06. Science, PMC and UCL routes are one article; no sample overlap established with RI05-B06.

## RI05-B06

**How AI Ideas Affect the Creativity, Diversity, and Evolution of Human Ideas: Evidence From a Large, Dynamic Experiment**

Joshua Ashkinaze; Julia Mendelsohn; Qiwei Li; Ceren Budak; Eric Gilbert. 2025. [Primary source](https://arxiv.org/html/2401.13481).

**Status and inspection:** Collective Intelligence 2025 conference paper arXiv 2401.13481v3, 31 July 2025 Relevant primary methods and results inspected.

**Design and units:** Randomised repeated alternative-uses tasks with sequential idea chains 844 participants, 3,414 responses across up to five trials Analysis: Repeated response and chain; mixed models

**Finding:** High exposure increased collective diversity and change; no detected average creativity gain (overall condition p=.97).

**Limits and permitted inference:** Selected volunteers; automated metrics; limited objects, short chains and moderation changes; null not equivalence. A contrary diversity result under a different design; not a direct replication or evidence of durable organisational creativity.

**Lineage:** No exact earlier source ID located in the inspected baseline research files. Conference and arXiv reports share the experiment; distinct design/sample from Doshi/Hauser.

## RI05-B07

**Experimental Evidence on the Learning Impact of Generative AI**

Zara Contractor; Germán Reyes. 2026. [Primary source](https://docs.iza.org/dp18792.pdf).

**Status and inspection:** IZA discussion paper 18792 July 2026 working paper Relevant primary methods and results inspected.

**Design and units:** Random allocation to AI-allowed versus forbidden learning 211 first-session students; 204 returned Analysis: Student; time-slot fixed effects, robust standard errors

**Finding:** AI access raised immediate unaided correctness by 6.7 percentage points (p=.034); one-week gain 5.1 points (p=.027).

**Limits and permitted inference:** Selected university sample, short horizon, lab assignment context, early protocol glitches; usage styles not randomised. Positive retained learning is possible in a specified setting; not a general benefit or long-term organisational persistence.

**Lineage:** No exact earlier source ID located in the inspected baseline research files. IZA landing page, PDF and presentations refer to the same study.

## RI05-B08

**Scaffold or Crutch? Immediate Benefits and an Unresolved Delayed Cost of LLM-Assisted Practice in Vocational Education**

Shunping Li. 2026. [Primary source](https://www.mdpi.com/2073-431X/15/11/827).

**Status and inspection:** Computers 15(11), 827 journal article 13 November 2026 publisher text Relevant primary methods and results inspected.

**Design and units:** Class-randomised 2×2 training/test-access factorial Eight classes, 272 immediate assessments, 236 delayed Analysis: Student with class-level sensitivity analyses

**Finding:** Delayed training estimate −4.1/100 points; assignment-level inference inconclusive (randomisation p=.208/.333; wild bootstrap p=.114).

**Limits and permitted inference:** Eight clusters, 13.2% attrition, unequal help channels/doses, unvalidated copying measure; model-based significance does not resolve design-level uncertainty. A possible delayed cost requiring better precision, not established harm or established absence.

**Lineage:** No exact earlier source ID located in the inspected baseline research files. Single study; cited reviews and trials not independent replications of this design.

## RI05-B09

**AI Assistance Reduces Persistence and Hurts Independent Performance**

Grace Liu; Brian Christian; Tsvetomira Dumbalska; Michiel A. Bakker; Rachit Dubey. 2026. [Primary source](https://arxiv.org/html/2604.04721v6).

**Status and inspection:** COLM 2026 conference paper; proceedings metadata inspected Methods/results inspected in arXiv 2604.04721v6, 13 October 2026; exact proceedings-file equivalence not verified Relevant primary methods and results inspected.

**Design and units:** Three individual randomised assistance/withdrawal experiments 1,222 recruited; analytic samples 305, 585 and 168 Analysis: Participant/problem

**Finding:** Unaided correctness fell. Replication aggregate skipping difference was inconclusive (p=.239), despite the broad title.

**Limits and permitted inference:** First study excludes on post-treatment performance; short tasks, surprise withdrawal and no delayed follow-up; usage styles observational. Immediate withdrawal/persistence effects in these settings, not longitudinal deskilling or proven learning mechanism.

**Lineage:** No exact earlier source ID located in the inspected baseline research files. Three experiments within one report family; arXiv and conference reports not separate replications.

## RI05-C01

**To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted Decision-making**

Zana Buçinca; Maja Barbara Malaya; Krzysztof Z. Gajos. 2021. [Primary source](https://iis.seas.harvard.edu/papers/2021/bucinca21trust.pdf).

**Status and inspection:** PACMHCI 5(CSCW1), Article188 April2021 author copy Relevant full-text sections inspected.

**Design and units:** Mixed repeated-measures experiment 199 analysed from260 recruited;49 exclusions and12 exploratory-only cases omitted Analysis: Participant trials; mixed models

**Finding:** Forcing reduced wrong-advice acceptance relative to simple explanations, without eliminating it. Stronger designs were less preferred; benefit varied with cognitive motivation.

**Limits and permitted inference:** Simulated, bounded task; post-recruitment exclusions. Reduced overreliance is not equivalent to improved total organisational performance. Selected interface designs altered reliance in this task; no universal intervention effect.

**Lineage:** RI01 EMP08, Evidence Register and Manuscript; same report/sample reused. Author, arXiv and publisher routes are one report, not replications.

## RI05-C02

**Explanations Can Reduce Overreliance on AI Systems During Decision-Making**

Helena Vasconcelos; Matthew Jörke; Madeleine Grunde-McLaughlin; Tobias Gerstenberg; Michael S. Bernstein; Ranjay Krishna. 2023. [Primary source](https://cicl.stanford.edu/papers/vasconcelos2022explanations.pdf).

**Status and inspection:** PACMHCI 7(CSCW1), Article129 Final citation/footer: April2023; filename contains2022 Selected relevant full text inspected.

**Design and units:** Controlled online maze experiments Study1 N340; Study2 adds170 and reuses170 Study1 highlight-condition records. Other studies not independently extracted. Analysis: Maze trials with mixed-effects models

**Finding:** Easy-to-check explanations reduced overreliance in harder mazes. Difficult written explanations did not improve on prediction-only in exploratory comparisons.

**Limits and permitted inference:** Synthetic verification task. Cost-benefit account is the authors’ interpretation; it is not universal causal mediation. Explanation effects depend on their verification affordances and task difficulty.

**Lineage:** No exact title/DOI match found in searched baseline research files. Studies1–2 share170 participants; do not sum reported study Ns as independent participants.

## RI05-C03

**Putting AI on the Org Chart: Evidence on Delegation and Accountability**

Emma Wiles; Megan Hsu; Julie Bedard; Matthew Kropp. 2026. [Primary source](https://www.emmawiles.com/storage/ai_employee.pdf).

**Status and inspection:** Author-hosted working draft PDF19September2026; landing title/date conflict unresolved Relevant primary methods/results inspected.

**Design and units:** Individually randomised role-framing experiment 1261 registered;857 completed;44 attention exclusions;813 analysed. Separate1500-person survey descriptive only. Analysis: Manager document-review outcomes

**Finding:** Average review/oversight effects were statistically insignificant; adverse findings were concentrated in the reported prior org-chart subgroup.

**Limits and permitted inference:** Org-chart status was measured, not randomised; primary moderator differs from preregistered framing measure. All-no-error F1 cases were missing. Subsequent review and final quality unobserved. Role-framing effects within this task; not effects of actual organisational agent adoption.

**Lineage:** No exact title/author-PDF match found in searched baseline research files. Landing describes1261 survey respondents; experiment denominator is813. Descriptive1500 survey is not a second framing experiment.

## RI05-C04

**Human oversight of agentic systems in practice: Examining the oversight work, challenges, and heuristics of developers using software agents**

Shipi Dhanorkar; Samir Passi; Mihaela Vorvoreanu. 2026. [Primary source](https://arxiv.org/html/2606.05391v1).

**Status and inspection:** FAccT2026; author submitted copy inspected arXiv v1,3June2026 Relevant methods, findings and limitations inspected.

**Design and units:** Exploratory interview study; inductive coding 17 developers;12 at authors’ employer;5 elsewhere; one screened interview excluded Analysis: Interview accounts and themes

**Finding:** Participants described advance constraints, co-planning, monitoring and post hoc review; checking relied on imperfect practical heuristics.

**Limits and permitted inference:** Snowball/intensity sample; self-report; temporal interview prompts helped shape taxonomy. Mostly small tasks and well-resourced firms; no measured intervention effectiveness. Situated descriptions and hypotheses, not prevalence or causal effectiveness estimates.

**Lineage:** No exact title/DOI match found in searched baseline research files. Distinct developer study from unresolved Passi/Singh computational-biology report; no independence assumption beyond inspected settings.

## RI05-C05

**Why Do Multi-Agent LLM Systems Fail?**

Mert Cemri; Melissa Z. Pan; Shuyi Yang; Lakshya A. Agrawal; Bhavya Chopra; Rishabh Tiwari; Kurt Keutzer; Aditya Parameswaran; Dan Klein; Kannan Ramchandran; Matei Zaharia; Joseph E. Gonzalez; Ion Stoica. 2025. [Primary source](https://arxiv.org/html/2503.13657v3).

**Status and inspection:** NeurIPS2025 Datasets and Benchmarks arXiv v3,26October2025; final venue metadata checked Relevant full text inspected.

**Design and units:** Failure taxonomy/dataset construction and technical case studies 1642traces across7frameworks; taxonomy initially developed from150traces with expert input Analysis: Execution trace and failure label

**Finding:** Failures include role/state problems, inter-agent coordination and incomplete or incorrect verification. Presence of a verifier did not ensure success.

**Limits and permitted inference:** Most corpus annotation used an LLM judge; initial human work is a subset. Benchmarks differ across systems; failure frequencies are not universal reliability rates. Candidate failure diagnostics within tested systems; no organisational validation.

**Lineage:** No exact title/arXiv match found in searched baseline research files. Earlier abstract states5frameworks/150traces; v3 expands corpus. These are versions, not independent replications.

## RI05-C06

**Position: Multi-Agent Systems Should Prioritize Concurrency Control**

Xin Yang; Letian Li; Zimo Ji; Terry Jingchen Zhang; Wenyuan Jiang. 2026. [Primary source](https://proceedings.mlr.press/v306/yang26dy.html).

**Status and inspection:** ICML2026 position paper, PMLR306 Author arXiv v1 copy inspected; publisher PDF inaccessible Selected primary argument sections inspected.

**Design and units:** Position paper; synthesis and illustrative mechanism None Analysis: Conceptual concurrency hazards

**Finding:** Authors argue that some coordination failures reflect stale state or conflicting writes; their stated scope excludes many disjoint-input systems.

**Limits and permitted inference:** Proposed lens, not independent experimental validation. Quantitative tables summarize other reports and are not additional samples. A defensive design hypothesis for shared-state coordination.

**Lineage:** No exact title/arXiv match found in searched baseline research files. Cites MAST and other benchmarks; do not count those estimates again.

## RI05-C07

**Worse Together: How Performance Breaks Down in Multi-User Multi-Agent Teams**

Sahan Paliskara; Nattaput Namchittai; Andrew Lampinen. 2026. [Primary source](https://arxiv.org/html/2610.00583v1).

**Status and inspection:** Preprint; no peer-reviewed venue verified v1; displayed30September2026; arXiv DOI marked pending Relevant full text inspected.

**Design and units:** Simulated multi-user, tool-using agent benchmark 77scenarios/4environments; up to5models; default20episodes per scenario/formation with exceptions Analysis: Episode and scenario outcomes

**Finding:** Separate agents often underperformed a coordinator; direction/size varied by model, setting and mitigation. Some lead-based conditions exceeded the coordinator.

**Limits and permitted inference:** No human field trial. Unequal model coverage/API exclusions; intervals conditional on chosen scenarios. Behaviour judges lacked human validation; outcomes mechanically scored. Technical coordination risks and candidate mitigations in these simulated environments.

**Lineage:** No exact title/arXiv match found in searched baseline research files. MAMUBench subset has74scenarios/3environments; not a separate study. MAST citations are background.

## RI05-C08

**ARIA Evaluation Planning Manual: Elements of ARIA-Style AI Evaluations**

Theodore Jensen; Mark Przybocki; Monica Kodwani; Kristen Greene; Patrick Hall; Razvan Amironesei; Craig Greenberg. 2026. [Primary source](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=962584).

**Status and inspection:** NIST AI200-3 planning manual September2026; publication18September2026 Relevant official guidance inspected.

**Design and units:** Evaluation planning guidance None Analysis: Guidance elements; no outcome sample

**Finding:** Manual separates target concept, context, application/scenario allocation, human testing and traceable logs. User testing need not occur in the field.

**Limits and permitted inference:** Not an efficacy study, universal standard, certification or proof of agent oversight effectiveness. A current official evaluation-planning resource.

**Lineage:** OPEN v0.6 preserves ARIA programme note at source heading29.12; this2026manual is a distinct document. Programme/pilot references do not turn this manual into an independent empirical report.

## RI05-C09

**Announcing the AI Agent Standards Initiative for Interoperable and Secure Innovation**

NIST / CAISI. 2026. [Primary source](https://www.nist.gov/news-events/news/2026/02/announcing-ai-agent-standards-initiative-interoperable-and-secure).

**Status and inspection:** Official initiative announcement 17February2026; page updated18February2026 Official announcement inspected.

**Design and units:** Institutional announcement None Analysis: None

**Finding:** Announces work toward agent interoperability and security standards; it does not announce completed universal standards.

**Limits and permitted inference:** No empirical evaluation or final standard established by this page. Later deliverables require separate verification. Status and direction of an official standards initiative at the inspected date.

**Lineage:** Baseline OPEN notes emerging agent standards; exact announcement match not found in searched research sources. Not an independent empirical sample or replacement for ARIA.
