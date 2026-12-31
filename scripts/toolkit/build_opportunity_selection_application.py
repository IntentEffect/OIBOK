#!/usr/bin/env python3
"""Build the optional opportunity-selection application from retained Word sources.

The current Markdown files are authoritative publication text. This builder makes
scoped changes to the historical review pack and blank-template DOCX files, retaining
their styles, native tables, section layout and existing source hyperlinks. PDF
rendering is a separate step so it can use the publication environment's renderer.
"""

from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.text.paragraph import Paragraph


ROOT = Path(__file__).resolve().parents[2]
APP_SOURCE = ROOT / 'content/tools/opportunity-selection-application-v0.1.md'
TEMPLATE_SOURCE = ROOT / 'content/tools/opportunity-selection-templates-v0.1.md'
OUTPUT = ROOT / 'downloads/practice'


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def paragraph_with_prefix(document, prefix: str):
    found = [p for p in document.paragraphs if p.text.startswith(prefix)]
    if len(found) != 1:
        raise ValueError(f'Expected one paragraph beginning {prefix!r}; got {len(found)}')
    return found[0]


def plain_replace(paragraph, old: str, new: str):
    """Edit one existing text node, retaining its run and paragraph properties."""
    matches = [t for t in paragraph._p.iter(qn('w:t')) if old in (t.text or '')]
    if len(matches) != 1:
        raise ValueError(f'Expected one text node for {old!r}; got {len(matches)}')
    matches[0].text = matches[0].text.replace(old, new, 1)


def first_run_properties(paragraph):
    for run in paragraph.runs:
        if run._r.rPr is not None:
            return deepcopy(run._r.rPr)
    return None


def append_text(parent, text: str, base_rpr=None, bold=False, link=False):
    run = OxmlElement('w:r')
    rpr = deepcopy(base_rpr) if base_rpr is not None else OxmlElement('w:rPr')
    if bold:
        b = OxmlElement('w:b')
        b.set(qn('w:val'), '1')
        rpr.append(b)
    if link:
        color = OxmlElement('w:color')
        color.set(qn('w:val'), '0563C1')
        underline = OxmlElement('w:u')
        underline.set(qn('w:val'), 'single')
        rpr.extend([color, underline])
    if len(rpr):
        run.append(rpr)
    node = OxmlElement('w:t')
    node.set(qn('xml:space'), 'preserve')
    node.text = text
    run.append(node)
    parent.append(run)


def markdown_into_paragraph(paragraph, text: str, base_rpr=None):
    """Render links and emphasis in the small set of new publication paragraphs."""
    for child in list(paragraph._p):
        if child.tag != qn('w:pPr'):
            paragraph._p.remove(child)
    pattern = re.compile(r'\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*')
    cursor = 0
    for match in pattern.finditer(text):
        append_text(paragraph._p, text[cursor:match.start()], base_rpr)
        if match.group(1) is not None:
            relationship = paragraph.part.relate_to(match.group(2), RT.HYPERLINK, is_external=True)
            link = OxmlElement('w:hyperlink')
            link.set(qn('r:id'), relationship)
            append_text(link, match.group(1), base_rpr, link=True)
            paragraph._p.append(link)
        else:
            append_text(paragraph._p, match.group(3), base_rpr, bold=True)
        cursor = match.end()
    append_text(paragraph._p, text[cursor:], base_rpr)


def clone_paragraph_after(anchor, prototype, text: str):
    elem = deepcopy(prototype._p)
    anchor._p.addnext(elem)
    paragraph = Paragraph(elem, anchor._parent)
    markdown_into_paragraph(paragraph, text, first_run_properties(prototype))
    return paragraph


def remove_block(start, stop):
    parent = start._p.getparent()
    elem = start._p
    while elem is not stop._p:
        following = elem.getnext()
        if following is None:
            raise ValueError('Stop paragraph not found')
        parent.remove(elem)
        elem = following


def markdown_text(markdown: str) -> str:
    """Reading-order text for fidelity checks, excluding table separator markup."""
    rows = []
    for line in markdown.splitlines():
        if not line.strip():
            continue
        if re.fullmatch(r'\s*\|[\s:|\-]+\|\s*', line):
            continue
        line = re.sub(r'^#{1,6}\s+', '', line)
        line = re.sub(r'^-\s+', '', line)
        line = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', line)
        line = line.replace('**', '').replace('`', '')
        if line.startswith('|'):
            rows.extend(cell.strip() for cell in line.strip().strip('|').split('|'))
        else:
            rows.append(line)
    return ' '.join(' '.join(rows).split())


def document_text(document):
    rows = []
    for child in document.element.body:
        if child.tag == qn('w:p'):
            rows.append(''.join(child.xpath('.//w:t/text()')))
        elif child.tag == qn('w:tbl'):
            for row in child.findall(qn('w:tr')):
                for cell in row.findall(qn('w:tc')):
                    rows.append(' '.join(''.join(p.xpath('.//w:t/text()')) for p in cell.findall(qn('w:p'))))
    return ' '.join(' '.join(rows).split())


