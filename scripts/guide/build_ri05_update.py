"""Build RI-05 Guide 0.7.10 editions from the issued 0.7.9 templates.

Run with CODEX_PRIMARY_RUNTIME_PYTHON. Existing editions are read-only inputs.
Preserve native covers, media, styles, sections, original tables and fictional
records. --render refreshes static contents and renders the final documents;
every final page still requires visual inspection before publication.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

import build_ri04_update as previous
import build_readability_update as base
from build_adaptation_update import new_nodes
from build_evidence_watch_update import format_added_tables

ROOT = Path(__file__).resolve().parents[2]
VERSION = '0.7.10'
PREVIOUS_VERSION = '0.7.9'
EDITION = 'Comparing human-AI work arrangements'
BOOKS = dict(base.BOOKS)
DEFAULT_RENDER_ROOT = ROOT.parent / 'ri05-work' / 'practitioner' / 'render'


def configure_shared_renderer():
    previous.ROOT = ROOT
    previous.VERSION = VERSION
    previous.PREVIOUS_VERSION = PREVIOUS_VERSION
    previous.EDITION = EDITION


def paths(book):
    stem = BOOKS[book]
    return (ROOT / f'content/guide/{stem}-draft-{PREVIOUS_VERSION}.md',
            ROOT / f'content/guide/{stem}-draft-{VERSION}.md',
            ROOT / f'downloads/guide/OIBOK-{book}-Draft-{PREVIOUS_VERSION}.docx',
            ROOT / f'downloads/guide/OIBOK-{book}-Draft-{VERSION}.docx')


def span(doc, start, stop=None, next_heading=False):
    matches = [p for p in doc.paragraphs if p.text == start]
    if len(matches) != 1:
        raise AssertionError(f'Expected one preservation boundary: {start}')
    node = matches[0]._p
    blocks = []
    while node is not None:
        if blocks and node.tag == qn('w:p'):
            text = ''.join(n.text or '' for n in node.iter(qn('w:t')))
            if text == stop:
                return blocks
            if next_heading:
                ppr = node.find(qn('w:pPr'))
                style = None if ppr is None else ppr.find(qn('w:pStyle'))
                if style is not None and style.get(qn('w:val')) == 'Heading1':
                    return blocks
        blocks.append(node.xml)
        node = node.getnext()
    raise AssertionError(f'End of preservation span not found: {start}')


def assert_preserved_records(book, old, new):
    old_tables = [t._tbl.xml for t in old.tables]
    new_tables = [t._tbl.xml for t in new.tables]
    cursor = 0
    for table in old_tables:
        while cursor < len(new_tables) and new_tables[cursor] != table:
            cursor += 1
        if cursor == len(new_tables):
            raise AssertionError(f'{book}: an original table changed or disappeared')
        cursor += 1
    if book == 'Guide':
        for start, stop, next_heading in (
            ('Appendix A Worked examples', 'Appendix B Facilitating the work', False),
            ('Worked decision: a booking handoff', None, True),
        ):
            assert span(old, start, stop, next_heading) == span(new, start, stop, next_heading), start
    elif book == 'Working-Companion':
        assert span(old, '4 Read the worked examples', '7 Sources and rights') == span(new, '4 Read the worked examples', '7 Sources and rights')
    else:
        # The only change in this body is the current Companion edition label.
        old_span = span(old, '1 Case index and sequence', 'Sources version and rights')
        new_span = span(new, '1 Case index and sequence', 'Sources version and rights')
        assert [x.replace('0.7.9', '0.7.10') for x in old_span] == new_span
    assert len(old.sections) == len(new.sections), 'Original sections changed'
    assert len(old.inline_shapes) == len(new.inline_shapes), 'Original figures changed'


def refine_added_content(doc, book):
    for table in doc.tables:
        if table.cell(0, 0).text != 'Optional comparison':
            continue
        widths = (3.55, 3.35)
        table.autofit = False
        for col, width in zip(table.columns, widths):
            col.width = Inches(width)
        for row in table.rows:
            for cell, width in zip(row.cells, widths):
                cell.width = Inches(width)
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(3)
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.05
    in_guide_history = False
    for p in doc.paragraphs:
        if book == 'Guide' and p.text == 'Guide version and contributions':
            in_guide_history = True
        elif in_guide_history and p.style.name == 'Normal':
            p.paragraph_format.space_after = Pt(1)
        if book == 'Guide' and p.text.startswith('Use the OIBOK contribution guidance'):
            p.paragraph_format.keep_together = True
        if book == 'Guide' and p.text == '6 Evaluate the change':
            # Retain the chapter opening together before its landscape figure.
            p.paragraph_format.page_break_before = True
        if p.text in ('Record an optional human-AI comparison', 'Compare people and AI in the work arrangement'):
            p.paragraph_format.keep_with_next = True
        if book == 'Working-Companion' and p.text == 'Record an optional human-AI comparison':
            p.paragraph_format.page_break_before = True
        if p.text.startswith(('Guide 0.7.10, 28 December 2026.', 'Companion 0.7.10, 28 December 2026,', 'Case pack 0.7.10, 28 December 2026,')):
            p.paragraph_format.keep_together = True


def build_book(book):
    old_source, source, template, target = paths(book)
    inputs = {p: previous.digest(p) for p in (old_source, source, template)}
    old_md, new_md = old_source.read_text(), source.read_text()
    original = Document(template)
    saved = base.new_nodes
    try:
        base.new_nodes = new_nodes
        doc = base.patch_edition(old_md, new_md, template, target)
    finally:
        base.new_nodes = saved
    configure_shared_renderer()
    previous.update_furniture(doc)
    format_added_tables(doc, old_md, new_md)
    refine_added_content(doc, book)
    previous.assert_source_text(doc, source)
    assert_preserved_records(book, original, doc)
    doc.save(target)
    shutil.copyfile(source, target.with_suffix('.md'))
    previous.assert_preserved_parts(template, target)
    assert_preserved_records(book, original, Document(target))
    for p, digest in inputs.items():
        assert previous.digest(p) == digest, f'Read-only input changed: {p}'
    print(json.dumps({'book':book,'version':VERSION,'docx':str(target),'original_tables':len(original.tables),'sections':len(doc.sections),'figures':len(doc.inline_shapes),'fictional_XML_preservation':'verified','media_theme_styles':'byte-identical'}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--book', choices=list(BOOKS), action='append')
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--render', action='store_true')
    mode.add_argument('--render-only', action='store_true')
    parser.add_argument('--render-root', type=Path, default=DEFAULT_RENDER_ROOT)
    parser.add_argument('--renderer', type=Path, default=previous.DEFAULT_RENDERER)
    args=parser.parse_args()
    configure_shared_renderer()
    for book in args.book or BOOKS:
        if not args.render_only:
            build_book(book)
        if args.render or args.render_only:
            previous.render_book(book,args.render_root.resolve(),args.renderer.resolve())
            _,_,template,target=paths(book)
            assert_preserved_records(book,Document(template),Document(target))


if __name__ == '__main__':
    main()
