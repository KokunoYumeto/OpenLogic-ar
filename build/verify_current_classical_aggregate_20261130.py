#!/usr/bin/env python3
"""Independently extract all 722 aggregate ranges and bind compiled projections."""
from pathlib import Path
import argparse,hashlib,json

def sha(b):return hashlib.sha256(b).hexdigest()
def ident(p):
    b=p.read_bytes();return {'path':str(p.resolve()),'bytes':len(b),'sha256':sha(b)}
def require(v,m):
    if not v:raise ValueError(m)
def canonical(v):return (json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--aggregate',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);p.add_argument('--production-gate',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=a.repo.resolve();raw=a.aggregate.read_bytes();d=json.loads(a.receipt.read_text());gate=json.loads(a.production_gate.read_text());require(d['status']=='PASS' and not d['failures'] and gate['status']=='PASS','Aggregate or production gate not passing');require(len(raw)==d['aggregate']['bytes'] and sha(raw)==d['aggregate']['sha256'],'Aggregate identity mismatch')
    stripped={k:v for k,v in d.items() if k!='receipt_integrity'};require(sha(canonical(stripped))==d['receipt_integrity']['canonical_payload_without_this_field_sha256'],'Aggregate canonical receipt integrity mismatch')
    rows=d['bodies'];require([u['id'] for u in rows]==[f'OLP-{n:04d}' for n in range(1,723)],'Aggregate exact ordered unit census differs');ranges=[];facts=[]
    for index,u in enumerate(rows):
        span=u['aggregate_byte_range'];start=span['start'];end=span['end_exclusive'];require(0<=start<=end<=len(raw),'Out-of-bound aggregate range');body=raw[start:end];target=r/u['compiled']['path'];author=r/u['authoritative']['path'];require(body==target.read_bytes(),'Extracted presentation bytes differ: '+u['id']);require(len(body)==u['compiled']['bytes'] and sha(body)==u['compiled']['sha256'],'Presentation receipt binding differs: '+u['id']);require(len(author.read_bytes())==u['authoritative']['bytes'] and sha(author.read_bytes())==u['authoritative']['sha256'],'Authoritative source receipt binding differs: '+u['id']);require(u['partition']==('reader' if index<642 else 'closure'),'Partition mismatch');ranges.append((start,end));facts.append({'id':u['id'],'partition':u['partition'],'compiled':u['compiled'],'authoritative':u['authoritative'],'aggregate_byte_range':span,'exact_extraction':True})
    require(all(a[1]<=b[0] for a,b in zip(ranges,ranges[1:])),'Aggregate unit ranges overlap/out of order')
    masters=[]
    for component in ['reader_642','closure_80']:
        for kind in ['master','entrypoint_wrapper']:
            x=d['masters'][component][kind];span=x['aggregate_byte_range'];part=raw[span['start']:span['end_exclusive']];require(part==(r/x['path']).read_bytes() and sha(part)==x['sha256'],'Extracted canonical driver mismatch');masters.append({'component':component,'kind':kind,'source':x['path'],'exact_extraction':True})
    require(d['reconstruction']['one_pass_tex_master_claimed'] is False,'Incorrect one-pass aggregate claim')
    result={'schema':'openlogic-current-classical-cumulative-projection-validation-20261130-v1','status':'PASS','aggregate':ident(a.aggregate),'receipt':ident(a.receipt),'production_gate':ident(a.production_gate),'scope':'Every aggregate body and canonical driver is extracted byte-for-byte and equals the current exact source used by the separately compiled, converged reader/closure projections. The archival aggregate is not claimed to compile as a single TeX job.','units':722,'reader_units':642,'closure_units':80,'canonical_projections_compiled':{'reader':gate['reader']['pdf'],'closure':gate['closure']['pdf']},'master_checks':masters,'body_checks':facts};a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'PASS','units':722,'master_ranges':len(masters)}))
if __name__=='__main__':main()
