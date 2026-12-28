# RI-03: Evidence-search and execution plan

**Historical protocol 0.1.** This is the protocol fixed before the completed RI-03 review. The [execution amendments](/downloads/research/ri03/OIBOK-RI03-Amendment-Log-v0.1-2026-12-28.json) record the actual single-engine search and bounded citation procedure. Read the [completed review](/research/ri03-review/) for results and executed counts. Original preparation-stage wording is retained below.

**Version:** 0.1  
**Date:** 28 December 2026, Australia/Sydney  
**Companion:** OIBOK-RI03-Research-Protocol-v0.1-2026-12-28.md  
**Execution state:** All queries below are planned. The formal main-review log contains zero executed search records. Preparatory reconnaissance is recorded separately.

## 1. Search design

The objective is a bounded, inspectable map of relevant original evidence, existing measures and competing explanations. Use direct OI terms alongside decision-process, information, authority, implementation and measurement terms. Requiring the literal phrase organisational intelligence in every query would miss the adjacent evidence and comparators this review is intended to examine.

The fixed core is **20 query strings across two available web search engines**, with no publisher-domain filter on the core discovery pass. Use explicit English/American spelling variants. An interface that cannot execute a query must be recorded as unavailable; do not record a substituted provider as the requested one.

Run queries individually where possible so returned sources have identifiable query provenance. When a tool batches queries and does not expose which query produced a result, retain the batch ID and member query IDs and record result provenance at batch level. Do not invent individual-query counts.

Screen up to **20 unique result URLs actually exposed by each query on each engine**, in the order exposed. If fewer are exposed, retain all of them. If ranks are not supplied, record exposed order and leave rank unknown; do not claim the first twenty ranked hits. For batches, the maximum is twenty times the number of member queries, without assigning results to individual queries. Log additional exposed results beyond the cap in a deferred-results queue when available. Duplicate results across query events remain visible until bibliographic deduplication.

The maximum core screening budget is therefore 800 query-result events before cross-query deduplication. This is a reproducible workload rule, not a power calculation or a claim of saturation. Search-engine result estimates are not screening denominators. The actual number of publications may be much smaller.

No lower date limit is applied. The substantive availability cutoff is 28 December 2026. English-language discovery predominates; record potentially relevant untranslated material and its unresolved status. The final report must state that web coverage is incomplete and changes over time. [Protocol M2]

## 2. Fixed core query matrix

The CSV companion repeats these strings exactly and records their stream, purpose and planned status. Boolean interpretation differs by provider; preserve the executed string, document any syntax alteration and retain the original. A change of concepts or limits requires an amendment.

### Direct construct and decision criteria

**Q01, direct OI and effectiveness:**
`("organizational intelligence" OR "organisational intelligence") ("decision effectiveness" OR "decision quality")`

**Q02, direct OI and empirical decision research:**
`("organizational intelligence" OR "organisational intelligence") "decision making" (empirical OR longitudinal OR experiment)`

**Q03, outcome measurement:**
`("decision effectiveness" OR "decision success") (organization OR organisation OR strategic) (measure OR measurement OR validity)`

**Q04, quality instruments:**
`"decision quality" (instrument OR scale OR assessment) (organizational OR organisational OR management)`

### Process, conditions and alternative explanations

**Q05, rationality and political processes:**
`("procedural rationality" OR "political behavior" OR "political behaviour") "decision effectiveness"`

**Q06, comprehensiveness and conditions:**
`"strategic decision" comprehensiveness (uncertainty OR unstable OR dynamism OR performance)`

**Q07, expertise and intuition:**
`("managerial decision" OR "strategic decision") (expertise OR intuition OR experience) (quality OR effectiveness)`

**Q08, speed and uncertainty:**
`("decision speed" OR "decision timeliness") (quality OR accuracy OR effectiveness) (organization OR organisation OR team)`

### Information, authority and execution

