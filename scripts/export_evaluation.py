#!/usr/bin/env python3
"""Export supplied XLSX cells to C001 records / full criteria Markdown.

No spreadsheet is edited, recalculated, re-rated, or rewritten. A small standard-
library OOXML reader preserves literal strings (including N.A.), cached scalars,
empty cells, source row numbers, and source column labels. Unsupported formula
cells in record data fail closed. The original workbook remains authoritative.
Usage: python scripts/export_evaluation.py [--check]
"""
from pathlib import Path
from zipfile import ZipFile
import argparse, hashlib, json, os, re, posixpath
import xml.etree.ElementTree as ET
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main','r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def loads(path):return json.loads(path.read_text(encoding='utf-8'))
def jtext(obj):return json.dumps(obj,ensure_ascii=False,indent=2,allow_nan=False)+'\n'
def rel(path,base):return Path(os.path.relpath(path,base)).as_posix()
def coln(s):
 n=0
 for c in s:n=n*26+ord(c)-64
 return n

def workbook(path):
 """Return actual stored values plus formula and merged-cell metadata."""
 with ZipFile(path) as z:
  ss=[]
  if 'xl/sharedStrings.xml' in z.namelist():
   for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',NS):
    ss.append(''.join(x.text or '' for x in si.findall('.//s:t',NS)))
  links={x.get('Id'):x.get('Target') for x in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
  result={}
  for sh in ET.fromstring(z.read('xl/workbook.xml')).findall('s:sheets/s:sheet',NS):
   target=links[sh.get('{'+NS['r']+'}id')]
   target=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target)
   xml=ET.fromstring(z.read(target)); cells={}; formulas={};nr=nc=0
   for c in xml.findall('s:sheetData/s:row/s:c',NS):
    address=c.get('r'); match=re.fullmatch(r'([A-Z]+)(\d+)',address)
    if not match:raise ValueError('Invalid cell address '+str(address))
    ri,ci=int(match[2]),coln(match[1]);nr=max(nr,ri);nc=max(nc,ci)
    typ=c.get('t');v=c.find('s:v',NS);raw=v.text if v is not None else None
    f=c.find('s:f',NS)
    if f is not None:formulas[address]={'formula':f.text or '', 'attributes':dict(f.attrib)}
    if typ=='inlineStr':value=''.join(t.text or '' for t in c.findall('s:is//s:t',NS))
    elif typ=='s':value=ss[int(raw)] if raw is not None else None
    elif typ=='b':value=raw=='1'
    elif typ=='e':raise ValueError(f'Excel error in {sh.get("name")}!{address}: {raw}')
    elif typ in ('str','d'):value=raw
    elif raw is None:value=None
    elif re.fullmatch(r'-?\d+',raw):value=int(raw)
    else:value=float(raw)
    cells[address]=value
   rows=[[None]*nc for _ in range(nr)]
   for a,v in cells.items():
    m=re.fullmatch(r'([A-Z]+)(\d+)',a);rows[int(m[2])-1][coln(m[1])-1]=v
   result[sh.get('name')]={'rows':rows,'cells':cells,'formulas':formulas,'merges':[x.get('ref') for x in xml.findall('s:mergeCells/s:mergeCell',NS)]}
 return result

def records(sheet,header_row,names,case_id='C001'):
 rows=sheet['rows'];headers=rows[header_row-1][:len(names)]
 if any(x is None for x in headers) or len(headers)!=len(names):raise ValueError('Missing source headers')
 data=[]
 for rownum,row in enumerate(rows[header_row:],header_row+1):
  if row[0]!=case_id:continue
  if any(re.search(r'\d+$',a)[0]==str(rownum) for a in sheet['formulas']):
   raise ValueError('Formula in record row; explicit handling needed')
  if len(row)<len(names):row=row+[None]*(len(names)-len(row))
  item={k:v for k,v in zip(names,row[:len(names)])};item['_source_row']=rownum;data.append(item)
 return dict(zip(names,headers)),data

ITEM_NAMES=['case_id','source_chunk_ids','related_raw_item_ids','item_id','case_sections','assessment_item','assessment_level','dimension','gold_answer']
RAW_NAMES=['case_id','raw_item_id','source_chunk_ids','case_section','assessment_item','assessment_level','preliminary_dimension','gold_answer_candidate','required_reference_candidate','rationale']
CHUNK_NAMES=['case_id','chunk_id','case_section','reference_source','content','chunk_type','evidence_role']
CMP_NAMES=['case_id','item_id','case_sections','assessment_level','dimension','assessment_item','gold_answer','llm_answer_evidence','score','accuracy_counted','marking_reason','engineering_impact','engineering_impact_reason','reviewer_note','evidence_flag']

def md_escape(s):
 s=str(s).replace('\\','\\\\').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
 for ch in ('`','*','_','[',']'):s=s.replace(ch,'\\'+ch)
 s=re.sub(r'(?m)^(\d+)\.(?=\s)',r'\1\\.',s)
 return s

