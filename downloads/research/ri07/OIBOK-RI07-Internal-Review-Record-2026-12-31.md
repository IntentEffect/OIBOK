# RI-07 internal AI critique and correction record

**Date:** 31 December 2026, Australia/Sydney  
**Scope:** Working research package, version 0.1  
**Review status:** Internal AI critique. The reviewing assistant contributed to the AI evidence stream, candidate specification, study plan and blank template. This is not independent human review, academic peer review, replication or field validation.

## 1. Review judgement

The package is suitable to continue through editorial preparation after the two claim-ledger corrections below and the final cross-reference check. Its central position is appropriately bounded: established research supplies reasons to examine interpretation and coordinated action, while the proposed OIBOK review remains an optional design requiring evaluation. The manuscript does not claim an intervention effect, a validated measure, a new capability or evidence for the distinctiveness of the complete OIBOK architecture.

The two necessary corrections concern evidence dependence and comparison design. Neither requires changing the substantive synthesis. The blank template also needed more explicit timing and authorship prompts to implement the specification's distinction between an initial account and a later reconstruction. Those template changes have been made in the source drafts and are recorded below.

This judgement permits editorial progression only. Independent domain review, intended-user pretesting, prospective study design and empirical evaluation remain future work. Making the package available does not complete those stages.

## 2. Materials and checks

The review inspected these candidate documents:

- `OIBOK-RI07-Critical-Review-v0.1-2026-12-31.md`
- `OIBOK-RI07-Research-Protocol-v0.1-2026-12-31.md`
- `OIBOK-RI07-Sensemaking-Review-Specification-v0.1-2026-12-31.md`
- `OIBOK-RI07-Study-and-Integration-Plan-v0.1-2026-12-31.md`
- `OIBOK-RI07-Sensemaking-Review-Template-v0.1-2026-12-31.md` and its blank CSV
- `OIBOK-RI07-Claim-Ledger-v0.1-2026-12-31.json` and CSV
- `OIBOK-RI07-Source-Appraisals-v0.1-2026-12-31.json` and CSV

The foundational, collective and AI evidence memos and source records informed the review. Particular attention went to the collective stream's distinctions between compatibility, similarity, accuracy and performance, and to the AI stream's null results, source versions and sample boundaries. Existing source inspection records were used; no additional literature search was conducted for this critique.

The checks addressed causal language, transfer between levels and tasks, source access, version and numerical statements, evidence dependence, reference resolution, consistency between the specification and study, and whether the blank record could preserve the observations those documents require. They did not reproduce primary analyses, independently reappraise every full article, verify eventual site routing or inspect the final rendered publication package.

## 3. Necessary corrections to the claim ledger

Apply these replacements to both the JSON and CSV representations. The reviewing assistant has not edited the ledger files.

### Correction 1: specify which studies overlap

**Files:** `OIBOK-RI07-Claim-Ledger-v0.1-2026-12-31.json` and `.csv`  
**Record:** `RI07-CL10`  
**Field:** `evidence_role`

**Old text:**

```text
Field experiment and overlapping research synthesis
```

**Replacement:**

```text
Field experiment and earlier research synthesis; A06 overlaps A02/A03, not A04
```

The claim cites A04 and A06. The original wording could imply that the synthesis includes the cited field experiment. A06's source window ends in June 2023; A04 is the later Cybernetic Teammate study. A06 overlaps other included records, including A02 and A03. The manuscript already explains this correctly. The ledger should preserve the same relationship rather than leave it implicit. Normalise the embedded source IDs with the rest of the package.

### Correction 2: distinguish allotted resources from measured effort

**Files:** `OIBOK-RI07-Claim-Ledger-v0.1-2026-12-31.json` and `.csv`  
**Record:** `RI07-CL14`  
**Field:** `claim`

**Old text:**

```text
Any incremental OIBOK benefit requires an active comparison with matched evidence access, effort and independent criteria.
```

**Replacement:**

```text
A test of the review aid's incremental benefit should use a credible active comparator with comparable evidence access, time allowance and support, independent criteria, and separate measurement of actual effort.
```

Matching actual effort could remove an important cost from the comparison or obscure whether extra investigation produced an apparent gain. The study plan correctly proposes comparable allotted time and support while recording actual effort as an outcome. The replacement also confines the methodological recommendation to the proposed aid and avoids making one study design a universal prerequisite for every possible incremental claim.

## 4. Template defects corrected in the source drafts

The specification asks who supplied an interpretation, when it was supplied and what was available at the time. The original blank template made source version and decision-time availability visible, but left event time, recording time, interpretation authorship and the actual decision timestamp too implicit. This is a practical traceability defect: a later account could be mistaken for the initial account even when users completed the form faithfully.

The following changes have been made to `OIBOK-RI07-Sensemaking-Review-Template-v0.1-2026-12-31.md`:

| Location | Earlier prompt | Revised prompt or addition |
| --- | --- | --- |
| Work and scope | No explicit horizon field | Added `Follow-up horizon` |
| Evidence table | `Source and version` | `Source/version; event and recording times` |
| Evidence table | `Current interpretation and qualifications` | `Interpretation; author/time; qualifications` |
| Evidence instructions | Timing was implicit | Added a direction to distinguish event and recording time, mark unknowns, preserve initial interpretations and link earlier records |
| Decision record | Timestamp implicit in basis and review date | Added `Decision / action timestamp` |
| AI contribution | Contribution, model, prompt and source scope | Added run time and material edits |

The CSV remains a header-only optional claim log. Seven fields were added: `source_event_time`, `account_author`, `interpretation_recorded_at`, `follow_up_horizon`, `ai_run_time`, `ai_material_edits` and `prior_record_reference`. It now contains 43 unique column names and zero observations. These are optional recording locations, not requirements to complete every column or new indicators of performance.

No changes were made to the specification or study plan during this critique. The final package should use the revised template sources. The rendered template still needs the normal publication check for table width, legibility and space to enter information.

## 5. Findings that passed this internal check

### Source and numerical traceability

The aggregate register contains 34 unique source identifiers. Its access labels total 27 records with selected full-text sections inspected and seven limited to abstracts or previews. These figures agree with the manuscript and protocol. They are document-access counts, not independent-study counts or a completeness estimate.

The ledger contains 14 unique claim identifiers. Every cited source identifier resolves to the aggregate register, and every source is used by at least one ledger claim. This confirms the internal linkage, not the adequacy of any claim. At inspection, the CSV and JSON representations of both the source register and claim ledger agreed exactly after the documented list-to-text serialisation.

The AI records preserve material numerical and version qualifications:

- A04 identifies the journal publication online on 12 June 2026. Its earlier working paper is the same study family. The record distinguishes 791 workshop completers, 776 complete post-task cases and the exclusion of 35 non-randomly assigned participants from analyses. It does not present all 791 as the analysed randomised sample.
- A06 identifies its earlier source window and author-manuscript version. Its averages do not become universal claims about human-AI collaboration.
- A09 remains abstract-limited. Preference and convergence are not treated as factual correctness or justified organisational action.
- A10 retains its reported 213/223 discrepancy and reused controls. It does not manufacture an independent total or turn null attitude findings into a demonstrated polarisation effect.

### Claims and source scope

The manuscript distinguishes conceptual explanation, observational association, task experiments and proposed OIBOK practice. The current AI findings retain their task names and comparators. Knowledge-worker self-report does not become observed causal skill loss; reduced acceptance of incorrect advice does not become a demonstrated overall performance gain; creative diversity and deliberative convergence do not become direct measures of organisational sensemaking.

The manuscript and specification distinguish compatible work understandings from uniform belief, adequacy from confidence and agreement, authority from understanding, and recorded process from later outcomes. Records remain partial observations of situated practice. Historical and ethnographic material supplies bounded explanations, without an invented intervention estimate.

### Study coherence

The study plan supplies a credible active comparator, comparable evidence access and support, baseline case information, eligible-episode tracking, nested units, conditional clustering and contamination considerations. It separates assigned access from actual use and preserves the assigned comparison in a randomised study. It does not invent a sample size, power result or universal success threshold.

Reference judgements are specified before outcomes where feasible; decision-time evidence is separated from later evidence; initial assessor ratings and disagreement remain visible. The plan recognises that some normative differences do not permit an objective accuracy label. Missing, unresolved and deferred episodes are retained, and process observations remain distinct from consequential outcomes and burden.

The plan also separates practical usefulness, incremental explanation, causal mechanism, persistence and organisation-wide capability. A non-significant superiority test does not become equivalence. Its proposal for later preregistration is consistent with the review protocol's explicit retrospective timing.

## 6. Optional improvements

These would improve precision without changing the present research status.

1. In the manuscript's candidate-comparison table, replace `time-matched existing debrief or decision record` with `existing debrief or decision record with the same allotted time and comparable support`. The study plan already supplies this distinction; repeating it would prevent ambiguity when the table is read alone.
2. Add direct claim-ledger links beside the specification's design status and the study plan's incremental-contribution question. RI07-CL13 and RI07-CL14 are the relevant entry points. Such links improve navigation; they do not turn a design choice into a validated intervention.
3. When creating a specific study protocol, document how the common measurement record will avoid delivering the experimental prompts to the comparator. Equal evidence collection can itself change interpretation. Record unavoidable contamination and limit the resulting claim.
4. Before routine use, test whether the five-column evidence table remains usable with actual case references. If users repeatedly omit timing or authorship because of layout, use a linked evidence log rather than expanding the form indefinitely.

## 7. Practical gates and remaining risks

