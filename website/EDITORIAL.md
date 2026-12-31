# OIBOK editorial presentation

This pattern was prepared on 11 December 2026 and refreshed on 1 January 2027 for the Practice Library, alongside the homepage, research Chapter 4 and 5 readers, and connected Companion activities. It changes the reader's route into the publication without redefining OIBOK or changing an issued research edition.

## Reference points

- [Our World in Data](https://ourworldindata.org/): clear editorial hierarchy and visible paths from explanations to evidence.
- [SEBoK's reading guide](https://sebokwiki.org/wiki/How_to_Read_the_SEBoK): a coherent body of knowledge with chapter relationships, terminology and references.
- [Sociocracy 3.0 patterns](https://patterns.sociocracy30.org/): bounded practices that explain the situation, purpose and action.
- [Nesta's Collective Intelligence Design Playbook](https://www.nesta.org.uk/toolkit/collective-intelligence-design-playbook/): preparation, facilitation and usable workshop records.
- [MIT's Supermind Design Primer](https://cci.mit.edu/wp-content/uploads/2021/08/Supermind-Design-Primer-v2.pdf): a short route into a larger set of ideas.
- [Diátaxis](https://diataxis.fr/): distinct needs for explanation, learning, task guidance and reference.

These are presentation and information-architecture references. They are not evidence for OIBOK's claims, endorsements of this project or sources of copied layouts or worksheets. Preserve applicable third-party licences if later contributions reuse their material.

## Publication routes

| Navigation | Reader's purpose | Existing material retained |
| --- | --- | --- |
| Guide | Understand the working method and read the research explanations | `/guide/`, generated Guide chapters, `/knowledge/`, readers and released research chapters |
| Practice | Start with a work problem, follow a playbook or choose a focused activity | `/practice/`, `/companion/`, `/guide/companion/`, `/tools/` and issued downloads |
| Evidence | Inspect findings, interpretation, limits and subsequent updates | `/research/`, registers, evidence watches and `/blog/` |
| Contribute | Correct, review or contribute | `/contribute/` |
| About | Understand purpose, provenance and stewardship | `/about/`, policy and methodology pages |

The main navigation groups destinations; it does not rename the research or practitioner editions. The research Chapter 4 reader is distinct from practitioner Guide Chapter 4. Keep each publication's identity in its title, metadata, source links and adjacent reading links.

## Homepage

Lead with **Start with the work.** Explain the publication briefly, offer a practical playbook and the Guide, then give readers familiar questions. Continue with the connected booking, the existing Orient / Coordinate / Improve model, recent editorial articles and the invitation to contribute.

Use a restrained type hierarchy, readable text, rules and open space. The questions, model and evidence sections each have a different job. Keep the fictional case labelled, and present the model as a working synthesis with field validation pending. Source the latest article dates and destinations from the blog registry.

`home.mjs` owns the homepage; `editorial.css` owns its presentation and the reader, activity and worksheet refinements. Preserve the `hero` and `open-section` hooks used by the alternate presentation, or update that transformation deliberately.

## Reader chapter

1. Start in the connected example at its last established state. Introduce additional assumptions explicitly.
2. Develop one explanation at a time through meaningful section headings. Keep the case connected to the argument.
3. Attribute research claims and describe their actual scope. Distinguish empirical findings, conceptual analysis and governance recommendations.
4. Identify where OIBOK adds interpretation or proposes a practice. State what remains unknown and how an application could be challenged.
5. Link the released research chapter, relevant evidence notes, a practical activity and the next chapter. Keep the research and reader editions distinct.
6. Record the draft version, date, source-check scope and material AI assistance. A fictional worked example is not field evidence.

Aim for a focused reading experience. Use the page contents for navigation and tables only where comparing fields or roles helps. A reader should be able to understand the chapter without first studying the model or downloading a book.

## Companion activity and worksheet

Give the activity a practical purpose, a suggested duration, participants, preparation, steps and a concrete record to produce. Distinguish proposed timing from observed completion time. Finish with a read-back and later review of effects, extra effort and alternative explanations.

Provide the blank record as native Markdown at a stable download address, and register the same file as a reading page for printing. Set each page's `resource_links` in `extra-pages.json` to its own worksheet, instructions or reader explanation; the shared layout must not assume every activity uses the decision-authority worksheet. Preserve identification, version, status, basis and licence in print. Interactive controls are progressively enhanced and are absent from print. Authoritative records can remain in the organisation's own authorised systems.

## Practice Library

The main Practice link opens `/practice/`. Keep the Companion as a focused activity collection and retain its existing URLs. The first library edition contains one complete readiness pack; route other questions to useful existing material and label later development as proposed. Avoid empty playbook cards or claims that planned resources are available.

The library and its playbook, facilitation and example pages use the existing article layout and per-page resource actions. Worksheet and practitioner review pages use the existing print behaviour. Keep a clear path from each part back to the playbook and to the evidence notes. New content lives under `content/practice/` with its own draft version; it does not require changing an issued Guide, Toolkit or research edition.

Give each practical resource a bounded purpose, concrete preparation and steps, a useful output and a follow-up. See the [practice editorial standard](/practice/editorial-standard/) for the content requirements. Keep the fictional case separate from observed workplace findings.

## Implementation and verification

Register new pages in `extra-pages.json` with their own kind, component version and draft status where applicable. This provides source copies, search, sitemap and agent discovery. Add new draft routes to the explicit draft-status check. Do not edit released source files or issued downloads to add a new reader or activity.

Use root-relative internal links in web content and `basePath` in rendered markup. Portable downloads may use canonical publication URLs. `SOURCE_REF` can select the GitHub branch used by View source in a local preview; pull-request builds use `GITHUB_HEAD_REF`, and normal publication builds use `main`.

Run the existing build and publication check, including a nonempty base path when changing shared navigation. Review desktop and mobile reading, keyboard navigation and the worksheet's print layout. Check the alternate presentation because it shares article content but has its own styles. Record actual checks and review outcomes without implying independent subject review or deployment.
