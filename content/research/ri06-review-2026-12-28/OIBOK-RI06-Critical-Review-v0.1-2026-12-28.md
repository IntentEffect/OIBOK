# Organisational Intelligence and Organisational Ontologies

## Shared meaning, interoperability and the evidence for useful work

**Research initiative:** RI-06  
**Working publication edition:** 0.1  
**Date:** 28 December 2026, Australia/Sydney  
**Baseline:** IntentEffect/OIBOK commit `41665f638ee7d1c8e0e7df97f3cfb0ada77d029d`.  
**Preparation:** AI-assisted source discovery, appraisal, synthesis, criticism and editorial integration for Clayton Read and OIBOK. Independent human methodological review and field validation remain outstanding.

## Abstract

Organisational ontologies can make selected concepts and relationships explicit, support information exchange and help people or systems answer questions about work. Those contributions are different from demonstrating organisational intelligence. This bounded critical review appraises eighteen primary-source records spanning foundational methods, standards, implementation reports, industrial systems, qualitative organisational research and recent technical studies. Two further relevant leads remain access-limited. It is an adaptive, purposive review, not an exhaustive systematic review or a new empirical study.

The evidence supports several representational and technical mechanisms, along with important limits. Formal consistency, record conformance, successful exchange, task usefulness and sustained organisational outcomes require different evidence. Industrial reports show that modelling, mappings, interfaces, specialist support and the fit with users' concepts belong to the intervention. Some newer experiments find no overall advantage from providing richer ontology structure in their tested setting. These results neither establish universal benefit nor universal uselessness.

RI-06 proposes a purpose-bound representation and evaluation specification, a blank optional record, competency-question worksheet and staged study pathway. It integrates qualified findings into current working chapters, terminology and registers while preserving the research 1.0 baseline and earlier evidence classifications. The contribution is a more testable account of a possible mechanism. It does not supply a canonical executable OIBOK ontology, a validated intelligence score or an established causal effect on organisational performance.

## 1. Question and place in the programme

**Under what conditions do organisational ontologies improve shared interpretation, retrieval, coordination or decisions compared with feasible simpler alternatives, and what evidence connects those changes to sustained organisational capability?**

The roadmap assigns this question to RI-06. RI-02 distinguishes observations from the construct being assessed. RI-03 distinguishes decision-time evidence from later outcomes. RI-04 separates capability, implementation and organisational performance. RI-05 compares complete human-AI arrangements. RI-06 examines what a representation contributes inside those arrangements.

OIBOK already discusses shared vocabulary, context, provenance, authority, knowledge transfer and accepted handoffs. The current Guide also compares vocabulary, definitions and additional relationships, and recommends reserved cases and independent users. This review consolidates and extends that guidance. It does not present earlier practice proposals as new empirical findings.

The central analytical risk is substitution: observing a well-structured model and treating that as evidence of a capable organisation. A representation may describe an ideal procedure that nobody follows. It may encode an obsolete rule accurately. A query may return the right person while the action remains unauthorised. Each result can be technically coherent yet insufficient for the organisational claim.

## 2. Method, coverage and limits

The review uses general-web discovery, exact-title retrieval, author and institutional copies, publisher manuscripts, arXiv versions and official W3C documents. Three AI-assisted streams covered foundational/standards sources, technical/industrial studies and adjacent conceptual/organisational evidence. The [protocol](/research/ri-06/protocol/) was recorded after initial discovery and baseline inspection; it is not preregistered. The [executed audit](/research/ri-06/audit/) records actual queries, access and unresolved leads.

The eighteen records comprise eight foundation/standards/implementation records, eight technical or industrial reports and two additional foundational/organisational papers. This is a report count, not a count of independent organisational-effect studies. The three Optique reports share a programme and repeated industrial pilot evidence. PROV-O and its implementation report belong to one standards family. Earlier OIBOK coverage of two December 2026 preprints is prior use of the same evidence.

Relevant methods and results were inspected at the access depth recorded for each source. A publicly available full text was not necessarily read in every detail. The Wiśniewski competency-question study was appraised through its 2018 preprint, with its later journal publication identified separately. OptiqueVQS was inspected through a public journal manuscript with placeholder pagination. LLM-generation and recent climate/manufacturing sources retain their specific preprint versions. Detailed cost-model evidence from ONTOCOM and the final 2016 interface-comparison paper was not obtained; they are unresolved leads rather than included effect evidence.