def criteria_md(path,title,sheets,outfile):
 """Every nonempty cell is represented, in source sheet/row/column order."""
 out=[f'# {title}','',f'Source: [{path.name}]({quote(rel(path,outfile.parent), safe='/')}).', '',
 'Version `v1` identifies this supplied-file snapshot, not a verified historical scoring version. All definitions, examples and decision rules are retained. Original labels and examples are not corrected or reconciled.', '']
 for sheet in sheets:
  vals=sheets[sheet]['rows']
  for r,row in enumerate(vals,1):
   nonempty=[(i,v) for i,v in enumerate(row) if v is not None and v!='']
   if not nonempty:continue
   out.append(f'<!-- Source sheet: {sheet}; row: {r} -->')
   if len(nonempty)==1:
    c,v=nonempty[0]
    out.append(('## ' if r==1 else '### ' if len(str(v))<100 and '\n' not in str(v) else '')+md_escape(v))
    out.append('')
   elif r==3:
    # Keep actual column labels visible rather than infer their meaning.
    out.extend([' | '.join(md_escape(v) for _,v in nonempty),''])
   else:
    c0,v0=nonempty[0];out.extend(['### '+md_escape(v0),''])
    for c,v in nonempty[1:]:
     label='Details' if c==1 else 'Examples / outcomes' if c==2 else f'Column {c+1}'
     out.extend([f'**{label}**  ',f'<!-- Source cell: {sheet}!{chr(65+c)}{r} -->',md_escape(v),''])
 return '\n'.join(out).rstrip()+'\n'

def expected_exports():
 C=ROOT/'cases/C001';out={}
 src=ROOT/'originals/item-to-be-assessed/C001_Assessment_List_Confirmed(1).xlsx';w=workbook(src)
 final='Final Assessment Item List';names,recs=records(w[final],6,ITEM_NAMES)
 dest=C/'item-to-be-assessed/items.json'
 out[dest]=jtext({'schema_name':'acc.assessment_items','schema_version':'1.0.0','case_id':'C001','source':{'path':rel(src,dest.parent),'sha256':sha(src),'sheet':final,'header_row':6},'field_map':names,'records':recs})
 construction={}
 for label,keys in [('Semantic Chunks',CHUNK_NAMES),('Raw Assessment Items',RAW_NAMES)]:
  fmap,rr=records(w[label],6,keys)
  construction[label]={'field_map':fmap,'records':rr,'source_preamble_cells':{a:v for a,v in w[label]['cells'].items() if int(re.search(r'\d+$',a)[0])<6 and v is not None},'source_preamble_formulas':{a:v for a,v in w[label]['formulas'].items() if int(re.search(r'\d+$',a)[0])<6}}
 dest=C/'item-to-be-assessed/construction.json'
 out[dest]=jtext({'case_id':'C001','source':{'path':rel(src,dest.parent),'sha256':sha(src)},'purpose':'Source-faithful item construction history; not additional final assessment items.','sheets':construction})
 src=ROOT/'originals/comparison_results/GPT 6 comparison.xlsx';w=workbook(src);sheet='Comparison List'
 fmap,rr=records(w[sheet],1,CMP_NAMES)
 for mode in ['generation','logic']:
  run_id=f'C001-gpt6-{mode}-001'; dest=C/'comparison_results'/f'gpt6_{mode}_001/comparison_v1.json'
  selected=[r for r in rr if r['assessment_level'].lower()==mode+'-level']
  out[dest]=jtext({'schema_name':'acc.comparison_results','schema_version':'1.0.0','case_id':'C001','comparison_version':'v1','run_id':run_id,'response_id':run_id,'task_level':mode,'source':{'path':rel(src,dest.parent),'sha256':sha(src),'sheet':sheet,'header_row':1},'association':{'basis':'Supplied filename/model label, Case ID and Assessment Level; not an exact API-run identifier in the source workbook.','historical_run_link_verified':False,'criteria_snapshot':'v1','historical_criteria_version_verified':False},'field_map':fmap,'records':selected})
 for filename,title,target in [('5D(1).xlsx','Dimension definitions','dimensions.md'),('4EI(1).xlsx','Engineering impact definitions','engineering_impact.md')]:
  src=ROOT/'originals/criteria'/filename;dest=ROOT/'criteria/v1'/target
  out[dest]=criteria_md(src,title,workbook(src),dest)
 return out

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check',action='store_true');args=p.parse_args()
 errors=[]
 for path,value in expected_exports().items():
  if args.check:
   if not path.exists() or path.read_text(encoding='utf-8')!=value:errors.append(str(path.relative_to(ROOT)))
  else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(value,encoding='utf-8')
 if errors:raise SystemExit('Exports differ from source cells: '+', '.join(errors))
 print('Evaluation and criteria exports '+('match the source workbooks.' if args.check else 'written.'))
if __name__=='__main__':main()
