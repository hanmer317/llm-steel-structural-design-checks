#!/usr/bin/env python3
"""Generate Markdown and model-facing prompt text from the approved JSONs.
No model calls, scoring changes or source-document rewriting.
Usage: python scripts/export_views.py [--check]
"""
from pathlib import Path
import argparse, json, html
from task_tools import render_markdown as render_task_md, render_text
from response_render import render as render_response, text_md

ROOT=Path(__file__).resolve().parents[1]

def inline(s):
 if s['type']=='text':return text_md(s['text'])
 if s['type']=='equation':return '$'+s['latex']+'$'
 raise ValueError('Unknown inline item')

def cell(v):
 if isinstance(v,str):return text_md(v).replace('|','\\|').replace('\n','<br>')
 if v['type']=='equation':return '$'+v['latex'].replace('|',r'\vert ')+'$'
 raise ValueError('Unsupported table cell')

def doc_block(b):
 t=b['type']
 if t=='section':
  heading=b['section_id']+'. '+b['title'] if '.' not in b['section_id'] else b['section_id']+' '+b['title']
  return '#'*(b['level']+1)+' '+text_md(heading)+'\n\n'+'\n\n'.join(doc_block(c) for c in b['content'])
 if t in ('text','reference','source_location','caption','list_item'):
  txt=text_md(b['text']) if 'text' in b else ''.join(inline(s) for s in b['spans'])
  if t=='list_item':txt=str(b['number'])+'\\. '+txt
  if t in ('caption','reference','source_location'):txt='*'+txt+'*'
  return txt
 if t=='equation':return '$$\n'+b['latex']+'\n$$' if b.get('display',True) else '$'+b['latex']+'$'
 if t=='image':return '![End restraint detail]('+b['path']+')'
 if t=='table':
  out=['| '+' | '.join(cell(c) for c in b['columns'])+' |','| '+' | '.join('---' for _ in b['columns'])+' |']
  out.extend('| '+' | '.join(cell(c) for c in row)+' |' for row in b['rows'])
  return '\n'.join(out)
 raise ValueError('Unknown documentation block '+t)

def doc_markdown(data):
 out=['<!-- Generated from documentation.json. Do not edit this view independently. -->','', '# C001 — '+text_md(data['title']),'',
 'Source-faithful case documentation. The trailing editorial audit note is omitted at the owner’s request; the archived Word is unchanged. Numerical calculations are transcribed, not independently certified.', '',
 '**Source:** '+text_md(data['source']['publication'])+'; Worked Example '+data['source']['worked_example']+'; printed pages '+data['source']['printed_pages']+' / PDF pages '+data['source']['pdf_pages']+'.', '',
 '## Original document heading','', '\n\n'.join(doc_block(b) for b in data['preamble']),'']
 out.extend(doc_block(s) for s in data['sections'])
 return '\n\n'.join(out).rstrip()+'\n'

def expected_views():
 out={}
 for case in sorted((ROOT/'cases').iterdir()):
  if not case.is_dir():continue
  d=case/'documentation/documentation.json'
  if d.exists():out[d.with_suffix('.md')]=doc_markdown(json.loads(d.read_text(encoding='utf-8')))
  for p in sorted(case.glob('tasks/*/task.json')):
   t=json.loads(p.read_text(encoding='utf-8'));out[p.with_suffix('.md')]=render_task_md(t);out[p.parent/'prompt.txt']=render_text(t)
  for p in sorted(case.glob('runs/*/response.json')):out[p.with_suffix('.md')]=render_response(p)
 return out

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check',action='store_true');a=p.parse_args();errors=[]
 for path,expected in expected_views().items():
  if a.check:
   if not path.exists() or path.read_text(encoding='utf-8')!=expected:errors.append(str(path.relative_to(ROOT)))
  else:path.write_text(expected,encoding='utf-8')
 if errors:raise SystemExit('Out-of-date views: '+', '.join(errors))
 print('Document/task/response views '+('match JSON.' if a.check else 'written.'))
if __name__=='__main__':main()
