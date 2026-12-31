"""Build Canvas 0.2 from the issued 0.1 native Word and Markdown sources.

Use CODEX_PRIMARY_RUNTIME_PYTHON. Preserve the original Harbour example,
tables, styles, theme and section layout. Render and inspect the final Word
document using the documents skill before publishing its PDF.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import shutil

from docx import Document
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

from build_outcome_02 import one_paragraph, patterned_paragraph, replace_text, insert_before

ROOT = Path(__file__).resolve().parents[2]
OLD_SOURCE = ROOT / 'content/tools/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.1.md'
SOURCE = ROOT / 'content/tools/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.2.md'
TEMPLATE = ROOT / 'downloads/toolkit/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.1.docx'
TARGET = ROOT / 'downloads/toolkit/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.2.docx'
CREATOR_URL = 'https://www.linkedin.com/in/claytonread?utm_source=share_via&utm_content=profile&utm_medium=member_ios'
PROMPT = (
    'Where the proposed method needs labelled outcomes for training or evaluation, define the target, '
    'observation unit and observation window; identify the label source, owner, linkage, missingness, '
    'quality and permitted use; distinguish outcomes not yet observable from other missing labels; '
    'and check that required inputs would be available at the decision time. Record material '
    'differences between historical cases and intended use, what is unknown, unmet or not applicable, '
    'and the next discriminating check. Use method-appropriate evidence for other approaches.'
)
STATUS = '**Status:** Published practice resource; opportunity-selection update; unvalidated.'
SUMMARY = ('Section 5 adds a conditional prompt for methods that need labelled outcomes. '
           'Other approaches need method-appropriate evidence. The Harbour Services example is unchanged.')
DOWNLOADS = (
    'Download [Word v0.2](https://oibok.org/downloads/toolkit/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.2.docx), '
    '[PDF v0.2](https://oibok.org/downloads/toolkit/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.2.pdf) or '
    '[Markdown v0.2](https://oibok.org/downloads/toolkit/02-OIBOK-AI-Opportunity-and-Work-Design-Canvas-v0.2.md).'
)
NOTES = [
    'Version 0.2, 31 December 2026, adds the method-specific data prompt from '
    '[Selecting and sequencing improvement opportunities](https://oibok.org/tools/opportunity-selection/), '
    'application draft 0.1. The prompt is optional and does not make historical labels a universal gate. '
    'Independent practitioner review, intended-user testing and field comparison remain outstanding.',
    'When several proposals share people, dependencies or benefits, use the application and its '
    '[blank templates](https://oibok.org/tools/opportunity-selection/templates/) to compare the combined commitment. '
    'Retain the existing proposal, case and evaluation identifiers and the Outcome and Learning Record 0.4.',
    'The [original Canvas 0.1](https://oibok.org/tools/ai-opportunity-and-work-design/archive/0-1/) '
    'and the [original Toolkit 0.1 A3 sheet](https://oibok.org/downloads/toolkit/04-OIBOK-AI-Opportunity-and-Work-Design-Canvas-A3.pdf) '
    'remain available as historical resources. The A3 sheet does not contain the new prompt. '
    'This component update does not create a Toolkit 0.2 release.',
    'AI assistance supported drafting, editorial integration and document checks. The '
    '[publication record](https://oibok.org/tools/opportunity-selection/publication-record/) '
    'identifies the source material, applied changes and remaining evaluation work. '
    'Document checks do not establish practitioner endorsement or effectiveness.',
]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def example_xml(doc):
    node = one_paragraph(doc, 'Example scope and work design')._p
    blocks = []
    while node is not None and node.tag != qn('w:sectPr'):
        text = ''.join(node.itertext())
        if node.tag == qn('w:p') and 'Source and edition notes' in text:
            break
        blocks.append(node.xml)
        node = node.getnext()
    return blocks


def main():
    baseline = {str(p.relative_to(ROOT)): digest(p) for p in (OLD_SOURCE, TEMPLATE)}
    old = OLD_SOURCE.read_text()
    old_credit = 'Founded by Intent & Effect, developed by the OIBOK community.'
    new_credit = f'Created by [Clayton Read]({CREATOR_URL}).'
    web_credit = ('Created by <a href="' + CREATOR_URL.replace('&', '&amp;')
                  + '" target="_blank" rel="noopener noreferrer" '
                  + 'aria-label="Clayton Read on LinkedIn (opens in a new tab)">Clayton Read</a>.')
    md = old.replace('Version 0.1 | 22 November 2026',
                     'Version 0.2 | 31 December 2026\n\n' + '\n\n'.join((STATUS, SUMMARY, DOWNLOADS)), 1)
    md = md.replace(old_credit, web_credit, 1)
    existing_prompt = "List required context and authoritative sources with owner, version or freshness check and access permission. Specify allowed data, restricted data, record location and the company's retention requirements."
    assert md.count(existing_prompt) == 1
    md = md.replace(existing_prompt, existing_prompt + '\n\n' + PROMPT, 1)
    original_example = old.split('## Example scope and work design\n', 1)[1]
    assert md.split('## Example scope and work design\n', 1)[1] == original_example
    md = md.rstrip() + '\n\n## Source and edition notes\n\n' + '\n\n'.join(NOTES) + '\n'
    SOURCE.write_text(md)

    original = Document(TEMPLATE)
    doc = Document(TEMPLATE)
    old_example = example_xml(original)
    old_tables = [t._tbl.xml for t in original.tables]
    normal = doc.paragraphs[3]
    first_heading = one_paragraph(doc, 'Using the canvas')
    replace_text(doc.paragraphs[1], 'Practical toolkit version 0.1  |  22 November 2026',
                 'Canvas version 0.2  |  31 December 2026')
    insert_before(first_heading, [patterned_paragraph(normal, text, doc)
                                  for text in (STATUS, SUMMARY, DOWNLOADS)])
    old_prompt = one_paragraph(doc, existing_prompt)
    added_prompt = patterned_paragraph(old_prompt, PROMPT, doc)
    added_prompt.paragraph_format.keep_together = True
    old_prompt._p.addnext(added_prompt._p)

    # Keep a template page break attached to its heading if the introduction
    # grows onto an extra page; do not create a blank break-only page.
    heading = one_paragraph(doc, 'Define the problem and compare options')
    separator = heading._p.getprevious()
    if separator is not None and separator.findall('.//' + qn('w:br')):
        separator.getparent().remove(separator)
        heading.paragraph_format.page_break_before = True

    notes_heading = patterned_paragraph(first_heading, 'Source and edition notes', doc)
    notes_heading.paragraph_format.page_break_before = True
    sect = doc._element.body.sectPr
    sect.addprevious(notes_heading._p)
    for text in NOTES:
        sect.addprevious(patterned_paragraph(normal, text, doc)._p)

    for section in doc.sections:
        for paragraph in section.footer.paragraphs:
            if paragraph.text == old_credit:
                replacement = patterned_paragraph(paragraph, new_credit, doc)
                for link in replacement._p.iter(qn('w:hyperlink')):
                    link.set(qn('r:id'), paragraph.part.relate_to(CREATOR_URL, RT.HYPERLINK, is_external=True))
                paragraph._p.addprevious(replacement._p)
                paragraph._p.getparent().remove(paragraph._p)
            else:
                for node in paragraph._p.iter(qn('w:t')):
                    if node.text:
                        node.text = node.text.replace('Toolkit v0.1', 'Canvas v0.2')
    doc.core_properties.title = 'AI Opportunity and Work Design Canvas'
    doc.core_properties.subject = 'Published practice resource; conditional data-feasibility prompt; unvalidated'
    doc.core_properties.version = '0.2'
    doc.core_properties.modified = datetime(2026, 12, 31, tzinfo=timezone.utc)
    doc.core_properties.last_modified_by = 'OIBOK contributors'
    doc.core_properties.comments = 'Conditional label prompt added; original Harbour example preserved. Independent review and field validation remain open.'
    doc.save(TARGET)

    check = Document(TARGET)
    assert example_xml(check) == old_example, 'Original Harbour example XML changed'
    assert [t._tbl.xml for t in check.tables] == old_tables, 'Original native table changed'
    assert [s._sectPr.xml for s in check.sections] == [s._sectPr.xml for s in original.sections]
    assert PROMPT in '\n'.join(p.text for p in check.paragraphs)
    with ZipFile(TEMPLATE) as before, ZipFile(TARGET) as after:
        for name in before.namelist():
            if name in ('word/styles.xml', 'word/theme/theme1.xml') or name.startswith('word/media/'):
                assert before.read(name) == after.read(name), name
    for relative, before in baseline.items():
        assert digest(ROOT / relative) == before, relative
    shutil.copyfile(SOURCE, TARGET.with_suffix('.md'))
    print(json.dumps({'built': str(TARGET.relative_to(ROOT)), 'preserved': baseline,
                      'original_tables': len(old_tables), 'harbour_example_xml': 'unchanged',
                      'styles_theme_sections': 'unchanged'}, indent=2))


if __name__ == '__main__':
    main()