| Decision point | Evidence needed to proceed | Reason to amend, narrow or stop |
| --- | --- | --- |
| Editorial release of this package | The two ledger replacements are applied consistently; short IDs are normalised; revised blank files are included; final links and renderings are checked | An unresolved citation, version discrepancy or package statement suggesting that a proposed study has been completed |
| Intended-user pretesting | Users can distinguish initial and later accounts, locate the relevant evidence and identify the action affected | Fields duplicate existing work, timing cannot be reconstructed, or participants interpret completion as a score |
| Comparative study | A consequential question, credible comparator, defensible reference and observation horizon are specified before outcome assessment | The proposed error criterion is only an assessor preference, the comparator receives unequal support, or actual effort disappears from the comparison |
| Live workflow evaluation | Existing authority permits the work; burden and recipient consequences can be observed; consequential concerns can be raised | Delay, exclusion, suppressed challenge, unsupported AI claims or transferred work cannot be bounded or corrected |
| Broader OIBOK claim | Later episodes and relevant changes support persistence, and credible rival explanations have been examined | Benefits vanish with ordinary support, fail to transfer, or are adequately explained by a simpler established practice |

These gates intentionally have no universal numerical cut-off. The intended work, its consequences and the precision required should determine specific decision rules. Access limits and purposive selection remain after the editorial corrections. Independent human scrutiny and empirical observations are still needed before stronger claims are warranted.

## 8. Targeted follow-up: integrated working editions

**Follow-up date:** 31 December 2026, Australia/Sydney  
**Decision:** Accept the inspected integration for continued publication preparation. The two required ledger corrections in section 3 are now present in both JSON and CSV. No additional essential correction was identified in this targeted review. Final routing, rendering and package checks remain separate publication tasks.

The follow-up inspected `build_ri07_register_update.py`, the integration build and nine-entry editorial amendment records, Chapter 1 v0.4, Chapter 2 v0.5, Chapter 5 v0.4, Chapter 10 v0.10, PROP v0.8, TRACE v0.8, OPEN v0.9, DIAG v0.7 and the corrected aggregate claim ledger. This remains internal AI critique with the same independence limits described above.

### Preservation and implementation results

Programmatic comparisons examined every original row field in the new JSON registers, and every original cell in their twelve CSV exports. They found no changed original row value or row-count difference.

| Register | Rows checked across its component inventories | Result |
| --- | ---: | --- |
| TRACE v0.8 against v0.7 | 366 | Original values preserved; twelve proposition qualifications added |
| OPEN v0.9 against v0.8 | 201 | Original values preserved; ten research dispositions added |
| DIAG v0.7 against v0.6 | 992 | Original values preserved; optional guidance added to the 253 existing indicators |

These totals count rows across inventories with different purposes. They are preservation checks, not counts of independent constructs, studies or validated measures. The DIAG inventory remains 437 failure modes, 205 quality dimensions, 97 indicator groups and 253 semantic indicators.

All four complete chapter proposition sections are unchanged. Identifier-bearing tables in the four new research-register documents also retain their original rows. The eight earlier chapter/register Markdown files, three prior complete-register JSON files and twelve prior CSV files were compared with the pinned baseline commit; all 23 historical files remain unchanged.

Each of the nine accepted editorial replacements occurs exactly once in its intended new chapter. Each original passage occurs exactly once in the corresponding preserved baseline. The chapter differences were inspected and are consistent with the documented additions, accepted qualifications, edition metadata and historical entries.

The twelve proposition annotations and ten open-question dispositions resolve to existing RI-07 claim IDs. Their listed source records equal the source unions of the referenced claims. No unresolved identifier or extra source was found. The corrected aggregate claim JSON and CSV agree. Declared versions match the new filenames and the integration build record.

### Substantive acceptance and limits

The integrated additions preserve the review's substantive boundaries. Chapter 10's comparator amendments remove the implication that established sensemaking and knowing-organisation research omit action or integration. The proposed OIBOK contribution remains conditional on useful additional explanation or practical value. The other additions distinguish recursive interpretation from a fixed sequence, compatibility from consensus, and factual adequacy from acceptance. The AI passages retain task and persistence limits.

The build adds qualifications rather than observations, revised evidence grades or empirical closure. DIAG's role guidance is explicitly optional and does not reassess an indicator or an organisation. The study remains proposed; independent human scrutiny and field evidence remain outstanding. No material contradiction with the manuscript, specification or study plan was found in the inspected changes.

The build script was read and its resulting files were checked without executing it again or editing the root integration. This follow-up does not certify final site routes, rendered documents or later changes to the package. Those checks should use the final integrated files.

## 9. Final publication metadata consistency

The generated agent catalogue initially retained Agent guide 0.1 while the registered current source was Agent guide 0.2. The catalogue metadata now declares 0.2 dated 31 December 2026. The reading index labels the RI-02/RI-03 edition list as historical and separately identifies current RI-07 editions. This changes current discovery metadata; it leaves archived source guides and historical research files unchanged. The subsequent full local build and site check passed, including 380 HTML pages, 80,360 internal links and anchors, and 173 agent source records. The final integrity and package manifests incorporate this correction. Deployment identity and live download checks are recorded separately in the publication receipt.