Selection was purposive and predominantly English. No subscription database search, complete citation census, independent human dual screening or meta-analysis is claimed. Publication status alone was not used as a quality score. The sources were appraised for the particular claim, comparison, unit, access, version, dependency and plausible alternative explanation. The [source register](/research/ri-06/sources/) provides the primary links and inspected locations; the downloadable claim ledger connects each retained proposition to its evidence and inference limit.

## 3. What is being represented?

For this review, an **organisational ontology** is an explicit, purpose-bound account of selected organisational concepts and relationships, with enough stated meaning to support its intended interpretation and use. The degree of formalisation should be declared. This is RI-06's operational convention, informed by established ontology methods, rather than a newly validated organisational construct.

| Representation | Typical contribution | What possession alone does not establish |
| --- | --- | --- |
| Vocabulary | Names and agreed use of terms | That different people understand or apply them consistently. |
| Taxonomy | Categories and classification relations | Complete coverage of work, exceptions or relationships. |
| Schema | Structure and constraints for records or exchanges | Accuracy of the recorded facts or appropriateness of the categories. |
| Ontology | Explicit concepts, relations and, where used, formal axioms | Complete knowledge, valid authority or operational usefulness. |
| Knowledge graph | Connected assertions about entities and relationships, possibly using one or more ontologies | Truth, currency or completeness of those assertions. |
| Organisational practice | What people and systems actually do, with authority, resources and consequences | That the practice follows its documented model or produces the intended result. |

These categories overlap in implementations; they are useful distinctions rather than a universal ranking of technical sophistication. A spreadsheet can express sufficient relationships for a narrow problem. A graph database can contain poor or irrelevant assertions. A conventional schema can carry precise semantics, while a resource called an ontology may provide little more than labels.

Gruber's portability account and the TOVE methodology make explicit commitments and question-driven scope central to ontology design. Their contribution is representational and methodological; neither supplies an organisational-intelligence outcome estimate [RI06-R01; RI06-F01]. RI-06 therefore begins with the question the organisation needs to answer and the evidence required, rather than with a target graph size or a complete enterprise model.

## 4. What the evidence supports

### 4.1 Technical precision has a specific scope

Official specifications distinguish several functions. ORG offers a reusable structural vocabulary while leaving fuller accountability and empowerment modelling to extensions. OWL explains logical semantics, including the difference between missing and false information. SHACL defines checks against declared graph conditions. SKOS distinguishes mapping commitments, and PROV-O represents provenance [RI06-F03–F07]. These are technical resources, not evaluations of OIBOK or organisational performance.

The PROV implementation report adds reported implementation and exchange evidence. It supports a bounded claim about implementability and tested features; it does not turn a standards label into assurance that a current organisational workflow preserves every important meaning [RI06-F08].

**OIBOK interpretation:** Keep representational coverage, logical consistency, record conformance and semantic exchange as separate checks. A suitable technical check can reject certain errors, but its success does not independently verify the world described. This interpretation is a boundary on inference, not a claim that standards are unhelpful.

### 4.2 Enterprise experience includes partial use and trade-offs

The Enterprise Ontology report records useful terminology and modelling experience alongside incomplete translation, limited reuse in a bid demonstrator and mixed reactions to process-feedback requirements. Some reported improvements required additional effort or produced less feedback. This retrospective project account does not isolate an organisation-level causal effect [RI06-F02].

**OIBOK interpretation:** Adoption must be assessed as used, including which elements people ignore, adapt or find too costly. Theoretical elegance and intended architecture cannot substitute for evidence about the actual intervention. A useful local vocabulary may justify retention even when a more abstract model adds little.

### 4.3 Industrial semantic access is a complete work arrangement

The Statoil, Siemens and OptiqueVQS reports demonstrate engineering and user-facing access over heterogeneous data. They combine ontologies with mappings, query processing, visual interfaces, training and specialist work. Small industrial user sessions and query demonstrations support bounded feasibility and usability claims. The reports also identify terminology mismatches, tuning and expressiveness constraints [RI06-E01–E03]. Their overlapping programme and pilot evidence should not be counted as three independent organisational replications.

