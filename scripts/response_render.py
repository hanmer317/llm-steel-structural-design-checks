#!/usr/bin/env python3
"""Render the response JSONs in this package to Markdown, without altering content.
Usage: python scripts/render_markdown.py [--check]
No third-party packages are required.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]

def text_md(text: str) -> str:
    # Protect literal source prose from accidental Markdown interpretation.
    out = text.replace('\\', '\\\\')
    for ch in ('`', '*', '_', '[', ']'):
        out = out.replace(ch, '\\' + ch)
    out = out.replace('<', '&lt;').replace('>', '&gt;')
    return out

def cell_md(text: str) -> str:
    return text_md(text).replace('|', '\\|').replace('\n', '<br>')

def block_md(block: dict, base: int = 2) -> str:
    kind = block['type']
    if kind == 'section':
        level = min(6, base + block.get('level', 1) - 1)
        return '#' * level + ' ' + text_md(block['title']) + '\n\n' + '\n\n'.join(block_md(x, level + 1) for x in block['content'])
    if kind == 'text':
        if 'text' in block:
            return text_md(block['text'])
        return ''.join(text_md(s['text']) if s['type'] == 'text' else '$' + s['latex'] + '$' for s in block['spans'])
    if kind == 'equation':
        return '$$\n' + block['latex'] + '\n$$' if block.get('display', True) else '$' + block['latex'] + '$'
    if kind == 'table':
        cols=block['columns']
        lines=['| ' + ' | '.join(cell_md(c) for c in cols) + ' |', '| ' + ' | '.join('---' for _ in cols) + ' |']
        lines.extend('| ' + ' | '.join(cell_md(c) for c in row) + ' |' for row in block['rows'])
        return '\n'.join(lines)
    raise ValueError('Unsupported block type: ' + str(kind))

def render(path: Path) -> str:
    raw=path.read_bytes(); data=json.loads(raw)
    lines=[
        '<!-- Automatically generated from response.json; do not edit independently. -->',
        '<!-- response.json SHA-256: ' + hashlib.sha256(raw).hexdigest() + ' -->',
        '', '# ' + text_md(data['title_as_documented']), '',
        '**Task:** ' + data['task_level'].capitalize() + '  ',
        '**Model label supplied with the file:** ' + text_md(data['run_metadata']['model_label_as_supplied']) + '  ',
        '**Source:** ' + text_md(data['source']['filename']) + '  ',
        '**Report date (not a verified generation timestamp):** ' + text_md(data['run_metadata']['report_date_as_documented']), '',
        '> Reading view of the structured response record. C001 wording, mathematical expressions, table values and conclusions are preserved; no engineering recalculation or re-scoring was performed. Shared material is explicitly separated below.',
        '', '---', '', '## C001 response', ''
    ]
    lines.append('\n\n'.join(block_md(b,3) for b in data['content']))
    lines += ['', '---', '', '## Shared context from the source report', '',
        'The following excerpts occur outside C001 in the uploaded report. They are included to retain the report conventions and, for Generation, its shared lateral-torsional buckling equations. They are not new additions to the model answer.', '']
    lines.append('\n\n'.join(block_md(b,3) for b in data['shared_context']))
    lines += ['', '## Source-access disclosure from the report', '', '\n\n'.join(block_md(b,3) for b in data['source_report_notes']), '',
        '## Cited references from the source report', '',
        'Original reference labels and entry wording are retained. Entries cited in the selected shared context are also included. This is a subset of the full-report bibliography.', '']
    for ref in data['references']:
        lines += ['### ' + text_md(ref['label']), '']
        for p in ref['paragraphs']:
            if re.fullmatch(r'https?://\S+',p): lines.append('<'+p+'>')
            else:lines.append(text_md(p))
            lines.append('')
    meta=data['run_metadata']
    lines += ['## Capture limitations', '',
        '- The model label comes from the supplied filename/user description; no exact API model identifier was supplied.',
        '- Original generation settings and the original run timestamp are not supplied.',
        '- This file is a structured extraction of the uploaded Word report, not a raw API-response log.',
        '- Source-report access disclosures are retained above; a blind run is not asserted.',
        '- A source-report copy, with embedded fonts removed but body content unchanged, is archived under originals/response_reports/. The structured response here contains C001 only.']
    if meta.get('prompt_provenance'):
        pp=meta['prompt_provenance']
        lines += ['', '### Input-file provenance recorded in the Logic report', '',
            '**Filename:** '+text_md(pp['filename_as_reported']), '',
            '**Recorded SHA-256:** `'+pp['sha256_as_reported']+'`', '',
            '**Current upload SHA-256:** `'+pp['sha256_of_current_upload']+'`', '',
            text_md(pp['status'])]
    lines += ['', 'See `provenance.json` for XML locations and `assets/equations.omml.xml` for the selected native Word math objects.', '']
    return '\n'.join(lines)

