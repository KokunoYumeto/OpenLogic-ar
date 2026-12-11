#!/usr/bin/env python3
"""Admit exact current component identities to the unchanged strict repair core.

No geometric algorithm, semantic check or unknown-rectangle rejection is
relaxed. New layouts must have an explicit SHA-bound successor admission and
finite glyph-witness spans; arbitrary new PDFs are rejected.
"""
from pathlib import Path
import argparse,hashlib,json,sys
import repair_rtl_link_rects_letter_ar as original

PINS={'build/repair_rtl_link_rects_letter_ar.py':'e1859e2b104f8a0db448b7c412582c4358bbde3fd8ab773ca3cf45ab89bf5fb3','build/repair_rtl_link_rects_ar.py':'62625ef090d431967c4476c3f11d20c79b9756916a91d33f4cb3c9fed9e57f27'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(x,msg):
 if not x:raise ValueError(msg)
def run(repo,component,input_path,output,receipt,admission):
 repo=repo.resolve();input_path=input_path.resolve();d=json.loads(admission.read_text());require(d['schema']=='openlogic-current-classical-link-admission-20261130-v1' and d['status']=='PASS','Unaccepted link admission')
 for rel,digest in PINS.items():require(sha(repo/rel)==digest,'Original strict repair implementation changed: '+rel)
 role='supplement' if component in ['closure','supplement'] else 'reader';c=d['components'][role];require(sha(input_path)==c['input']['sha256'] and input_path.stat().st_size==c['input']['bytes'],'Current raw PDF identity not admitted');require(original.document_role(input_path)==role,'Raw component filename/role mismatch')
 require(not output.exists() and not receipt.exists(),'Refusing to overwrite an existing repair output/receipt')
 original.EXPECTED_COUNTS={k:v['expected_malformed_count'] for k,v in d['components'].items()}
 original.AUDITED_SPANS=tuple(s for v in d['components'].values() for s in v['audited_spans'])
 original.AUDITED_VALID_WIDTH_COLLISIONS=tuple(s for v in d['components'].values() for s in v['valid_width_collisions'])
 original.run(input_path,output,receipt,False)
 result=json.loads(receipt.read_text());require(result['input_sha256'].lower()==c['input']['sha256'].lower(),'Repair receipt input identity mismatch');require(result['pages']==c['pages'],'Repair page-count mismatch');require(result['audited_span_count']==len(c['audited_spans']),'Not every exact successor span was witnessed')
 result['current_successor_admission']={'path':str(admission.resolve()),'sha256':sha(admission),'bytes':admission.stat().st_size,'schema':d['schema'],'original_implementation_pins':PINS,'scope':'Exact current raw identity and finite rectangle/glyph admissions; original scan, inference and preservation validators unchanged'}
 receipt.write_text(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS','component':role,'rectangles':result['malformed_link_rectangles'],'output_sha256':sha(output),'receipt_sha256':sha(receipt)}))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--component',choices=['reader','closure','supplement'],required=True);p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);p.add_argument('--admission',type=Path);a=p.parse_args();run(a.repo,a.component,a.input,a.output,a.receipt,a.admission or a.repo/'evidence/classical/source-update-20261130/CURRENT_LINK_ADMISSION.json')