**OIBOK interpretation:** Compare the complete arrangement when deciding whether to adopt it. If the research question concerns the ontology's incremental contribution, the comparison must address data quality, interface, support and other concurrent changes. Faster access is potentially valuable, but a separate observation is needed to establish a better decision, accepted outcome or sustained organisational capability.

### 4.4 Shared meaning also depends on practice and interests

Carlile's single-site ethnography examines knowledge across four functions in product development. Its boundary-object account shows why a representation can help people work through differences in one setting and obstruct them in another. This is adjacent organisational evidence, not a trial of formal ontologies [RI06-R02].

**OIBOK interpretation:** A representation should preserve consequential differences and give affected people a way to challenge them. Agreement on labels can coexist with incompatible incentives or disputed authority. Some breakdowns require negotiation, changed responsibility or practical learning; a richer schema alone will not resolve them. The effectiveness of an ontology-assisted approach to those problems remains an empirical question.

### 4.5 Competency questions require their own interpretation

The inspected competency-question analysis contains questions that could not be formalised because of missing vocabulary or ambiguous wording, and shows that formal queries depend on modelling choices. CliSO distinguishes query tests on its operational graph from tests that need constructed example data [RI06-E04; RI06-E08]. These are valuable technical evaluation practices with explicit boundaries.

**OIBOK interpretation:** A list of questions is an initial requirement set, not automatic proof of coverage. State the expected answer, applicable evidence, time and scope, and which cases the model cannot answer. A successful test on an illustrative record demonstrates that example, not observed organisational use. Preserve that distinction when moving from a research artefact to a work system.

### 4.6 Additional structure can fail to add useful performance

Pulici and colleagues compare ontology names with the full ontology in a small manufacturing-log task. The prespecified overall superiority claims did not pass, while individual and later exploratory contrasts varied. Syntax, definitions and output constraints matter to the interpretation [RI06-E07]. The preprint's small, particular dataset and experimental conditions prohibit a general conclusion that ontologies are useless; failure to establish superiority is also not proof of equivalence.

**OIBOK interpretation:** Require a credible simpler comparator. If names, definitions or cleaner records explain the gain, the organisational decision may favour those components. Tests should be able to support simplification or rejection, not just increasingly elaborate representations.

### 4.7 AI assistance changes construction, not the evidence requirement

The inspected LLM-generation and OntoChat reports examine draft generation or conversational elicitation in bounded settings. Requirement coverage, structural quality, expert judgement and user response do not coincide. Their tests retain modelling errors, evaluation limits and version dependence [RI06-E05; RI06-E06].

**OIBOK interpretation:** Treat generated terms, relationships and questions as reviewable candidates. Preserve their source and model versions and test their domain fit. An LLM's assertion that a requirement is covered is not formal verification. No net organisational saving or unattended ontology maintenance capability is inferred from these studies.

## 5. A candidate mechanism for OIBOK

RI-06 proposes that a representation may help when it makes a consequential distinction available at the point where work depends on it. The intervention could reduce repeated interpretation, expose missing evidence or allow a receiving party to interpret a handoff. Those intermediate changes could support better decisions or coordination, subject to authority, resources and actual use. Each link needs evidence and can fail.

For example, distinguishing a submitted output from recipient acceptance may prevent a team from closing work prematurely. But the observed improvement could come from a better handoff rule, training or a new review step rather than from ontology technology. The representation is one candidate component in that arrangement. RI-06 does not assume it deserves the causal credit.

Relevant OIBOK capabilities include Know and Choose, with links to Mobilise and Learn. Contextualise helps specify purpose, time, authority and situation. This is an interpretive mapping, not a demonstrated factor structure or an additional seventh capability. A graph of OIBOK terms would represent the framework; it would not validate it.

## 6. Six different evaluation questions

