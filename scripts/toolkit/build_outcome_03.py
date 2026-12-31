"""Build Outcome and Learning Record 0.3 from the issued 0.2 Word template.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. RI-04 observations stay optional inside
the existing evaluation plan. Earlier source files, figures, styles, original
tables and the complete fictional Harbour example are preserved. Render the
result with the documents skill and inspect every page before publication.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import re

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

from build_outcome_02 import (
    insert_before, md_section, one_paragraph, patterned_paragraph, replace_text,
)

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.3.md'
OLD_SOURCE = ROOT / 'content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.2.md'
TEMPLATE = ROOT / 'downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.2.docx'
TARGET = ROOT / 'downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.3.docx'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def plain(text):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text).replace('**', '').replace('*', '')


def swap_paragraph(doc, old, text):
    replacement = patterned_paragraph(old, text, doc)
    old._p.addprevious(replacement._p)
    old._p.getparent().remove(old._p)
    return replacement


def fictional_xml(doc):
    start = one_paragraph(doc, 'Harbour Services plan and results')._p
    stop = one_paragraph(doc, 'Source and edition notes')._p
    blocks = []
    current = start
    while current is not stop:
        if current is None:
            raise AssertionError('Fictional example boundary not found')
        blocks.append(current.xml)
        current = current.getnext()
    return blocks


def main():
    hashes = {path: digest(path) for path in (SOURCE, OLD_SOURCE, TEMPLATE)}
    md = SOURCE.read_text()
    old_md = OLD_SOURCE.read_text()
    doc = Document(TEMPLATE)
    original_case = fictional_xml(doc)
    original_tables = [table._tbl.xml for table in doc.tables[:4]]
    original_sections = len(doc.sections)
    normal = one_paragraph(doc, 'Use this record to decide whether a change helped, what else may explain the result, and what the organisation should retain or change. Complete the evaluation plan before introducing the change. Return after the agreed observation window and again to check whether learning persists.')
    heading = one_paragraph(doc, 'Assignment access and use')
    prompt = one_paragraph(doc, md_section(old_md, 'Assignment access and use').split('\n\n')[0])
    response_anchor = prompt._p.getnext()
    response_nodes = []
    for _ in range(3):
        response_nodes.append(deepcopy(response_anchor))
        response_anchor = response_anchor.getnext()

    replace_text(doc.paragraphs[1], 'version 0.2', 'version 0.3')
    opening = md.split('## Using the outcome and learning record', 1)[0]
    for prefix in ('**Status:**', 'This edition adds', '[Editable Word record'):
        new_text = next(p for p in opening.split('\n\n') if p.startswith(prefix))
        visible = prefix.replace('**', '').replace('[', '')
        existing = [p for p in doc.paragraphs if p.text.startswith(visible)]
        if len(existing) != 1:
            raise AssertionError(f'Expected one opening paragraph for {prefix}')
        swap_paragraph(doc, existing[0], new_text)

    # The longer edition note can push the template's standalone page-break
    # paragraph onto an otherwise blank page. Put the break on its heading.
    evaluation = one_paragraph(doc, 'Evaluation plan')
    separator = evaluation._p.getprevious()
    if separator is not None and separator.findall('.//' + qn('w:br')):
        separator.getparent().remove(separator)
        evaluation.paragraph_format.page_break_before = True

    optional = md_section(md, 'Optional performance observations')
    blocks = optional.split('\n\n')
    new_heading = patterned_paragraph(heading, 'Optional performance observations', doc)
    new_heading.paragraph_format.page_break_before = True
    new_nodes = [new_heading]
    for block in blocks:
        if block == '[Enter response]':
            new_nodes.extend(Paragraph(deepcopy(node), doc._body) for node in response_nodes)
        else:
            paragraph = patterned_paragraph(prompt if block.startswith('**') else normal, block, doc)
            paragraph.paragraph_format.keep_together = True
            paragraph.paragraph_format.keep_with_next = block.startswith('**')
            new_nodes.append(paragraph)
    measures = one_paragraph(doc, 'Measures and decision rules')
    insert_before(Paragraph(measures._p.getprevious(), doc._body), new_nodes)

    source_heading = one_paragraph(doc, 'Source and edition notes')
    new_note = md_section(md, 'Source and edition notes', level=2).split('\n\n', 1)[0]
    source_heading._p.addnext(patterned_paragraph(normal, new_note, doc)._p)
    retained_note = next(p for p in doc.paragraphs if p.text.startswith('The new prompts apply'))
    new_retained_note = next(p for p in md.split('\n\n') if p.startswith('The retained 0.2 prompts apply'))
    swap_paragraph(doc, retained_note, new_retained_note)

    last_table = doc.tables[-1]
    row = deepcopy(last_table.rows[1]._tr)
    last_table.rows[1]._tr.addprevious(row)
    values = ('0.3', '28 December 2026', 'Published, unvalidated practice resource. Adds optional unit/period, comparison/independence, denominator, resource-cost and persistence observations within the existing evaluation plan.')
    for cell, value in zip(row.tc_lst, values):
        nodes = list(cell.iter(qn('w:t')))
        nodes[0].text = value
        for node in nodes[1:]:
            node.text = ''
    ending = next(p for p in doc.paragraphs if p.text.startswith('The fictional Harbour Services example retains'))
    new_ending = next(p for p in md.split('\n\n') if p.startswith('The fictional Harbour Services example retains'))
    swap_paragraph(doc, ending, new_ending)

    for section in doc.sections:
        for paragraph in section.footer.paragraphs:
            for node in paragraph._p.iter(qn('w:t')):
                if node.text:
                    node.text = node.text.replace('Record v0.2', 'Record v0.3')
    doc.core_properties.title = 'Outcome and Learning Record'
    doc.core_properties.subject = 'Published practice resource; RI-04 update; unvalidated'
    doc.core_properties.version = '0.3'
    doc.core_properties.modified = datetime(2026, 12, 28, tzinfo=timezone.utc)
    doc.core_properties.last_modified_by = 'OIBOK contributors'
    doc.core_properties.comments = ('Optional RI-04 performance observations within the existing evaluation plan. '
        'Independent review and field validation remain pending. Fictional example unchanged.')
    doc.save(TARGET)

    result = Document(TARGET)
    assert fictional_xml(result) == original_case, 'Original fictional example XML changed'
    assert [table._tbl.xml for table in result.tables[:4]] == original_tables, 'Original table changed'
    assert len(result.sections) == original_sections, 'Original section structure changed'
    text = '\n'.join(paragraph.text for paragraph in result.paragraphs)
    for block in blocks:
        assert plain(block) in text, f'Missing RI-04 prompt: {block[:80]}'
    assert plain(new_note) in text
    with ZipFile(TEMPLATE) as old, ZipFile(TARGET) as new:
        for name in old.namelist():
            if name in ('word/styles.xml', 'word/theme/theme1.xml') or name.startswith('word/media/'):
                assert old.read(name) == new.read(name), f'Template part changed: {name}'
    for path, before in hashes.items():
        assert digest(path) == before, f'Read-only input changed: {path}'
    print(f'Built {TARGET}; original case XML, four tables, styles and sources preserved.')


if __name__ == '__main__':
    main()
