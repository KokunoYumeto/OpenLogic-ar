#!/usr/bin/env python3
"""Create and read-back verify the rebuildable current source bundle.

The member table excludes only itself. No attached archive, old reader PDF,
old cumulative duplicate, downloaded tool executable, or engine cache is added.
Exact predecessor authorities needed by retained validators are included and
clearly distinguished from current acceptance evidence.
"""
from pathlib import Path
import argparse, hashlib, json, shutil, zipfile

def ident(path,name=None):
    b=path.read_bytes();return {'path':name or str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def tree(items):
    h=hashlib.sha256()
    for name,data in sorted(items.items()):
        p=name.encode();h.update(len(p).to_bytes(8,'big'));h.update(p);h.update(len(data).to_bytes(8,'big'));h.update(data)
    return h.hexdigest()
def require(v,m):
    if not v:raise ValueError(m)

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--cumulative',type=Path,required=True);p.add_argument('--aggregate-receipt',type=Path,required=True);p.add_argument('--current-evidence-dir',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--manifest-output',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);a=p.parse_args();r=a.repo.resolve()
    for x in [a.output,a.manifest_output,a.receipt]:require(not x.exists(),'Refusing output overwrite: '+str(x))
    original=json.loads((r/'SOURCE_BUNDLE_MANIFEST.json').read_text());paths={}
    # Preserve the original declared authorities, not an indiscriminate history tree.
    for x in original['members']:
        rel=x['path']
        if rel.startswith('evidence/') and 'editable-source-deliverables-20260925-v4/' not in rel:paths[rel]=r/rel
    for folder in ['source','build','00_control']:
        for f in (r/folder).rglob('*'):
            if f.is_file() and '__pycache__' not in f.parts and f.suffix not in ['.pyc','.log','.aux','.toc','.out','.synctex','.gz','.pdf']:
                paths[f.relative_to(r).as_posix()]=f
    for f in (r/'evidence/classical/source-update-20261130').rglob('*'):
        if f.is_file() and f.suffix in ['.json','.md','.tsv','.txt']:paths[f.relative_to(r).as_posix()]=f
    for f in a.current_evidence_dir.resolve().rglob('*'):
        if f.is_file() and f.suffix in ['.json','.md','.tsv','.txt']:
            require(f.is_relative_to(r),'Current bundle evidence must be repository relative');paths[f.relative_to(r).as_posix()]=f
    for rel in ['LICENSE.md','README_BUILD_AR.md']:
        paths[rel]=r/rel
    # The graph successor explicitly binds these predecessors; retain their small
    # ordered inventories but omit the obsolete aggregate/cumulative deliverables.
    for role,n in [('reader',642),('closure',80)]:
        rel=f'evidence/editable-source-deliverables-20260925-v4/classical-eastern-rtl-{role}-{n}.graph.json';paths[rel]=r/rel
    current_name='00-CLASSICAL-02_OPENLOGIC_ar_R3_CUMULATIVE.tex';paths[current_name]=a.cumulative.resolve()
    require(a.aggregate_receipt.resolve().is_relative_to(r),'Aggregate receipt must be repository relative');agg_rel=a.aggregate_receipt.resolve().relative_to(r).as_posix();paths[agg_rel]=a.aggregate_receipt.resolve()
    members={name:path.read_bytes() for name,path in paths.items()};rows=[{'path':name,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()} for name,data in sorted(members.items())]
    mat=json.loads((r/'evidence/classical/NOTATION_MATERIALIZATION_RECEIPT.json').read_text());manifest={
      'schema':'openlogic-arabic-complete-source-bundle-v1','status':'PASS','profile':'classical','reader_id':'classical-eastern-rtl','arabic_label':'الصياغة العربية التراثية بالترميز الشرقي والعرض اليميني',
      'ai_provenance':{'disclosure':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.','scope':'Current build, finite runtime layout/notation repairs, deterministic verification and packaging; no comprehensive human Arabic review.'},
      'coverage':{'reader_units':642,'closure_units':80,'total_units':722,'compiled_body_files':722,'separate_authoritative_body_files':722,'msa_comparison_body_files':722,'first_id':'OLP-0001','last_id':'OLP-0722'},
      'authorities':{'source_reconciliation':ident(r/'evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json','evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json'),'classical_materialization':ident(r/'evidence/classical/NOTATION_MATERIALIZATION_RECEIPT.json','evidence/classical/NOTATION_MATERIALIZATION_RECEIPT.json'),'classical_source_tree_sha256':mat['source_tree_sha256'],'classical_presentation_tree_sha256':mat['presentation_tree_sha256'],'source_successor':ident(r/'evidence/classical/source-update-20261130/ENGLISH_SYNC_SUCCESSOR_LEDGER.json','evidence/classical/source-update-20261130/ENGLISH_SYNC_SUCCESSOR_LEDGER.json')},
      'direct_tex_member':ident(a.cumulative,current_name),'aggregate_receipt_member':ident(a.aggregate_receipt,agg_rel),'build_instructions':'README_BUILD_AR.md','graph_inventories':[x for x in rows if x['path'].endswith('.graph.json') and 'current-' in x['path']],
      'evidence_policy':'Necessary unchanged source dependencies and exact successor/predecessor authorities for rebuild and strict validators; no original attached archives/readers/obsolete aggregate duplicates or downloaded third-party executables.',
      'cache_members':0,'member_manifest_excludes_only_itself':True,'members_without_manifest':len(rows),'members':rows,'tree_without_manifest_sha256':tree(members),
      'successor':{'schema':'openlogic-source-bundle-successor-20261130-v1','predecessor_manifest':ident(r/'evidence/classical/source-update-20261130/PREDECESSOR_SOURCE_BUNDLE_MANIFEST_20260925.json','evidence/classical/source-update-20261130/PREDECESSOR_SOURCE_BUNDLE_MANIFEST_20260925.json'),'aggregate_kind':'Exact editable 722-unit archival aggregate; reconstruct its canonical reader/closure projections with the bound recipe. It is not a one-pass TeX master.'}}
    manifest_bytes=(json.dumps(manifest,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode();a.manifest_output.parent.mkdir(parents=True,exist_ok=True);a.manifest_output.write_bytes(manifest_bytes);members['SOURCE_BUNDLE_MANIFEST.json']=manifest_bytes
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(a.output,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(members.items()):
            info=zipfile.ZipInfo(name,date_time=(2026,11,30,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16;z.writestr(info,data,compresslevel=9)
    with zipfile.ZipFile(a.output) as z:
        require(z.testzip() is None,'ZIP CRC validation failed');require(len(z.namelist())==len(set(z.namelist()))==len(members),'ZIP membership mismatch');readback={name:z.read(name) for name in z.namelist()};require(readback==members,'ZIP exact byte readback mismatch');require(tree({k:v for k,v in readback.items() if k!='SOURCE_BUNDLE_MANIFEST.json'})==manifest['tree_without_manifest_sha256'],'ZIP tree hash mismatch')
    result={'schema':'openlogic-current-classical-source-package-validation-20261130-v1','status':'PASS','zip':ident(a.output),'manifest':ident(a.manifest_output),'members':len(members),'tree_without_manifest_sha256':manifest['tree_without_manifest_sha256'],'exact_member_byte_readback':True,'crc_check':True,'duplicate_names':0,'scope':'Rebuildable members and exact canonical projection sources verified; no claim of a separate full rebuild from the ZIP in this receipt.'};a.receipt.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
