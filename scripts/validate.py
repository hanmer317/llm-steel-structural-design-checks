#!/usr/bin/env python3
"""Validate this C001 repository without running models or re-scoring answers.
Usage: python scripts/validate.py [--write-report]
"""
from pathlib import Path
from zipfile import ZipFile
import argparse, hashlib, json, re, sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit
from collections import Counter
try:
 from jsonschema import Draft202012Validator
except ImportError:
 raise SystemExit('Install the validation dependency: python -m pip install -r requirements.txt')
from export_views import expected_views
from export_evaluation import expected_exports, workbook
from task_tools import extract_source, paragraphs

ROOT=Path(__file__).resolve().parents[1]
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','m':'http://schemas.openxmlformats.org/officeDocument/2006/math'}
W='{'+NS['w']+'}';M='{'+NS['m']+'}'
checks=[]

def ck(condition,message):
 if not condition:raise AssertionError(message)
 checks.append(message)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 def pairs(pp):
  out={}
  for k,v in pp:
   if k in out:raise ValueError(f'Duplicate JSON key in {p}: {k}')
   out[k]=v
  return out
 return json.loads(p.read_text(encoding='utf-8'),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Non-finite JSON value '+x)))
def walk(x):
 if isinstance(x,dict):
  yield x
  for v in x.values():yield from walk(v)
 elif isinstance(x,list):
  for v in x:yield from walk(v)
def eqs(x):return [v for v in walk(x) if v.get('type')=='equation' and 'equation_id' in v]
def safe_path(path,base):
 target=(base/path).resolve();ck(target.is_relative_to(ROOT.resolve()),f'Path remains inside repository: {path}');ck(target.exists(),f'Linked file exists: {path}');return target
def word_root(path):
 with ZipFile(path) as z:return ET.fromstring(z.read('word/document.xml'))
def xml_node(root,xpath):
 if not xpath.startswith('/w:document/'):raise ValueError('Unexpected Word locator')
 return root.find('./'+xpath[len('/w:document/'):],NS)
def visible_text(el):
 if el is None:raise ValueError('Source XML location missing')
 if el.tag in (M+'oMath',M+'oMathPara'):return ''
 if el.tag==W+'t':return el.text or ''
 if el.tag in (W+'br',W+'cr'):return '\n'
 if el.tag==W+'tab':return '\t'
 return ''.join(visible_text(c) for c in el)
def plain(b):
 if isinstance(b,str):return b
 if 'text' in b:return b['text']
 if 'spans' in b:return ''.join(s['text'] for s in b['spans'] if s['type']=='text')
 return None

def pointer(data,ptr):
 for part in ptr.strip('/').split('/'):
  part=part.replace('~1','/').replace('~0','~')
  data=data[int(part)] if isinstance(data,list) else data[part]
 return data

def check_math(data,archive,source_doc,expected):
 ee=eqs(data);ck(len(ee)==expected,f'{archive.parent.parent.name}: {expected} native mathematical objects')
 ck(len({e['equation_id'] for e in ee})==len(ee),'Unique equation IDs within artifact')
 root=ET.fromstring(archive.read_bytes()); ids=[c.get('id') or c.get('equation_id') for c in root]
 ck(set(ids)=={e['equation_id'] for e in ee},'Native math archive IDs match JSON')
 source_math=word_root(source_doc).findall('.//m:oMath',NS)
 source_tokens=[''.join(t.text or '' for t in x.findall('.//m:t',NS)) for x in source_math]
 for entry in root:
  math=entry.find('.//m:oMath',NS)
  ck(math is not None,'Archived native equation contains OMML')
  tokens=''.join(t.text or '' for t in math.findall('.//m:t',NS))
  ck(tokens in source_tokens,'Archived native math text appears in original Word')

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--write-report',action='store_true');args=parser.parse_args()
 inv=read(ROOT/'originals/inventory.json')
 for f in inv['files']:
  p=safe_path(f['path'],ROOT);ck(sha(p)==f['sha256'],f'Archived-copy hash matches: {f["original_filename"]}')
  ck(p.stat().st_size==f['bytes'],'Source byte count matches')
  if p.suffix in ('.docx','.xlsx'):
   with ZipFile(p) as z:
    ck(not any(n.lower().endswith(('.ttf','.otf','.odttf','.woff','.woff2')) for n in z.namelist()),'Source archive contains no embedded font binaries')
    if 'document_xml_sha256' in f:ck(hashlib.sha256(z.read('word/document.xml')).hexdigest()==f['document_xml_sha256'],'Archived response body XML is byte-identical to upload')
 for p in ROOT.rglob('*.json'):read(p)
 C=ROOT/'cases/C001';manifest=read(C/'manifest.json')
 ck(sorted(p.name for p in (ROOT/'cases').iterdir() if p.is_dir())==['C001'],'Only C001 active case directory')
 paths=set()
 def manifest_paths(x):
  if isinstance(x,dict):
   for v in x.values():manifest_paths(v)
  elif isinstance(x,list):
   for v in x:manifest_paths(v)
  elif isinstance(x,str) and (x.startswith('cases/') or x.startswith('originals/') or x.startswith('criteria/')):paths.add(x)
 manifest_paths(manifest)
 for p in paths:safe_path(p,ROOT)
 pairs=[(C/'documentation/documentation.json','documentation'),*[(C/'tasks'/m/'task.json','task') for m in ['generation','logic']],*[(C/'runs'/f'gpt6_{m}_001/response.json','response') for m in ['generation','logic']],(C/'item-to-be-assessed/items.json','items'),*[(C/'comparison_results'/f'gpt6_{m}_001/comparison_v1.json','comparison') for m in ['generation','logic']]]
 for path,typ in pairs:
  schema=read(ROOT/'schemas'/f'{typ}.schema.json');Draft202012Validator.check_schema(schema)
  errors=list(Draft202012Validator(schema).iter_errors(read(path)))
  ck(not errors, f'Schema valid: {path.relative_to(ROOT)}'+(': '+errors[0].message if errors else ''))
 doc=read(C/'documentation/documentation.json');ddir=C/'documentation';dsource=safe_path(doc['source']['archive_path'],ddir);dxml=word_root(dsource)
 ck(doc.get('editorial_notes')==[],'Trailing editorial audit omitted from processed Documentation')
 ck(not any('EDITORIAL AUDIT NOTE' in str(n.get('text','')) for n in walk(doc)),'No audit text remains in processed document content')
 dp=read(ddir/'provenance.json');count=0
 for loc in dp['sections']:
  node=pointer(doc,loc['main_json_pointer']);original=xml_node(dxml,loc['source']['xpath'])
  ck(visible_text(original)==loc['heading_as_documented'],'Documentation heading matches Word')
 for loc in dp['items']:
  node=pointer(doc,loc['main_json_pointer'])
  src=loc.get('source')
  if not src:continue
  value=plain(node)
  if value is not None:
   ck(value==visible_text(xml_node(dxml,src['xpath'])),'Documentation text/cell matches source Word');count+=1
 ck(count>=50,'Documentation source text checks cover body and table')
 table=next(n for n in walk(doc) if n.get('type')=='table')
 ck(len(table['rows'])==7 and table['columns']==['Property','Symbol','Value'],'Seven data rows and three original columns retained')
 ck(all(len(row)==3 for row in table['rows']),'Documentation table rectangular')
 img=next(n for n in walk(doc) if n.get('type')=='image');impath=safe_path(img['path'],ddir)
 with ZipFile(dsource) as z:ck(impath.read_bytes()==z.read('word/media/image1.png'),'Documentation figure matches original embedded bytes')
 check_math(doc,safe_path(doc['conversion']['math_archive'],ddir),dsource,35)
 ids=[n['id'] for n in walk(doc) if 'id' in n];ck(len(ids)==len(set(ids)),'Unique documentation block IDs')
 for key in ['caption_block_id','image_block_id']:
  for n in walk(doc):
   if key in n:ck(n[key] in ids,'Image/caption link resolves')
 for mode,expected in [('generation',12),('logic',43)]:
  tpath=C/'tasks'/mode/'task.json';t=read(tpath);tp=tpath.parent
  orig=safe_path(t['source']['archive_path'],tp);ck(sha(orig)==t['source']['sha256'],'Task original checksum matches')
  source_paragraphs=extract_source(orig)
  ck(paragraphs(t)==[p['text'] for p in source_paragraphs],mode+': every task paragraph and heading matches uploaded Word')
  ck(len(source_paragraphs)==(47 if mode=='generation' else 37),mode+': task paragraph count retained')
  ck(sha(tp/'prompt.txt')==t['model_input']['sha256'],mode+': model-input hash matches approved export')
  safe_path(t['source']['provenance_file'],tp)
  rpath=C/'runs'/f'gpt6_{mode}_001/response.json';res=read(rpath);rd=rpath.parent
  ro=safe_path(res['source']['archive_path'],rd);ck(res['source']['sha256']==next(f['original_sha256'] for f in inv['files'] if f['original_filename']==res['source']['filename']),'Response uploaded-source checksum retained; archive checksum validated separately')
  ck(res['run_metadata']['original_prompt_file_verified'] is False,'Historical exact prompt correspondence is not fabricated')
  ck(bool(res['source_report_notes']),'Response source-access disclosure retained')
  body_eq=eqs(res['content']);shared_eq=eqs(res['shared_context']);ck(len(body_eq)==(7 if mode=='generation' else 43),'Response C001 native math count retained');ck(len(shared_eq)==(5 if mode=='generation' else 0),'Response shared native math count retained')
  check_math(res,safe_path(res['conversion']['equation_archive'],rd),ro,expected)
  pr=read(rd/'provenance.json');rx=word_root(ro)
  for n in walk(res['content']+res['shared_context']+res['source_report_notes']):
   loc=pr['items'].get(n.get('id',''))
   if loc and n.get('type')=='text':
    value=plain(n);ck(value==visible_text(xml_node(rx,loc['xpath'])),'Response text matches its archived report')
   if loc and n.get('type')=='table':
    tt=xml_node(rx,loc['xpath']);rows=[[visible_text(c) for c in r.findall('w:tc',NS)] for r in tt.findall('w:tr',NS)]
    ck(rows==[n['columns']]+n['rows'],'Response table values match archived report')
 for path,value in expected_views().items():ck(path.exists() and path.read_text(encoding='utf-8')==value,'Generated view matches: '+str(path.relative_to(ROOT)))
 for path,value in expected_exports().items():ck(path.exists() and path.read_text(encoding='utf-8')==value,'Source-cell export matches: '+str(path.relative_to(ROOT)))
 items=read(C/'item-to-be-assessed/items.json')['records'];imap={r['item_id']:r for r in items}
 ck(len(items)==len(imap)==36,'36 unique final items')
 counts=Counter(r['assessment_level'] for r in items);ck(dict(counts)=={'Generation-level':35,'Logic-level':1},'Final-item allocation is 35 Generation plus 1 Logic')
 con=read(C/'item-to-be-assessed/construction.json')['sheets'];ck(len(con['Semantic Chunks']['records'])==17 and len(con['Raw Assessment Items']['records'])==36,'Construction history retains 17 chunks and 36 raw items')
 chunk_ids={x['chunk_id'] for x in con['Semantic Chunks']['records']}
 raw_ids={x['raw_item_id'] for x in con['Raw Assessment Items']['records']}
 for item in items:
  ck(set(re.findall(r'C[0-9]+-CH-[0-9]+',item['source_chunk_ids'])).issubset(chunk_ids),'Final item references existing semantic chunks')
  ck(set(re.findall(r'C[0-9]+-R-[0-9]+',item['related_raw_item_ids'])).issubset(raw_ids),'Final item references existing raw items')
 seen=[]
 for mode in ['generation','logic']:
  cp=C/'comparison_results'/f'gpt6_{mode}_001/comparison_v1.json';comp=read(cp)
  res=read(C/'runs'/f'gpt6_{mode}_001/response.json')
  ck(comp['run_id']==res['response_id']==comp['response_id'],'Comparison refers to existing response ID')
  for row in comp['records']:
   ck(row['item_id'] in imap,'Comparison Item ID resolves');item=imap[row['item_id']]
   for k in ['case_id','case_sections','assessment_item','assessment_level','dimension']:ck(row[k]==item[k],f'Comparison/item metadata agree: {k}')
   seen.append(row['item_id'])
 ck(len(seen)==36 and set(seen)==set(imap),'All 36 items have one supplied comparison; no invented grades')
 # Source literal N.A. remains a string; blank Evidence Flag stays null.
 cmpall=[r for m in ['generation','logic'] for r in read(C/'comparison_results'/f'gpt6_{m}_001/comparison_v1.json')['records']]
 ck(any(r['engineering_impact']=='N.A.' for r in cmpall),'Literal N.A. preserved')
 ck(any(r['evidence_flag'] is None for r in cmpall),'Empty Excel cells preserved as null')
 # Local links in our documentation, including URL-encoded original filenames.
 for p in [ROOT/'README.md',ROOT/'FORMATS.md',ROOT/'RIGHTS.md',ROOT/'PUBLISH.md',C/'README.md',C/'item-to-be-assessed/README.md',*list((ROOT/'criteria').rglob('*.md')),*list((C/'documentation').glob('*.md'))]:
  for target in re.findall(r'(?<!!)\[[^\]\n]*\]\(([^\)]+)\)',p.read_text(encoding='utf-8')):
   if not urlsplit(target).scheme and not target.startswith('#'):
    safe_path(unquote(target.split('#')[0]),p.parent)
 ck(not any(p.suffix.lower() in ['.ttf','.otf','.woff','.woff2'] for p in ROOT.rglob('*') if p.is_file()),'No font files in repository')
 report={'status':'passed','scope':'Packaging/source-fidelity checks, not engineering verification or re-rating.','checks_passed':len(checks),'active_cases':['C001'],'tasks':{'generation':'v7','logic':'v7'},'source_files':len(inv['files']),'documentation':{'native_math_objects':35,'table_data_rows':7,'figures':1,'editorial_audit_note_removed_from_processed_view':True},'responses':{'generation':{'body_math':7,'shared_math':5},'logic':{'body_math':43,'shared_math':0}},'items':{'final':36,'raw':36,'semantic_chunks':17},'comparison_records':{'generation':35,'logic':1},'criteria_sheets':{'dimensions':5,'engineering_impact':2},'limitations':['GitHub repository not created by this package; remote publication requires authenticated write access.','Historical prompt/run and criteria versions not fully verified; Logic prompt checksum mismatch retained.','No engineering recalculation, model calls, or re-scoring.','Original source rights not established for public redistribution.'],'checks':checks}
 if args.write_report:(ROOT/'validation_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(f'PASS: {len(checks)} checks. C001: 2 tasks, 2 responses, 36 items, 36 comparison records.')
if __name__=='__main__':main()