**Q09, distributed information:**
`("information sharing" OR "unshared information" OR "hidden profile") "group decision" (quality OR performance)`

**Q10, context and knowledge:**
`("transactive memory" OR "shared understanding" OR "information quality") "decision making" (team OR organization OR organisation)`

**Q11, authority and challenge:**
`("decision rights" OR delegation OR accountability OR dissent) "decision quality" (organization OR organisation OR team)`

**Q12, implementation:**
`"decision implementation" (effectiveness OR success OR failure OR participation)`

**Q13, consequences and recipient effects:**
`("organizational decision" OR "organisational decision") ("goal attainment" OR rework OR "unintended consequences" OR "stakeholder outcomes")`

### Revision, measurement threats and adverse evidence

**Q14, revision and learning:**
`("decision revision" OR "escalation of commitment" OR "learning from decisions") (organization OR organisation OR team)`

**Q15, hindsight and outcome bias:**
`("outcome bias" OR "hindsight bias") "decision evaluation"`

**Q16, criterion independence:**
`("decision quality" OR "decision effectiveness") ("criterion contamination" OR "common method" OR "outcome knowledge" OR "prospective assessment")`

**Q17, conflicting and null findings:**
`("strategic decision" OR "organizational intelligence" OR "organisational intelligence") (replication OR "null result" OR "negative relationship" OR "mixed findings")`

### Human-AI conditions and useful additional information

**Q18, comparative human-AI decisions:**
`("human AI" OR "human-AI") "decision making" (complementarity OR "team performance" OR "human alone")`

**Q19, reliance and intervention:**
`("AI assisted" OR "AI-assisted" OR automation) "decision making" ("appropriate reliance" OR "automation bias" OR override)`

**Q20, incremental and prospective evidence:**
`("decision quality" OR "decision effectiveness") ("incremental validity" OR "predictive validity" OR "out of sample" OR longitudinal)`

## 3. Known-item and citation searches

Before interpreting retrieval gaps, check whether the core search returns the ten substantive seeds listed in protocol section 15. Seeds absent from the core pass receive one exact-title search and, where needed, one DOI lookup. Enter all ten in the screening queue through a labelled seed route; their prior selection does not grant inclusion or favourable appraisal. Report seed retrieval as a search diagnostic, not recall of the unknown literature population.

For one prespecified citation-following generation, use **S01, S02, S03, S05, S06 and S10** as base articles. This set covers organisational effectiveness, adverse/contextual results, implementation, outcome evaluation, information pooling and an existing instrument. Examine each accessible reference list and the available citing-record list from a named citation provider. Record list coverage, pagination, date and any imposed provider limit. If a list is unavailable, use a labelled exact-title follow-up search and state that it is not a citation census.

Retain potentially relevant references and citing reports for ordinary eligibility assessment. Do not automatically expand a second citation generation. At **200 newly linked candidate records**, record a workload checkpoint and retain the unprocessed queue. Either complete the planned generation or adopt a dated, justified scope amendment that describes what remains. The checkpoint is not permission to select only supportive or easily accessible papers.

For each provisionally included substantive report, check the publisher's current record for corrections or retractions and perform one targeted title/DOI search with `correction OR retraction OR replication OR validation`. Keep notices linked to the report and sample lineage. Source versions and independent samples must remain distinguishable.

## 4. Conditional bibliographic databases

Scopus, Web of Science Core Collection, APA PsycINFO and ABI/INFORM are proposed coverage extensions, conditional on genuine database access. Record the platform/provider, searched collection, field codes, date, complete translated strategy, limits and export. They have **not been searched** in this initiation phase. A web search mentioning one of these names is not a database search.

Use these concept blocks as translation inputs:

- **OI:** organizational intelligence OR organisational intelligence.
- **Decision target:** decision quality OR decision effectiveness OR decision success OR decision performance OR decision implementation OR decision revision.
- **Organisational context:** organization OR organisation OR organisational OR organizational OR management OR strategic OR team.
- **Mechanisms:** procedural rationality OR comprehensiveness OR information sharing OR transactive memory OR decision rights OR delegation OR dissent OR coordination OR learning.
- **Measurement and design:** measurement OR instrument OR validity OR reliability OR longitudinal OR experiment OR causal OR prediction OR replication.

Prepare four families: OI AND decision target; decision target AND organisational context AND measurement/design; mechanisms AND decision target AND organisational context; and human-AI decision terms with relevant comparisons. Do not require every block in every query. Translate spelling, phrase, wildcard and proximity syntax to the actual platform and verify it before running. Database-native strategies are recorded when prepared and executed, rather than presenting untested syntax as operational.

If access remains unavailable, report each database as `not executed - access unavailable` and complete the bounded web strategy. Expanded database coverage can be a later version; no claim of exhaustive coverage follows from the web review.

## 5. Access and document retrieval

For potentially eligible records, attempt the original publisher and, when necessary, an author or institutional copy. Record the authoritative version and exact sections inspected. A URL named PDF can redirect to an unrelated page; validate the returned title and content before recording full-text access.

Classify access as full text inspected; specified sections inspected; abstract only; metadata only; inaccessible; or awaiting translation. Do not equate availability of a file with having appraised all of it. Keep publication metadata, reported findings and review judgements separate.

Restricted records may establish the existence and stated scope of a study. Detailed effect, instrument and validity judgements require the corresponding inspected methods and results. Retain the access barrier and its likely influence on coverage. No request to an author or organisation is implied by this plan; any later contact should use explicitly authorised communication.

## 6. Execution records and identifiers

The package contains blank CSVs for search execution, screening, study extraction and amendments, plus a blank criterion-specification JSON. They contain headers or empty fields only, not fictional study results.

| Record | Required information |
| --- | --- |
| Search event | Event and query/batch IDs; phase; actor; engine/platform; exact query; date/time/timezone; filters; counts actually exposed and retained; result order/rank availability; URLs; failures and queue location. |
| Screening decision | Record/report ID; linked events; title/DOI/year/version; stream; stage; original decision; reason; access; reviewer type; timestamp; revision and adjudication links. |
| Study extraction | Study/sample IDs; lineage; organisation/team/episode/person denominators; context; predictor and criterion; timing; shared data/content; design; comparators; estimates/uncertainty; appraisal; claims and inspected locations. |
| Criterion specification | Purpose, decision class, reference, affected parties, horizon, eligibility and denominator, data source, assessor, missingness, analytic role and independence audit. |
| Amendment | Version, old/new rule, reason, date, stage, evidence already seen, affected records and corrective action. |

Use one source record per distinct publication/report version and link copies and DOI aliases. Maintain counts of records, reports, studies, independent samples and units separately. Retain original and adjudicated decisions. Store local source extracts only to the extent authorised and necessary; public outputs should provide source locators and bounded summaries rather than full copyrighted papers or item banks.

## 7. Completion and stopping rules

The formal search phase is complete when all 20 core strings have an executed or explicitly unavailable record for each planned engine; known-item checks are disposed; the fixed citation generation is completed or transparently bounded by an amendment; and correction/version checks have been performed for provisionally included substantive reports.

The review phase is complete when every retained candidate has a screening disposition; accessible included sources have claim-appropriate extraction and appraisal; unresolved access and translation cases remain listed; sample overlap is assessed; and the synthesis reports its coverage limitations, alternatives and inconsistent results. Main-review counts must be generated from those records.

Pause substantive inference about a relationship when its predictor and criterion cannot be separated, its reference cannot be justified, or key methods are inaccessible. Continue other review work and report that relationship as unresolved. If a search family yields no eligible evidence, document the executed search and scope before describing the gap.

The next research outputs are a critical review, a candidate outcome specification and a proposed study design. The present package is the execution baseline for that work.
