# RI-01: proposed baseline amendments

**Status:** Review-ready drafting package; not an independent review, accepted change or released edition.  
**Prepared:** 28 December 2026, Australia/Sydney.  
**Baseline:** IntentEffect/OIBOK at commit `3463d479715d02083a9ba9b50c601e38df886287`. The baseline manifest records exact source files; released content has not been changed.

Evidence IDs below refer to the RI-01 appraisal registers. They are drafting traceability markers, not new global proposition numbers. Existing numbered footnotes are retained where indicated; new evidence references should be resolved against the accepted bibliography during integration.

## Owning files

Paths are relative to the baseline repository.

| Short name | Owning file |
|---|---|
| Chapter 10 | `content/knowledge/Project-OI-BOK-010-Integrated-and-Responsible-Organisational-Intelligence-v0.3.md` |
| Chapter 3 | `content/knowledge/Project-OI-BOK-003-Knowledge-and-Expertise-v0.3.md` |
| Chapter 7 | `content/knowledge/Project-OI-BOK-007-Outcomes-Feedback-and-Evaluation-v0.3.md` |
| Chapter 9 | `content/knowledge/Project-OI-BOK-009-Capability-Development-and-Adaptation-v0.3.md` |
| Guide | `content/guide/guide-draft-0.7.5.md` |
| Outcome record | `content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.1.md` |
| Open register | `content/research/Project-OI-BOK-OPEN-001-Consolidated-Research-Limitations-and-Open-Questions-Register-v0.2.md` |
| Proposition register | `content/research/Project-OI-BOK-PROP-001-Consolidated-Proposition-and-Evidence-Register-v0.2.md` |

## 1. Correct the adjacent-construct comparison

**Owner and location:** Chapter 10, §17.2 “Adjacent Constructs”.

**Existing coverage:** §17.1 already establishes the OI lineage, including Choo, Akgün and Kolbjørnsrud. §17.4 already qualifies novelty; §25 already requires comparative construct tests. However, the table defines “AI capability” solely as model or system performance, despite §21.1 warning against substituting model performance for organisational AI capability.

**Exact amendment:** Replace the current “AI capability” row with these four rows:

| Adjacent construct | Primary focus | Boundary from Project OI |
|---|---|---|
| Technical AI capability | Performance of a model or technical system on specified tasks under specified conditions | A technical result alone does not establish organisation-level integration or sustained outcomes. |
| Organisational AI capability | Organising and deploying tangible resources, human skills and intangible resources for AI-enabled activity | Includes coordination and organisational change capacity; overlaps materially with OI. Any additional explanatory value of OI requires comparative testing. |
| Organisational AI readiness | Conditions supporting an organisation's adoption and use of AI, including strategic alignment, resources, knowledge, culture and data | Readiness can be dynamic and reciprocal with adoption. OI should be compared with this organisational account, rather than treating readiness as a technical checklist. |
| Organisational AI orchestration capability | Proposed organisational capacity to align and govern AI-related resources, responsibilities and processes | A close emerging neighbour to OI and Connection Quality; distinctiveness and incremental predictive value remain empirical questions. |

Immediately after the “Organisational learning” row, insert:

| Absorptive capacity | Recognising, assimilating and applying relevant external knowledge, supported by prior knowledge and organisational interfaces | Substantial overlap with Know, Learn and Adapt; OI-specific explanations must be distinguished from this established capability account. |

Replace the current “Dynamic capabilities” row with:

| Dynamic capabilities | Sensing opportunities and threats, seizing opportunities and reconfiguring resources and capabilities | Overlaps with several OI capabilities and their connections. Project OI's broader integrative purpose does not by itself establish empirical distinctiveness. |

After the table, insert:

> These comparisons locate related constructs; they do not establish exclusive ownership of integration, governance, learning or adaptation. Organisational AI capability and readiness already include organisational resources and processes. The relevant research question is whether OI's proposed architecture and transition evidence add explanatory or practical value beyond suitable existing models.

**Why and evidence:** Corrects a demonstrable construct mischaracterisation. ORG01, ORG02 and ORG08 provide the relevant readiness, capability and orchestration accounts; FND08 and FND10 anchor established alternatives. Neither the survey associations in ORG02 nor interview-derived frameworks establish causal necessity.