| Claim | Appropriate question | What remains outside the result |
| --- | --- | --- |
| Representation coverage | Can the relevant concepts and distinctions be expressed for the selected work questions? | Unasked questions, omitted perspectives and correctness of source evidence. |
| Logical consistency | Are the selected axioms consistent under the declared semantics and imports? | Required record presence, truth, freshness and authority. |
| Record conformance | Do the supplied records satisfy the declared schema or shape requirements? | Whether those requirements are adequate and the claims are accurate. |
| Meaning preserved in exchange | Does a named consumer interpret a producer's records as intended? | Other consumers, changed profiles and downstream organisational benefit. |
| Task or workflow utility | Does use improve a meaningful task or workflow against a credible alternative, including effort and adverse effects? | Durable capability, generalisation and an ontology-only causal effect unless isolated. |
| Durable capability or outcomes | Do useful effects persist across later work and appropriate boundaries under a credible design? | General OIBOK validity or universal effects beyond the studied context. |

This is a proposed evidence framework, not a maturity hierarchy. A project may need only some checks, depending on its purpose and implementation. It should nevertheless state which claims it is making and avoid allowing a result in one column to answer a different question.

## 7. Candidate specification and practical implications

The [representation specification](/research/ri-06/representation-specification/) proposes a small, question-led profile. It separates a person from a role or post, a claim from its evidence, a decision from its later outcome, and technical completion from authority and acceptance. It records mapping scope, provenance, valid and recorded time, disagreement and change. These are design proposals informed by the source set and existing OIBOK work.

The optional record is a way to organise evidence already held in case, decision or evaluation systems. Its sixteen groups are not sixteen required measures. Blank values mean unspecified, not zero or failure. The competency worksheet is blank, and ten illustrative scenarios specify expected behaviour without recording executed tests. No example is presented as an actual organisational observation.

For a small organisation, a proportionate first intervention might be one shared table with clear definitions, stable case identifiers and a named owner. More formal logic becomes relevant only where the work requires it. RI-06 does not recommend a particular vendor, graph platform or universal architecture.

## 8. Counterexamples, rival explanations and adverse effects

The proposed mechanism should be challenged by cases where people agree on terms yet cannot act because resources or authority are absent; where a flexible informal practice outperforms a rigid formal model; where mapping and maintenance cost exceed the retrieval benefit; or where a supposedly common vocabulary suppresses a relevant specialist perspective.

Evaluation should examine at least five alternatives to an ontology explanation: improved source quality, changed workflow rules, better user interfaces, additional training or support, and a different case mix. Where an AI system is present, model, prompt, output constraints and review arrangements are additional candidates. A bundled intervention can still be worth adopting, but the claimed explanation should match the design.

Potential adverse effects include false confidence in conforming records, stale permissions, automatic identity merges, invisible information loss, over-standardisation, additional specialist dependence and extra work for downstream recipients. These are failure modes to test, not a claim that every ontology implementation produces them. The relevant incidence and consequences need actual observation.

## 9. Research pathway and falsifiable propositions

The [study and integration plan](/research/ri-06/study-design/) proposes independent domain/methods review, intended-user pretesting, technical feasibility, held-out task comparisons and prospective workflow evaluation. The candidate hypotheses concern reduced consequential interpretation error, preservation of meaning across exchange, total effort, response to changed rules and later organisational use. They are local RI-06 hypotheses, not replacements for permanent OIBOK proposition IDs.

The design must permit an outcome in which a simpler alternative performs as well for the intended decision, the richer representation introduces more burden, or its benefit is explained by a different component. Equivalence and non-inferiority require a suitable design and justified margins; they cannot be inferred from a failed superiority test. Strong organisation-level attribution needs chronology, meaningful independent criteria and a defensible comparison.

## 10. Accepted working integration

RI-06 adds dated working material to Chapter 2 (0.4), Chapter 3 (0.6) and Chapter 10 (0.9). A working glossary (0.3) adds supporting technical vocabulary while preserving the research glossary. PROP and TRACE 0.7, OPEN 0.8 and DIAG 0.6 add qualifications and links to the candidate recording aid. Guide, Companion and Silvergum 0.7.11 carry a proportionate practical update and preservation edition.

The [publication record](/research/ri-06/publication-record/) identifies exact changes and verification. Original proposition wording, evidence grades and identifiers remain preserved; all empirical open questions remain open. Research release 1.0, Practical Toolkit 0.1 and the visual model 0.2 retain their existing status. Publishing this review completes the editorial initiative, not its future field programme.

