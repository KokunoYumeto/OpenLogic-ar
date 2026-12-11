#!/usr/bin/env python3
"""Map the 722 exact source identities to component/assembled PDF pages.

SyncTeX input tags are resolved to current presentation files. Node records,
not page-number guesses, establish page membership. Changed-unit pages are a
conservative superset for visual reading; no semantic/visual claim is made.
"""
from pathlib import Path
import argparse,base64,csv,gzip,hashlib,json,re
from pypdf import PdfReader

def identity(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load_sync(p,root,offset):
 with gzip.open(p,'rt',encoding='utf8') as f:s=f.read()
 tags={k:Path(v).resolve() for k,v in re.findall(r'^Input:(\d+):(.+)$',s,re.M)};page=None;units={}
 for line in s.splitlines():
  m=re.match(r'^\{(\d+)$',line)
  if m:page=int(m[1])+offset;continue
  m=re.match(r'^[\[\(vhxrgk$](\d+),(\d+)[:;]',line)
  if not m or page is None or m[1] not in tags:continue
  q=tags[m[1]]
  if not q.is_relative_to(root):continue
  entry=units.setdefault(q,{});entry.setdefault(int(m[2]),set()).add(page)
 return units

def deferred_owners(log,pdf,offset,prefixes):
 reader=PdfReader(str(pdf),strict=True);destinations=reader.named_destinations;owners={};facts=[]
 for prefix,anchor,number in re.findall(r'^OL-DEFERRED-OWNER=([^;\r\n]+);anchor=([^;\r\n]+);number=([^\r\n]+)',log.read_text(errors='strict'),re.M):
  if anchor not in destinations:raise ValueError('Deferred exercise destination missing: '+anchor)
  page=reader.get_destination_page_number(destinations[anchor])+1+offset
  ids=prefixes.get(prefix,[])
  if not ids:raise ValueError('Deferred source owner prefix missing: '+prefix)
  for uid in ids:owners.setdefault(uid,set()).add(page)
  facts.append({'source_owner_prefix':prefix,'source_units':ids,'destination':anchor,'printed_exercise_number':number,'assembled_start_page':page})
 return owners,facts

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--reader-synctex',type=Path,required=True);p.add_argument('--closure-synctex',type=Path);p.add_argument('--reader-pages',type=int,required=True);p.add_argument('--reader-log',type=Path);p.add_argument('--reader-pdf',type=Path);p.add_argument('--closure-log',type=Path);p.add_argument('--closure-pdf',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=a.repo.resolve();root=(r/'content').resolve()
 ledger=json.loads((r/'evidence/classical/source-update-20261130/ENGLISH_SYNC_SUCCESSOR_LEDGER.json').read_text());maps=load_sync(a.reader_synctex,root,0)
 if a.closure_synctex:
  more=load_sync(a.closure_synctex,root,a.reader_pages)
  assert not(set(maps)&set(more)), 'component input overlap'
  maps.update(more)
 prefixes={}
 for u in ledger['units']:
  for triple in re.findall(r'\\olfileid(?:\[[^\]\r\n]*\])?\{([^{}]+)\}\{([^{}]+)\}\{([^{}]+)\}',(r/u['path']).read_text()):
   prefixes.setdefault(':'.join(triple),[]).append(u['id'])
 deferred={};deferred_facts=[]
 for log,pdf,offset in [(a.reader_log,a.reader_pdf,0),(a.closure_log,a.closure_pdf,a.reader_pages)]:
  if bool(log)!=bool(pdf):raise ValueError('Deferred map requires both exact log and PDF')
  if log:
   active_prefixes={key:[uid for uid in ids if (int(uid[4:])<=642)==(offset==0)] for key,ids in prefixes.items()}
   own,facts=deferred_owners(log,pdf,offset,active_prefixes);deferred_facts+=facts
   for uid,pages in own.items():deferred.setdefault(uid,set()).update(pages)
 rows=[]
 for u in ledger['units']:
  q=root/u['source_path'].removeprefix('content/');byline=maps.get(q.resolve(),{});pages=sorted(set().union(*byline.values())) if byline else []
  raw=(r/u['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==u['successor']['sha256'];intervals=[];candidate=set()
  for e in u['edits']:
   start=e['successor_start'];new=base64.b64decode(e['after_base64']);lo=raw[:start].count(b'\n')+1;hi=raw[:start+len(new)].count(b'\n')+1;intervals.append([lo,hi])
   exact=set().union(*(pg for ln,pg in byline.items() if lo<=ln<=hi)) if byline else set()
   if not exact and byline:
    near=sorted(byline,key=lambda ln:min(abs(ln-lo),abs(ln-hi)))[:2]
    exact=set().union(*(byline[ln] for ln in near))
   candidate.update(exact)
  deferred_pages=sorted(deferred.get(u['id'],set()));body_pages=pages;pages=sorted(set(pages)|set(deferred_pages));candidate.update(deferred_pages)
  rows.append({'unit':u['id'],'source_path':u['path'],'source_identity':u['successor'],'presentation_path':str(q.relative_to(r)),'presentation_identity':identity(q),'changed':u['changed'],'component':'reader' if int(u['id'][4:])<=642 else 'closure','pages':pages,'body_synctex_pages':body_pages,'deferred_exercise_start_pages':deferred_pages,'changed_source_line_ranges':intervals,'candidate_changed_pages':sorted(candidate),'review_scope':'Read all listed pages for changed units. Deferred ownership uses each actual exercise destination at its start; continued exercise pages must also be read. Complete final-page visual review is separately required. Candidate pages are navigation, not a semantic-review claim.'})
 components={}
 for role,pdf in [('reader',a.reader_pdf),('closure',a.closure_pdf)]:
  if pdf:components[role]={**identity(pdf),'pages':len(PdfReader(str(pdf),strict=True).pages)}
 if a.reader_pdf and components['reader']['pages']!=a.reader_pages:raise ValueError('Reader offset/pagecount mismatch')
 out={'schema':'openlogic-synctex-unit-page-map-20261130-v2','version':2,'components':components,'reader_pages':a.reader_pages,'synctex':[identity(a.reader_synctex)]+([identity(a.closure_synctex)] if a.closure_synctex else []),'deferred_inputs':[identity(v) for v in [a.reader_log,a.reader_pdf,a.closure_log,a.closure_pdf] if v],'deferred_exercises':deferred_facts,'units':rows,'changed_units':sum(x['changed'] for x in rows),'changed_unit_pages':sorted(set(p for x in rows if x['changed'] for p in x['pages']))}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 with a.output.with_suffix('.tsv').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['unit','changed','component','source_path','pages','candidate_changed_pages'])
  for x in rows:w.writerow([x['unit'],str(x['changed']).lower(),x['component'],x['source_path'],','.join(map(str,x['pages'])),','.join(map(str,x['candidate_changed_pages']))])
 print(json.dumps({'status':'PASS','units':len(rows),'mapped_units':sum(bool(x['pages']) for x in rows),'changed_unit_pages':len(out['changed_unit_pages'])}))
if __name__=='__main__':main()