**Downstream disposition:** Extend Chapter 10 §25.2 and OI-OPEN-IQ-001 with these explicit comparators. Preserve the six capabilities and Contextualise's connective status. No new capability or maturity score.

## 2. Separate responsible-use requirements from empirical necessity

**Owner and location:** Chapter 10, §16.2, §16.11 and OI-IP-011.

**Existing coverage:** §3.3, §13.8 and OI-IP-010 already distinguish instrumental capacity from responsible exercise. The unqualified “only where” wording in the AI sections can nevertheless be read as a tested necessary-condition claim.

**Exact replacement for the first paragraph of §16.2:**

> Project OI treats integration with the organisation's risk-management lifecycle as a design requirement for responsible AI use.[^28] This governance commitment is distinct from an empirical claim that every arrangement below is necessary for every AI-related performance gain. Their form and proportionality should reflect the task, consequences and organisational setting.

Retain the existing integration list. After it, insert:

> Research should test which arrangements support reliable outcomes, learning and recovery, under which conditions, and at what cost. Short-term performance gains can occur alongside weak governance; such gains do not establish responsible exercise or sustained organisational capability.

**Exact replacement for §16.11's block quotation:**

> **For responsible exercise of Organisational Intelligence in human–AI systems, outputs and actions should remain organisationally situated, attributable, authorised, contestable and evaluable, with proportionate connections to organisational memory, human capability and responsibility.**

After the quotation, insert:

> This is a normative design principle. Its operational mechanisms and consequences remain open to empirical evaluation; it is not a finding that each condition is universally necessary or sufficient for AI to improve a task.

**Exact replacement for OI-IP-011's quotation and Type line:**

> **Project OI hypothesises that AI makes a more reliable and sustained contribution to organisational response when its technical capability is integrated through context-appropriate arrangements for organisational identity, context, knowledge, authority, workflow, operational state, evidence, human capability, outcome evaluation, memory, continuity and exit. Which arrangements matter, in which settings, and what they add beyond established organisational capabilities require comparative testing.**

**Type:** Technology-sensitive integrative working proposition; empirical mechanism hypothesis distinguished from responsible-use commitments.

Keep its existing identifier, title and primary-basis link.

**Why and evidence:** FND02 and FND15 motivate configurations; EMP08 and EMP11 show why specific oversight arrangements need behavioural evaluation. These sources do not test universal governance prerequisites.

**Downstream disposition:** Record the OI-IP-011 wording and claim-type change in Chapter 10 and its version history. Add a cross-reference in the proposition register’s §9.5, “AI Propositions Need Expiry-Aware Evidence”, explaining that Chapter 10’s integrated proposition now separates its empirical hypothesis from responsible-use requirements. Preserve the 182 source propositions, their stable identifiers and exact source wording unless a separately accepted owning-chapter amendment changes them. Retain OI-IP-010 as the normative owner and the open status of IQ-001, IQ-014 and IQ-027.

## 3. Specify the performance comparator

**Owner and location:** Chapter 3, §17.5 “Human–AI Combination Is Not Automatically Superior”.

**Exact replacement for its two paragraphs:**

> Vaccaro, Almaatouq and Malone distinguish two comparisons. **Task-performance augmentation** compares the combined human–AI arrangement with unaided humans. **Task-performance synergy** requires improvement over both matched human-only and AI-only conditions on the same task-performance criterion. Their meta-analysis found average improvement over humans alone, but average underperformance against the better independent condition, with substantial variation across studies.[^16]
>
> Report the comparator whenever claiming a benefit. Improvement over unaided humans does not establish synergy. Where an AI-only condition is infeasible, inappropriate or unmeasured, report synergy as untested. A human review step does not by itself establish improvement over the strongest feasible alternative.
>
> These are task-performance comparisons. Chapter 9's **Capability Augmentation** retains its separate meaning: extending human or organisational capability while preserving meaningful internal understanding and control. Neither immediate task improvement nor synergy alone demonstrates that longer-term condition.

**Why and evidence:** EMP01 provides the comparator distinction. The creation subgroup's point estimate must not be reported as statistically established synergy.

