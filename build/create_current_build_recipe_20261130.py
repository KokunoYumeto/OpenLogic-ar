#!/usr/bin/env python3
"""Capture the exact accepted current build dependencies without overwriting."""
from pathlib import Path
import argparse,hashlib,json

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--production-gate',type=Path,required=True);p.add_argument('--link-admission',type=Path,required=True);a=p.parse_args();r=a.repo.resolve()
 gate=json.loads(a.production_gate.read_text());admission=json.loads(a.link_admission.read_text())
 if gate['status']!='PASS' or admission['status']!='PASS':raise ValueError('Unaccepted current production/link gate')
 out=r/'evidence/classical/source-update-20261130/CURRENT_BUILD_RECIPE.json'
 if out.exists():raise ValueError('Refusing recipe overwrite; preserve it as an explicit predecessor first')
 def ident(p):
  b=p.read_bytes();return {'path':p.resolve().relative_to(r).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 paths=set(r.joinpath('build').rglob('*.py'))|set(r.joinpath('build').rglob('*.ps1'))|set(r.joinpath('build').rglob('*.cs'))
 paths|=set((r).glob('open-logic-*.tex'))|set((r).glob('open-logic-*.lua'))
 paths|=set((r/'evidence/classical/source-update-20261130').glob('*.json'))
 paths|={a.production_gate.resolve(),a.link_admission.resolve(),r/'README_BUILD_AR.md',r/'source/locale/ar-classical/PROVENANCE_20261130.txt'}
 d={'schema':'openlogic-current-classical-build-recipe-20261130-v1','status':'PASS','ai_provenance':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.','entrypoint':'build/BUILD_CLASSICAL_PORTABLE_20261130.py','engine':'LuaHBTeX1.18.0; accepted exact environment/dependencies in production gate and paired runtime receipt','components':{'reader':gate['reader']['pdf'],'closure':gate['closure']['pdf']},'production_gate':ident(a.production_gate.resolve()),'current_link_admission':ident(a.link_admission.resolve()),'order':['Verify exact source succession and original overlay successor','Verify reversible notation materialization','Compile canonical reader, BibTeX, then byte-stable convergence','Compile canonical closure to byte-stable convergence','Fresh paired runtime fixture and production closure gate','Unchanged strict link repair with exact current admissions','Unchanged complete PDF assembler','Exact aggregate extraction/projection validation','Complete page-image acceptance and assembled pixel identity','Exact source ZIP manifest and byte readback'],'dependencies':[ident(x) for x in sorted(paths,key=str)],'historical_boundary':'Original historical v7 closure remains unavailable. The current explicit gate proves its stated current scope without claiming a v7 result.','platform_boundary':'POSIX execution guard and aggregate commit use advisory locks and exact descriptor/path/readback checks, without claiming Windows non-delete-sharing semantics.'}
 out.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'PASS','dependencies':len(paths),'recipe':str(out)}))
if __name__=='__main__':main()