def check_fidelity(document, markdown: str, output_path: Path):
    actual, expected = document_text(document), markdown_text(markdown)
    if actual != expected:
        import difflib
        mismatch = '\n'.join(list(difflib.unified_diff(expected.split(), actual.split(), fromfile='Markdown', tofile='DOCX'))[:100])
        raise ValueError(f'Publication text mismatch in {output_path}:\n{mismatch}')


def build_application(source_dir: Path):
    source = source_dir / 'OIBOK-Opportunity-Selection-Review-Pack-v0.1-2026-12-31.docx'
    document = Document(source)
    md = APP_SOURCE.read_text()
    body_prototype = paragraph_with_prefix(document, 'The pack contains a comparison view')
    intro = next(p for p in md.split('\n\n') if p.startswith('This application contains a comparison view'))
    body_rpr = first_run_properties(body_prototype)
    markdown_into_paragraph(body_prototype, intro, body_rpr)
    downloads = next(p for p in md.split('\n\n') if p.startswith('**Downloads:**'))
    clone_paragraph_after(body_prototype, body_prototype, downloads)

    plain_replace(paragraph_with_prefix(document, 'Proposed prompt for Canvas section 5:'), 'Proposed prompt for Canvas section 5:', 'Conditional prompt for Canvas section 5:')
    proposed = paragraph_with_prefix(document, '7. Proposed integration')
    review = paragraph_with_prefix(document, '8. Review before stronger claims')
    remove_block(proposed, review)
    plain_replace(review, '8. Review before stronger claims', '7. Review before stronger claims')

    obsolete = paragraph_with_prefix(document, '9. Draft completion and open work')
    heading_prototype = deepcopy(obsolete._p)
    parent = obsolete._p.getparent()
    elem = obsolete._p
    while elem is not None and elem.tag != qn('w:sectPr'):
        following = elem.getnext()
        parent.remove(elem)
        elem = following
    appendix = md.split('## 8. Publication and continuing review\n', 1)[1].strip()
    last = document.paragraphs[-1]
    heading = Paragraph(heading_prototype, last._parent)
    last._p.addnext(heading._p)
    markdown_into_paragraph(heading, '8. Publication and continuing review', first_run_properties(review))
    last = heading
    for text in appendix.split('\n\n'):
        last = clone_paragraph_after(last, body_prototype, text)

    path = OUTPUT / 'OIBOK-Opportunity-Selection-Application-v0.1.docx'
    check_fidelity(document, md, path)
    document.save(path)
    md_out = path.with_suffix('.md')
    md_out.write_bytes(APP_SOURCE.read_bytes())
    return source, path


def build_templates(source_dir: Path):
    source = source_dir / 'OIBOK-Opportunity-Selection-Templates-v0.1-2026-12-31.docx'
    document = Document(source)
    md = TEMPLATE_SOURCE.read_text()
    anchor = paragraph_with_prefix(document, 'Use these prompts inside an existing case or decision record.')
    prototype = anchor
    for prefix in ('Read the [Selecting', '**Downloads:**'):
        text = next(p for p in md.split('\n\n') if p.startswith(prefix))
        anchor = clone_paragraph_after(anchor, prototype, text)
    path = OUTPUT / 'OIBOK-Opportunity-Selection-Templates-v0.1.docx'
    check_fidelity(document, md, path)
    document.save(path)
    path.with_suffix('.md').write_bytes(TEMPLATE_SOURCE.read_bytes())
    return source, path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-dir', type=Path, default=OUTPUT / 'archive')
    parser.add_argument('--audit', type=Path)
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    pairs = [build_application(args.source_dir), build_templates(args.source_dir)]
    audit = {'date': '2026-12-31', 'documents': []}
    from zipfile import ZipFile
    for original, published in pairs:
        with ZipFile(original) as before, ZipFile(published) as after:
            unchanged = {name: before.read(name) == after.read(name) for name in ('word/styles.xml', 'word/numbering.xml', 'word/theme/theme1.xml')}
        if not all(unchanged.values()):
            raise ValueError(f'Unexpected style, numbering or theme change: {published}')
        doc = Document(published)
        audit['documents'].append({'file': str(published.relative_to(ROOT)), 'sha256': sha256(published), 'source_docx_sha256': sha256(original), 'markdown_sha256': sha256(published.with_suffix('.md')), 'markdown_text_matches_docx': True, 'unchanged_parts': unchanged, 'table_count': len(doc.tables), 'native_hyperlinks': [r.target_ref for r in doc.part.rels.values() if r.reltype == RT.HYPERLINK]})
    if args.audit:
        args.audit.parent.mkdir(parents=True, exist_ok=True)
        args.audit.write_text(json.dumps(audit, indent=2) + '\n')
    print(json.dumps(audit, indent=2))


if __name__ == '__main__':
    main()
