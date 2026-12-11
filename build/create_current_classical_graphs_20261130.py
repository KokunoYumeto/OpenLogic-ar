#!/usr/bin/env python3
"""Bind the unchanged ordered 642/80 graph census to verified current inputs."""

def _olp_live_path(base, *parts):
    """Resolve edition-relative inputs after the audited locale migration."""
    import json as _olp_json
    from pathlib import Path as _olp_Path
    relative = _olp_Path(*parts).as_posix()
    mapping = _olp_json.loads((base / 'LIVE_PATH_MAP.json').read_text(encoding='utf-8'))
    destination = mapping['relative_files'].get(relative)
    if destination is None:
        destination = relative
        for old, new in sorted(mapping['relative_directories'].items(), key=lambda item: len(item[0]), reverse=True):
            if relative == old or relative.startswith(old + '/'):
                destination = new + relative[len(old):]
                break
    return base / destination

from pathlib import Path
import argparse, hashlib, json
from verify_classical_reader_routing import verify, recorder_inputs
from assemble_complete_722_tex import _dependency_scope

def ident(p, repo):
    b=p.read_bytes()
    return {'path':p.resolve().relative_to(repo).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--reader-fls',type=Path,required=True);p.add_argument('--closure-fls',type=Path,required=True);p.add_argument('--output-dir',type=Path,required=True);a=p.parse_args()
    r=a.repo.resolve();out=a.output_dir.resolve();out.mkdir(parents=True,exist_ok=True);loc=r;mat=r/'evidence/classical/NOTATION_MATERIALIZATION_RECEIPT.json';rec=r/'evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json'
    routing=verify(r,loc,a.reader_fls,a.closure_fls,mat)
    for role,fls,n in [('reader',a.reader_fls,642),('closure',a.closure_fls,80)]:
        old=r/f'evidence/editable-source-deliverables-20260925-v4/classical-eastern-rtl-{role}-{n}.graph.json';prior=json.loads(old.read_text());d={k:v for k,v in prior.items() if k not in ['units','dependencies']}
        d.update(master=ident(r/prior['master']['path'],r),wrapper=ident(r/prior['wrapper']['path'],r),reconciliation=ident(rec,r),presentation_mapping=ident(mat,r))
        d['units']=[{**ident(r/u['path'],r),'id':u['id'],'source_path':u['source_path']} for u in prior['units']]
        deps={r/x['path'] for x in prior['dependencies']};transient=[]
        for x in recorder_inputs(fls,loc):
            if x==_olp_live_path(r, 'tempfile.cff') and not x.exists():
                transient.append({'recorder_name':'tempfile.cff','classification':'Inferred engine-generated temporary CFF font-subset input, not a source dependency','evidence':'The completed engine recorder lists tempfile.cff only at final font embedding; the executable contains adjacent tempfile and ile.cff string fragments. No supplied TeX/Lua source references this name, and it does not survive the run. The original OpenType inputs are independently pinned and all final PDF font programs are embedded and checked. Only this exact transient pathname is excluded.'});continue
            if x.is_relative_to(r) and _dependency_scope('classical-eastern-rtl',x.relative_to(r).as_posix()) is not None:deps.add(x)
        # Lua callbacks are loaded with dofile and need not appear in TeX's recorder.
        deps.update(loc.glob('open-logic-*.lua'));deps.update(loc.glob('open-logic-*.tex'))
        deps={x for x in deps if _dependency_scope('classical-eastern-rtl',x.relative_to(r).as_posix()) is not None}
        d['dependencies']=[ident(x,r) for x in sorted(deps,key=lambda x:x.relative_to(r).as_posix())]
        d['successor']={'schema':'openlogic-current-classical-graph-successor-20261130-v1','predecessor':ident(old,r),'ordering':'Exact predecessor graph unit order retained; current body identities validated by the unchanged recorder routing verifier.','routing_receipt':routing,'runtime_inputs':'Includes exact Lua callback and TeX implementation files even where recorder does not list dofile inputs.','runtime_generated_recorder_entries':transient}
        target=out/f'classical-eastern-rtl-{role}-{n}.graph.json'
        if target.exists():raise ValueError('Refusing graph overwrite: '+str(target))
        target.write_text(json.dumps(d,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'PASS','reader_units':642,'closure_units':80,'output':str(out)}))
if __name__=='__main__':main()
