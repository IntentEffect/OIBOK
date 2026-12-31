# RI-02: Organisational Intelligence Measurement and Assessment

## Research protocol and initiation brief

**Version:** 0.1  
**Date:** 28 December 2026, Australia/Sydney  
**Status:** Initial scoping completed; draft protocol for the full review and subsequent assessment research. This protocol is not preregistered. No participant data have been collected and no OIBOK assessment has been validated.  
**Preparation:** AI-assisted source discovery, existing-content audit and research planning for Clayton Read. Independent methodological review remains outstanding.

## 1. Recommendation and purpose

Start RI-02 as the next main OIBOK research initiative. Its purpose is to establish how bounded organisational-intelligence claims can be assessed, what existing measures can contribute, and what evidence would justify their interpretation.

RI-01 has published a literature synthesis and qualified working amendments. Its research hypotheses remain open. RI-02 should support their eventual testing by clarifying constructs, observations, assessment procedures and measurement limits. Additional references or a proposed assessment do not by themselves establish an increase in empirical support for the complete OIBOK model.

The immediate deliverable is a critical review of measurement approaches and an assessment specification. A subsequent field programme would examine feasibility, reliability and validity. These are separate completion milestones.

**Working research question:** How can organisational intelligence be observed and assessed reliably, distinguished from neighbouring capabilities, and evaluated without defining it through the outcomes it is intended to explain?

## 2. Relationship to the six initiatives

| Initiative | Recommended role and timing |
| --- | --- |
| RI-01: Organisational Intelligence and AI Transformation | Published review and working amendments. Continue corrections, external scrutiny and hypothesis tracking alongside later work. |
| RI-02: Organisational Intelligence Measurement and Assessment | Start now. Develop the shared measurement foundation and a bounded assessment protocol. |
| RI-03: Organisational Intelligence and Decision Effectiveness | Next main investigation. Define decision criteria alongside RI-02, then test selected relationships using separate baseline and outcome evidence. |
| RI-04: Organisational Intelligence and Organisational Performance | Scope performance pathways early. Undertake stronger organisation-level attribution work after measurement and intermediate mechanisms are sufficiently specified. Its literature review need not wait for all empirical validation. |
| RI-05: Organisational Intelligence in Human-AI Systems | Targeted companion stream. Supply human-only, AI-assisted and other appropriate comparisons and investigate oversight, retained capability and distribution of effects. |
| RI-06: Organisational Intelligence and Organisational Ontologies | Targeted companion stream. Investigate representation and interoperability mechanisms once the relevant concepts and evidence requirements are explicit. An ontology is not itself a validation result. |

Keep the initiative identifiers. They need not dictate a rigid publication order. Concentrate the next substantive review on RI-02 while using RI-03 to clarify meaningful external criteria. RI-05 and RI-06 can contribute selected cases and boundary conditions without becoming five simultaneous full programmes.

## 3. Existing OIBOK foundations

The checked repository baseline is **496a9047466bd66bb144ff8f4a3cc351bc8220c2**, the publication-verification commit following RI-01. The following are starting materials, not new RI-02 findings:

| Existing material | Reuse in RI-02 |
| --- | --- |
| [Diagnostic and indicator index](https://oibok.org/research/diagnostic-index/), DIAG v0.2, §§2–4 and 12–20 | Existing indicators, stable identifiers, evidence roles, corroboration requirements and warnings against converting the inventory into a single checklist or score. |
| [Chapter 10 working edition](https://oibok.org/knowledge/integrated-and-responsible-organisational-intelligence/working/), §§7.4–7.5 and 19 | Boundaries, units of analysis, claim types and candidate evidence portfolios. |
| Chapter 10 §§23–25 and 29 | Illustrative cases, counterexamples, competing explanations, validity questions and the existing field programme. |
| [Working open-question register](https://oibok.org/research/open-questions/working/) | IQ-011 operationalisation, IQ-013 evidence sufficiency and assessment design, IQ-009 circularity and IQ-014 attribution. IQ-001, 004, 005, 006, 010 and 028 also constrain distinctiveness, transitions, levels, persistence, context and field research. |
| [RI-01 hypotheses](https://oibok.org/research/ri01-hypotheses/) | Candidate empirical tests and separation of prediction, causal evaluation, immediate performance and persistent capability. |

The current six capabilities, Sense, Know, Choose, Mobilise, Learn and Adapt, provide a candidate mapping framework. Contextualise remains connective. Neither the number of capabilities nor the proposed relationships should be assumed to represent an already established statistical measurement model.

### Baseline reconciliation before instrument design

The scoping audit found inherited source-history discrepancies to resolve explicitly:

- DIAG's inventory reports 205 qualities after adding eight Sense dimensions, while its later consolidation and architecture passages retain 197. Chapter 10 also retains 197 in its inventory and quality architecture. Determine which passages describe the earlier eight-chapter inventory and which intend the updated total, then reconcile the text and machine-readable registers.
- IQ-012 still describes the absence of an explicit Chapter 1 quality section, whereas DIAG §3.1 records eight synthesis-labelled additions in Chapter 1 v0.3. Distinguish the historical source gap, the subsequent editorial addition and the still-open question of empirical adequacy.

Resolving these documentation issues would not validate the qualities or close their empirical questions. Preserve the research 1.0 baseline and record any later correction in a clearly identified working revision.

## 4. Research questions

1. **Construct and purpose:** What is being assessed, for whom, for which decision, over which organisational boundary and time horizon?
2. **Existing measures:** Which organisational-intelligence and neighbouring-construct instruments exist, and what evidence supports their intended interpretations?
3. **Observability:** Which behaviours, records, transitions, conditions and repeated episodes provide usable evidence for an OIBOK claim? What cannot be inferred from each source?
4. **Assessment quality:** Can different assessors apply the procedure consistently, can participants understand it, and can it distinguish capability weakness from missing or contradictory evidence?
5. **Distinctiveness and usefulness:** Does an OIBOK assessment add useful information beyond established constructs and simpler workflow or coordination assessments?
6. **Context and change:** Under what circumstances can findings be compared across teams, organisations, sectors, AI arrangements and time? Can real change be distinguished from changed measurement?

## 5. Review design

### Review form and boundaries

Conduct a scoping review with critical appraisal of measurement evidence. The report's eventual coverage claim must match the searches actually completed. If database access is incomplete, describe the resulting review as bounded and state the missing coverage.

Use two linked evidence streams:

- **Instrument and assessment evidence:** original development studies, adaptations, independent validations, replications, unsuccessful validations and applications that test measurement properties.
- **Measurement methodology:** construct definition, measurement-model choice, multilevel inference, observation and coding, reliability, validity, responsiveness, bias and assessment burden.

Conceptual papers and practitioner instruments may clarify constructs and existing alternatives. Keep those roles separate from empirical validation. A paper that reports a relationship between two scores is not automatically a validation of every interpretation or use of those scores.

### Search scope

Search from the earliest relevant literature through the actual final search date; the initial scoping date is 28 December 2026. Record language and access limits. Search publisher pages and institutional repositories, use backward and forward citation searches, and use bibliographic databases where access is available. Candidate databases include Scopus, Web of Science, PsycINFO and ABI/INFORM; this protocol does not claim they have already been searched.

Planned search families, to be translated into each platform's syntax and logged exactly when run:

```text
("organizational intelligence" OR "organisational intelligence")
AND (measur* OR assess* OR scale* OR instrument* OR valid* OR reliab*)

("collective intelligence" OR "learning organization" OR
 "organisational learning" OR "organizational learning")
AND (team* OR organi?ation*)
AND (measur* OR scale* OR instrument* OR valid* OR reliab*)

("absorptive capacity" OR "dynamic capabilities" OR
 "transactive memory" OR "organizational AI capability" OR
 "organisational AI capability" OR "AI readiness")
AND (scale* OR measur* OR valid* OR assess*)

("inter-rater reliability" OR "interrater reliability" OR
 "construct validity" OR "incremental validity" OR
 "measurement invariance" OR "formative measurement")
AND (team* OR organization* OR organisation* OR capability)
```

`organi?ation*` is a platform-dependent wildcard, not universally valid syntax. Retain both spelling variants where necessary. The searches above are planned families, not completed database searches.

### Selection and extraction

Include sources that define an assessment target or supply relevant instrument, observation or measurement evidence. Keep individual perception, team-level performance and organisation-level inference distinct. Exclude purely technical AI benchmarks from direct organisational-measurement evidence, while retaining relevant methodological comparisons under an explicit separate role.

Record the exact search, platform, date, screening decision, access extent and exclusion reason. Deduplicate publication versions and identify overlapping samples. Seek negative and conflicting findings. AI-assisted screening and criticism must be disclosed as such; it is not independent human dual review. Methodological disagreements should be logged and taken to qualified reviewers before empirical use.

For each instrument or assessment, extract:

- Construct definition, intended use, unit and level of inference, population and context.
- Instrument version, original development source, adaptations and permissions for use.
- Measurement model and rationale, domains, item or observation format, and scoring or interpretation rules.
- Development samples, recruitment, missingness, independent validation samples and possible overlap.
- Content evidence, respondent understanding, dimensionality where appropriate, reliability, convergent and discriminant evidence, incremental value, responsiveness and cross-context comparability.
- Common-source bias, retrospective inference, outcome contamination, uncertainty, adverse findings, burden and opportunities for gaming.
- Proposed OIBOK mapping, mapping gaps and prohibited interpretations.

Use an evidence table with explicit limitations and judgements. Avoid a single numerical quality rating that hides different kinds of uncertainty.

## 6. Initial source leads and access status

This is a seed set from a short scoping pass, not the final included corpus. The specific measurement evidence in each original study still requires systematic appraisal.

| Source | Potential contribution | Current access and boundary |
| --- | --- | --- |
| [Albrecht (2002), Organisational Intelligence Profile](https://karlalbrecht.com/wordpress/wp-content/uploads/2014/12/Albrecht-OrganizationalIntelligenceProfile-Qnr.pdf) | An existing explicitly named OI assessment and a construct comparator. | Original author instrument inspected. It is labelled preliminary and is a practitioner source. This pass did not establish independent psychometric validation. Link to the source; do not transplant its questions into a new OIBOK instrument. |
| [Yang, Watkins and Marsick (2004), learning-organisation measurement](https://doi.org/10.1002/hrdq.1086) | A neighbouring construct with reported development and validation evidence for the DLOQ. | Publisher abstract and introductory material available to the scoping team. Detailed methods, tables and later replications need appraisal. Evidence for the learning-organisation construct does not transfer automatically to OIBOK. |
| [Flatten, Engelen, Zahra and Brettel (2011), absorptive-capacity measurement](https://doi.org/10.1016/j.emj.2010.11.002) | Measures of knowledge acquisition, assimilation, transformation and exploitation, with staged development and validation. | Publisher summary, introduction and methodological previews inspected. Full measurement results require verification. Context and construct differ from OIBOK. |
| [Mikalef and Gupta (2021), organisational AI capability](https://doi.org/10.1016/j.im.2021.103434) | A substantive comparator for AI-related OIBOK claims and a case of explicit measurement-model choices. | Publisher-indexed content checked and RI-01 ORG02 appraisal carried forward. RI-01 inspected relevant full-text sections; RI-02 must reappraise instrument properties and subsequent validations. Cross-sectional associations do not establish causal effects. |
| [Boateng et al. (2018), scale-development primer](https://doi.org/10.3389/fpubh.2018.00149) | General methodological guidance for defining domains, evaluating existing measures and developing and evaluating scales where a scale is appropriate. | Relevant full-text methodological sections inspected. This guidance is not an OIBOK validation study and does not establish that all OIBOK evidence should be modelled as a latent scale. |
| [Flake and Fried (2020), measurement transparency](https://doi.org/10.1177/2515245920952393) | Justifying measurement choices and making interpretation and validity evidence inspectable. | Authoritative journal abstract and indexed text inspected. Detailed recommendations require full-text appraisal during the review. |

Some DOI and repository retrievals failed during the parent scoping pass; primary publisher-indexed material supplied the stated access instead. Do not treat retrieval failure as absence of a study or as full-text inspection.

## 7. Candidate assessment design to investigate

Begin with a bounded evidence profile for a defined workflow, team or organisational function. Retain the link between observations and the claim they can support.

An initial profile specification should identify purpose, boundary, decision or response class, observation window, capability and transition mappings, evidence sources, provenance, contradictions, alternative explanations and uncertainty. Distinguish absent evidence, inaccessible evidence, inapplicability and an observed weakness.

Investigate a mixture of records, direct observation, interviews, appropriately designed survey components and repeated work episodes. The six capabilities need not be equally weighted or treated as manifestations of one latent factor. Decide whether each proposed component is a behaviour, condition, relationship or outcome before selecting its measurement model. Apply statistical and qualitative evaluation methods that fit that choice.

Keep capability observations separate from later decision effectiveness and organisational performance. For example, evidence of how a team identifies conflicting information, establishes authority and revises a decision can be recorded before evaluating subsequent consequences. A successful outcome alone cannot establish which mechanism produced it.

An overall index, maturity ranking or organisation-wide claim requires its own justification. Preserve the current no-single-score rule while investigating whether narrower measures can support defensible interpretations.

## 8. Phases, deliverables and completion gates

| Phase | Deliverable | Completion gate |
| --- | --- | --- |
| A. Baseline and scope | Reconciled source map, construct boundaries, intended uses and logged review protocol. | Each proposed claim has an owner, level, observation horizon and explicit exclusions. Historical and current source counts are reconciled. |
| B. Literature and instruments | Evidence register, critical review, comparator map and measurement-gap analysis. | Claim-specific access and validity limitations are visible. Existing measures have been considered before a new one is proposed. |
| C. Assessment specification | Candidate evidence profile, small codebook, collection procedure, rating anchors where justified and OIBOK amendment proposals. | Observations map to constructs and evidence roles; assessors can identify missingness and contradictory evidence; no empirical validation is implied. |
| D. Feasibility and reliability | A prospectively specified pilot with independently coded real cases and documented burden. | Sampling, precision, agreement criteria and revision rules are set before outcomes are examined. Problems trigger revision. |
| E. Validity and usefulness | Comparative and longitudinal evaluation, with independent specialist scrutiny. | Supported interpretations, contextual limits and unsupported uses are reported, including redundancy with simpler or established measures. |

The first research publication can cover phases A–C, if its status and limitations are clear. Phases D–E require access to real organisations, participants and suitable methodological expertise. Set sample sizes from the intended analyses and precision requirements, accounting for observations nested within teams and organisations. A small usability pilot cannot establish organisation-wide validity.

Fictional OIBOK cases can support explanation and assessor training. They are not empirical validation data. Real field studies should establish appropriate participant arrangements and data handling before collection.

## 9. Candidate propositions for later study design

These are study directions, not supported findings or new permanent OIBOK propositions:

- Assessors using a well-defined evidence protocol can reach sufficiently consistent conclusions about the same bounded case.
- Combining appropriate behavioural and record evidence yields useful information beyond a perception-only assessment, relative to its collection burden.
- Selected OIBOK observations provide useful additional information beyond established learning, absorptive-capacity, coordination or organisational AI-capability measures.
- A profile can distinguish change in enacted capability from changes in documentation, resources, outcomes or measurement practice.

Define meaningful thresholds, rival explanations and disconfirming observations before testing. Unreliable observations or imprecise estimates leave questions unresolved. Reliable evidence that a simpler established measure suffices is a useful RI-02 result.

## 10. Immediate next work

1. Reconcile the diagnostic inventory and Sense-quality source history against the pinned baseline.
2. Execute and retain the formal search log; expand the seed set to original instruments, measurement studies and subsequent independent validations.
3. Produce the instrument comparison and construct-to-evidence map.
4. Draft the bounded assessment specification and a separately labelled pilot design.
5. Subject the interpretation and proposed OIBOK amendments to methodological and editorial review before publication or field claims.

The current turn completed the initiation brief, a targeted baseline audit and initial source scoping. The full RI-02 literature review, assessment development and field validation remain to be performed. No RI-02 website publication or change to the research baseline is made by this protocol.

## Appendix: retained parent scoping queries

These are the exact parent-agent discovery queries retained for this brief. They are exploratory searches, not an exhaustive database-search record. The seed set also incorporates clearly identified delegated source leads.

```text
Boateng Neilands Frongillo Melgar Quinonez Young 2018 best practices developing validating scales construct
Flake Fried 2020 Measurement Schmeasurement Questionable Measurement Practices How to Avoid Them
"The construct of the learning organization" "10.1002/hrdq.1086"
"A measure of absorptive capacity" "2011"
"Artificial intelligence capability" "103434"
```

The last three queries used primary-source domain filters for Wiley, ScienceDirect and the NTNU institutional repository as appropriate. Primary sources, relevant OIBOK source files and the RI-01 evidence register were inspected as described above. All scoping occurred on 28 December 2026.