**Downstream disposition:** Add the comparison qualification to KNW-E6 and relevant glossary cross-references. Do not replace Chapter 9 §3.81 or create a competing definition under the same term.

## 4. Add assignment, exposure and estimand to existing evaluation

### Chapter 7

**Location:** §11.6 “Implementation Evidence”, after the existing code block and before §11.7.

**Exact insertion:**

> Distinguish assignment or access from actual use. Preserve who was eligible, who was assigned or offered the intervention, who received access, and who used which components during the specified period. Record non-use, crossover, contamination and missing exposure data. Use an outcome-specific denominator where different measures cover different cases.
>
> State the effect being estimated. In a randomised study, an intention-to-treat estimate compares outcomes by original assignment, including non-users, and addresses the effect of offering the intervention under that implementation. A comparison restricted to users can be distorted by self-selection. A use-adjusted causal estimate requires an appropriate identification strategy and additional assumptions; it is not obtained simply by excluding non-users or dividing an effect by an adoption percentage. Where an instrumental-variable estimate targets people whose use was changed by assignment, state that population explicitly.
>
> Preserve both the assignment result and any additional use-adjusted result, with their populations, methods and limits. A trial of access answers a different question from a claim about universal or sustained use.

**Why and evidence:** EMP05 and EMP06 demonstrate material differences between access, uptake and outcome populations. Existing §§11–13 already address implementation and causal claims; this insertion makes their application precise.

### Guide Chapter 6

**Location:** “Define measures that represent the whole job”, after the paragraph beginning “Report the numbers eligible”.

**Exact insertion:**

> Keep offering the change separate from using it. Record who received access, who actually used it, when and for which work, including use in the comparison group. Where access was randomly allocated, keep the original groups together in the main comparison even if some people did not use the tool. Comparing enthusiastic users with non-users can mistake selection for benefit. Ask for suitable analytical support before claiming a causal effect of actual use. Show the population and count for each outcome.

### Outcome and Learning Record

**Location:** “Evaluation plan”, after “Comparison and other changes”.

**Exact insertion:**

#### Assignment access and use

> Record the eligible population, assignment or offer, access received, actual use definition and observation period. Include non-use, crossover, spillover and missing exposure. State whether the main question concerns offering the complete change or its actual use, and the planned comparison. Preserve assignment groups where random allocation is used.

[Enter response]

**Location:** “Outcomes explanations and decision”, after the results table.

**Exact insertion:**

#### Exposure and effect interpretation

> Report assigned, accessed and used counts separately for each comparison group. Give the analysed count for each outcome. Label assignment-based, descriptive user-only and use-adjusted estimates distinctly; state the assumptions and population of any adjusted causal estimate. Explain deviations from the original plan.

[Enter response]

**Downstream disposition:** Link this extension to existing Chapter 7 P5/P6 and IQ-014. Keep the existing record, case ID, persistence check and revision history; no parallel evaluation canvas or duplicate impact review.

## 5. Make the existing research programme testable against neighbours

**Owner and location:** Chapter 10, §25.2 after its list, and §25.4 after “This requires empirical testing.”

**Exact insertion at §25.2:**

> Comparative tests should include appropriately operationalised organisational AI capability, AI readiness, absorptive capacity, dynamic capabilities and coordination or orchestration, where relevant to the claim. Distinguish overlapping constructs before interpreting an additional statistical coefficient. Measure proposed OI practices separately from subsequent performance so that successful outcomes are not embedded in both predictor and criterion.

**Exact insertion at §25.4:**

