"""Build Outcome and Learning Record 0.4 from the issued 0.3 Word template.

Use CODEX_PRIMARY_RUNTIME_PYTHON. RI-05 comparison prompts are optional and
reuse the evaluation plan. Preserve original tables, Harbour case XML, native
formatting, media and historical source files. Render and inspect every page
with the documents skill before publication.
"""
from __future__ import annotations

from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZipFile
import shutil

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

from build_outcome_02 import insert_before, md_section, one_paragraph, patterned_paragraph, replace_text
from build_outcome_03 import digest, fictional_xml, plain, swap_paragraph

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/'content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.4.md'
OLD_SOURCE=ROOT/'content/tools/03-OIBOK-Outcome-and-Learning-Record-v0.3.md'
TEMPLATE=ROOT/'downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.3.docx'
TARGET=ROOT/'downloads/toolkit/03-OIBOK-Outcome-and-Learning-Record-v0.4.docx'


def main():
    hashes={p:digest(p) for p in (SOURCE,OLD_SOURCE,TEMPLATE)}
    md=SOURCE.read_text();old_md=OLD_SOURCE.read_text()
    doc=Document(TEMPLATE)
    original_case=fictional_xml(doc)
    original_tables=[t._tbl.xml for t in doc.tables[:4]]
    original_sections=len(doc.sections)
    normal=one_paragraph(doc,'Use this record to decide whether a change helped, what else may explain the result, and what the organisation should retain or change. Complete the evaluation plan before introducing the change. Return after the agreed observation window and again to check whether learning persists.')
    heading=one_paragraph(doc,'Assignment access and use')
    prompt=one_paragraph(doc,md_section(old_md,'Assignment access and use').split('\n\n')[0])
    node=prompt._p.getnext();response_nodes=[]
    for _ in range(3):
        response_nodes.append(deepcopy(node));node=node.getnext()
    replace_text(doc.paragraphs[1],'version 0.3','version 0.4')
    opening=md.split('## Using the outcome and learning record',1)[0]
    for prefix in ('**Status:**','This edition adds','[Editable Word record'):
        new_text=next(p for p in opening.split('\n\n') if p.startswith(prefix))
        visible=prefix.replace('**','').replace('[','')
        existing=[p for p in doc.paragraphs if p.text.startswith(visible)]
        assert len(existing)==1,prefix
        swap_paragraph(doc,existing[0],new_text)
    blocks=md_section(md,'Optional human-AI comparison').split('\n\n')
    new_heading=patterned_paragraph(heading,'Optional human-AI comparison',doc)
    new_heading.paragraph_format.page_break_before=True
    new_nodes=[new_heading]
    for block in blocks:
        if block=='[Enter response]':
            new_nodes.extend(Paragraph(deepcopy(n),doc._body) for n in response_nodes)
        else:
            p=patterned_paragraph(prompt if block.startswith('**') else normal,block,doc)
            p.paragraph_format.keep_together=True
            p.paragraph_format.keep_with_next=block.startswith('**')
            new_nodes.append(p)
    measures=one_paragraph(doc,'Measures and decision rules')
    insert_before(Paragraph(measures._p.getprevious(),doc._body),new_nodes)
    source_heading=one_paragraph(doc,'Source and edition notes')
    new_note=md_section(md,'Source and edition notes',level=2).split('\n\n',1)[0]
    source_heading._p.addnext(patterned_paragraph(normal,new_note,doc)._p)
    last_table=doc.tables[-1]
    row=deepcopy(last_table.rows[1]._tr)
    last_table.rows[1]._tr.addprevious(row)
    values=('0.4','28 December 2026','Published, unvalidated practice resource. Adds optional work-arrangement, exposure, oversight, effort, distribution and later-capability comparisons under the existing case and evaluation IDs.')
    for cell,value in zip(row.tc_lst,values):
        nodes=list(cell.iter(qn('w:t')));nodes[0].text=value
        for n in nodes[1:]:n.text=''
    ending=next(p for p in doc.paragraphs if p.text.startswith('The fictional Harbour Services example retains'))
    new_ending=next(p for p in md.split('\n\n') if p.startswith('The fictional Harbour Services example retains'))
    swap_paragraph(doc,ending,new_ending)
    for section in doc.sections:
        for p in section.footer.paragraphs:
            for n in p._p.iter(qn('w:t')):
                if n.text:n.text=n.text.replace('Record v0.3','Record v0.4')
    doc.core_properties.subject='Published practice resource; RI-05 update; unvalidated'
    doc.core_properties.version='0.4'
    doc.core_properties.modified=datetime(2026,12,28,tzinfo=timezone.utc)
    doc.core_properties.last_modified_by='OIBOK contributors'
    doc.core_properties.comments='Optional RI-05 comparisons within the existing evaluation plan; independent review and field validation pending. Fictional case unchanged.'
    doc.save(TARGET)
    result=Document(TARGET)
    assert fictional_xml(result)==original_case,'Fictional Harbour XML changed'
    assert [t._tbl.xml for t in result.tables[:4]]==original_tables,'Original table changed'
    assert len(result.sections)==original_sections,'Original sections changed'
    text='\n'.join(p.text for p in result.paragraphs)
    for block in blocks:assert plain(block) in text,block[:80]
    assert plain(new_note) in text
    with ZipFile(TEMPLATE) as old,ZipFile(TARGET) as new:
        for name in old.namelist():
            if name in ('word/styles.xml','word/theme/theme1.xml') or name.startswith('word/media/'):
                assert old.read(name)==new.read(name),name
    for p,before in hashes.items():assert digest(p)==before,p
    shutil.copyfile(SOURCE,TARGET.with_suffix('.md'))
    print(f'Built {TARGET}; Harbour XML, original four tables, sections, styles, theme, media and old sources preserved.')


if __name__=='__main__':main()