## 11. Conclusion and continuing limits

Organisational ontologies are best treated here as selective, maintainable representations whose contribution must be tested in the work they support. The appraised literature supplies methods, standards, technical demonstrations and bounded organisational observations. It also supplies reasons to expect incomplete coverage, conceptual mismatch and cost.

RI-06 makes the proposed contribution more inspectable: define the work question, specify the relevant meaning and evidence, compare a simpler alternative and test the organisational consequence separately. Whether that approach improves sustained organisational intelligence, for whom and at what cost, remains open to independent review and empirical investigation.

## References and audit resources

Full bibliographic details, inspected versions and section locations for RI06-F01–F08, RI06-E01–E08 and RI06-R01–R02 are in the [source appraisals](/research/ri-06/sources/). The [claim ledger](/downloads/research/ri06/OIBOK-RI06-Claim-Ledger-v0.1-2026-12-28.csv), [executed audit](/research/ri-06/audit/), [protocol](/research/ri-06/protocol/) and [complete package](/downloads/research/ri06/OIBOK-RI06-Review-Package-v0.1-2026-12-28.zip) make the evidence trail available.

Original OIBOK text is licensed under CC BY-SA 4.0, subject to the [licensing policy](/licensing/). Third-party sources retain their own rights. The package contains citations and original appraisals, not copies of third-party full texts.

### Bibliography of inspected records