> Three focused tests can operationalise the existing propositions:
>
> **Incremental value, under OI-IP-011:** Do independently measured integration practices predict subsequent AI-supported organisational outcomes beyond technical resources and relevant established organisational capabilities? With adequate measurement and precision, an increment smaller than the pre-specified useful bound, or equivalent predictive performance from a credible simpler model, would count against distinct explanatory value in the tested setting. An imprecise null would leave the question unresolved.
>
> **Transition mechanism, under OI-IP-009:** Does observed preservation of meaning, responsibility and feedback across a specified handoff explain subsequent outcomes beyond local expertise, coordination quality, workload and resource capacity? Distinguish a handoff failure from an adequately coordinated stage with insufficient capacity.
>
> **Persistence and dependence, under OI-IP-011:** When assisted performance improves, which changes persist in later work, transfer to another person, and remain usable under an appropriate fallback? Compare gains with changes in independent judgement, correction effort, learning and recovery.
>
> These are selected entry points into the existing research programme. RI-01’s six local candidate hypotheses supply detailed study specifications without creating another permanent proposition set. Reciprocal development elaborates §8; calibrated oversight elaborates responsible-use mechanisms; diversity and distribution elaborate learning, adaptation and affected-interest questions.
>
> These are proposed tests, not findings. Specify the unit, task, model and workflow, time order, comparators and failure criteria in advance. Treat integration practices as possible causes, consequences or joint developments with AI adoption until the design distinguishes those explanations. A causal model should guide adjustment; controlling indiscriminately for proposed mediators can remove the mechanism under investigation.

**Why and evidence:** ORG01/02/08 and FND08/10 establish serious alternatives. EMP01/04/05/14 distinguish different performance and learning claims. FND03/12 caution against treating illustrations as validation.

**Exact additional “After the first BOK release” sentences in the Open register:**

| Existing question | Append |
|---|---|
| OI-OPEN-IQ-001 | Compare OI with broad organisational AI capability, dynamic readiness and proposed organisational AI orchestration capability, alongside the established adjacent constructs. |
| OI-OPEN-IQ-004 | Test transition evidence against coordination quality, process quality and resource-capacity explanations at specified handoffs. |
| OI-OPEN-IQ-009 | Preserve separate baseline practice measures and later outcome measures; test for criterion contamination and reverse causation. |
| OI-OPEN-IQ-014 | Distinguish effects of assignment/access from effects of actual use, retaining exposure records and outcome-specific populations. |
| OI-OPEN-IQ-027 | Compare assisted performance with later transferable competence, correction effort and recovery under proportionate fallback conditions. |
| OI-OPEN-IQ-028 | Prioritise a bounded longitudinal comparison using the existing toolkit, explicit neighbouring constructs and pre-specified disconfirming evidence. |

**Disposition:** All six questions remain open. Cross-link RI-01 as evidence refinement and study specification; do not mark them empirically resolved or allocate new global hypothesis identifiers.

## 6. Bibliography and evidence-version maintenance

Add ORG01, ORG02 and ORG08 to Chapter 10's accepted references if these amendments are adopted; retain the complete citation and limitations from the register. Add EMP05 to Chapter 7's evaluation evidence with its current forthcoming status, DOI and inspected author-manuscript version. Do not infer a final issue year.

For any addition of Raisch and Fomina, use the 2025 issue citation, with January 2024 online publication recorded as version metadata. The older proof header is not a separate study. FND15 supplies the DOI and access record.

Preserve already correct baseline citations: Chapter 3 uses Brynjolfsson et al.'s final 2025 article and 15% result, and Dell'Acqua et al.'s 2026 journal citation. Do not label these as newly corrected errors. Keep Cybernetic Teammate's final sample distinct from its earlier working paper (EMP04).

At evidence anchors CTX-E4/COO-E8 and LRN-E4/ADP-E3, add method notes that Carlile's case and Crossan's Apple narrative illustrate theory rather than test it. Keep the source citations and historical versions; qualify their evidence role.

## 7. Acceptance and release checklist

Before a future accepted edition:

1. Have an independent reviewer examine the construct comparison, claim types, source access and proposed tests. This drafting pass is not that review.
2. Record accepted, modified or rejected disposition for each amendment, with reviewer, date and reason.
3. Apply accepted text to a versioned working edition; retain the current release, original evidence records and source/version links.
4. Resolve drafting evidence IDs into the owning bibliography and evidence anchors. Check duplicates, online-versus-issue dates, table references and publication status.
5. Synchronise the proposition, open-question, glossary and traceability registers. Preserve existing identifiers and explicitly record wording changes.
6. Review Guide and toolkit examples for compatibility; keep fictional examples labelled and avoid retrofitting them as empirical support.
7. Verify rendered tables, headings, links and source notes, then record the edition and change history. Publication remains a separate release action.