- **RI06-F01**. Michael Grüninger; Mark S. Fox (1995). [Methodology for the Design and Evaluation of Ontologies](https://eil.mie.utoronto.ca/wp-content/uploads/enterprise-modelling/papers/gruninger-ijcai95.pdf). Workshop on Basic Ontological Issues in Knowledge Sharing, IJCAI-95, Montreal.
- **RI06-F02**. Mike Uschold; Martin King; Stuart Moralee; Yannis Zorgios (1998). [The Enterprise Ontology](https://maxapress.com/data/article/ker/preview/pdf/S0269888998001088.pdf). The Knowledge Engineering Review, 13(1), 31–89. DOI: 10.1017/S0269888998001088.
- **RI06-F03**. World Wide Web Consortium (2014). [The Organization Ontology](https://www.w3.org/TR/2014/REC-vocab-org-20140116/). W3C Recommendation, 16 January 2014.
- **RI06-F04**. Alistair Miles (editor); Sean Bechhofer (editor) (2009). [SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/). W3C Recommendation, 18 August 2009.
- **RI06-F05**. Pascal Hitzler (editor); Markus Krötzsch (editor); Bijan Parsia (editor); Peter F. Patel-Schneider (editor); Sebastian Rudolph (editor) (2012). [OWL 2 Web Ontology Language Primer (Second Edition)](https://www.w3.org/TR/owl2-primer/). W3C Recommendation, 11 December 2012; informative primer.
- **RI06-F06**. Timothy Lebo (editor); Satya Sahoo (editor); Deborah McGuinness (editor) (2013). [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/). W3C Recommendation, 30 April 2013.
- **RI06-F07**. World Wide Web Consortium (2017). [Shapes Constraint Language (SHACL)](https://www.w3.org/TR/2017/REC-shacl-20170720/). W3C Recommendation, 20 July 2017.
- **RI06-F08**. Trung Dong Huynh (editor); Paul Groth (editor); Stephan Zednik (editor) (2013). [PROV Implementation Report](https://www.w3.org/TR/2013/NOTE-prov-implementations-20130430/). W3C Working Group Note, 30 April 2013.
- **RI06-E01**. Evgeny Kharlamov; Dag Hovland; Martin G. Skjæveland; Dimitris Bilidas; Ernesto Jiménez-Ruiz; Guohui Xiao; Ahmet Soylu; Davide Lanti; Martin Rezk; Dmitriy Zheleznyakov; Martin Giese; Hallstein Lie; Yannis Ioannidis; Yannis Kotidis; Manolis Koubarakis; Arild Waaler (2017). [Ontology Based Data Access in Statoil](https://pages.cs.aueb.gr/users/kotidis/Publications/JWS-statoil.pdf). Journal of Web Semantics 44, 3–36. DOI: 10.1016/j.websem.2017.05.005.
- **RI06-E02**. Evgeny Kharlamov; Theofilos Mailis; Gulnar Mehdi; Christian Neuenstadt; Özgür Özçep; Mikhail Roshchin; Nina Solomakhina; Ahmet Soylu; Christoforos Svingos; Sebastian Brandt; Martin Giese; Yannis Ioannidis; Steffen Lamparter; Ralf Möller; Yannis Kotidis; Arild Waaler (2017). [Semantic access to streaming and static data at Siemens](https://pages.cs.aueb.gr/users/kotidis/Publications/JWS-siemens.pdf). Journal of Web Semantics 44. DOI: 10.1016/j.websem.2017.02.001.
- **RI06-E03**. Ahmet Soylu; Evgeny Kharlamov; Dmitriy Zheleznyakov; Ernesto Jiménez-Ruiz; Martin Giese; Martin G. Skjæveland; Dag Hovland; Rudolf Schlatte; Sebastian Brandt; Hallstein Lie; Ian Horrocks (2018). [OptiqueVQS: A visual query system over ontologies for industry](https://www.semantic-web-journal.net/system/files/swj1568.pdf). Semantic Web 9(5), 627–660; final-publication metadata checked separately. DOI: 10.3233/SW-180293.
- **RI06-E04**. Dawid Wiśniewski; Jedrzej Potoniec; Agnieszka Ławrynowicz; C. Maria Keet (2018). [Competency Questions and SPARQL-OWL Queries Dataset and Analysis](https://arxiv.org/pdf/1811.09529). arXiv:1811.09529v1, 23 November 2018; related final article: Analysis of Ontology Competency Questions and their formalizations in SPARQL-OWL, Journal of Web Semantics 59 (2019), 100534. DOI: 10.48550/arXiv.1811.09529.
- **RI06-E05**. Anna Sofia Lippolis; Mohammad Javad Saeedizade; Robin Keskisärkkä; Sara Zuppiroli; Miguel Ceriani; Aldo Gangemi; Eva Blomqvist; Andrea Giovanni Nuzzolese (2025). [Ontology Generation using Large Language Models](https://arxiv.org/html/2503.05388v1). arXiv:2503.05388v1, 7 March 2025. DOI: 10.48550/arXiv.2503.05388.
- **RI06-E06**. Bohui Zhang; Valentina Anita Carriero; Katrin Schreiberhuber; Stefani Tsaneva; Lucía Sánchez González; Jongmo Kim; Jacopo de Berardinis (2024). [OntoChat: a Framework for Conversational Ontology Engineering using Language Models](https://arxiv.org/html/2403.05921v1). arXiv:2403.05921v1, 9 March 2024; later ESWC satellite proceedings publication appeared in 2025. DOI: 10.48550/arXiv.2403.05921.
- **RI06-E07**. Martino M. L. Pulici; Diego Rincon-Yanez; Wilma J. Schmidt; Cuong Xuan Chu; Evgeny Kharlamov; Volker Tresp (2026). [Form, Definitions, Structure: What an Ontology Adds for Small Language Models on Manufacturing Logs](https://arxiv.org/html/2612.34915v1). arXiv:2612.34915v1, 21 December 2026. DOI: 10.48550/arXiv.2612.34915.
- **RI06-E08**. Miguel Ceriani; Andrea Giovanni Nuzzolese; Vito Trianni (2026). [CliSO: An Ontology for Climate Services, from Climate Data to Hazards, Impacts and Risk](https://arxiv.org/html/2612.34453v1). arXiv:2612.34453v1, 21 December 2026. DOI: 10.48550/arXiv.2612.34453.
- **RI06-R01**. Thomas R. Gruber (1993). [A Translation Approach to Portable Ontology Specifications](https://tomgruber.org/writing/ontolingua-kaj-1993.pdf). Knowledge Acquisition 5(2), 199-220. DOI: 10.1006/knac.1993.1008.
- **RI06-R02**. Paul R. Carlile (2002). [A Pragmatic View of Knowledge and Boundaries: Boundary Objects in New Product Development](https://people.bu.edu/carlile/docs/Pragmatic%20View%20of%20Knowledge%20(Carlile).pdf). Organization Science 13(4), 442-455. DOI: 10.1287/orsc.13.4.442.2953.
