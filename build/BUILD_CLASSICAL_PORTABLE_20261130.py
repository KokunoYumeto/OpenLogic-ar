#!/usr/bin/env python3
"""Rebuild the canonical two-component Classical edition under an exclusive guard.

The original Windows wrapper and validators remain available. This explicitly
POSIX successor uses the same canonical LuaLaTeX component drivers, BibTeX,
stable auxiliary convergence, exact source admissions and unchanged PDF merge.
An altered engine/profile/PDF requires a separately audited link admission;
this driver never invents new geometric exemptions to obtain a passing build.
"""
from pathlib import Path
import argparse, datetime, hashlib, json, os, shutil, subprocess, sys

READER='open-logic-complete-ar-classical-eastern-rtl'
CLOSURE='open-logic-closure-supplement-ar-classical-eastern-rtl'
LINKED_READER='OPENLOGIC_ar_CLASSICAL_LINKED_READER_642_UNITS_EASTERN_ARABIC_RTL_OLP-0722.pdf'
LINKED_CLOSURE='OPENLOGIC_ar_CLASSICAL_CLOSURE_SUPPLEMENT_80_UNITS_EASTERN_ARABIC_RTL_OLP-0722.pdf'

def identity(p):
    b=p.read_bytes();return {'path':str(p.resolve()),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--output-dir',type=Path,required=True);p.add_argument('--reader-snapshot',type=Path);p.add_argument('--closure-snapshot',type=Path);p.add_argument('--probe-root',type=Path);p.add_argument('--link-admission',type=Path);a=p.parse_args();repo=a.repo.resolve();out=a.output_dir.resolve()
    if out.exists():raise ValueError('Output directory already exists; choose a new no-overwrite destination')
    out.mkdir(parents=True);commands=[];env=os.environ.copy();env['OLP_BUILD_RECORDS']=str(out/'engine-records')
    def run(script,*args):
        cmd=[sys.executable,str(repo/'build'/script),*map(str,args)];start=datetime.datetime.now(datetime.timezone.utc).isoformat();q=subprocess.run(cmd,cwd=repo,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=out/(f'{len(commands)+1:02d}-'+Path(script).stem+'.log');log.write_text(q.stdout);row={'started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':cmd,'cwd':str(repo),'exit':q.returncode,'log':identity(log)};commands.append(row);(out/'COMMANDS.json').write_text(json.dumps(commands,ensure_ascii=False,indent=2)+'\n');print(q.stdout,flush=True)
        if q.returncode:raise RuntimeError('Build stage failed: '+script)
    run('classical_source_update_successor_20261130.py','--repo',repo)
    run('materialize_classical_notation.py','--repo',repo,'--mode','final','--action','verify','--source-closure',repo/'evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json')
    run('validate_current_classical_overlay_20261130.py','--repo',repo,'--output',out/'OVERLAY_VALIDATION.json')
    def latest(role):
        choices=sorted((repo/'output/current-20261130').glob('engine-pass-'+role+'-*'))
        for d in reversed(choices):
            event=json.loads((d/'ENGINE_PASS.json').read_text())
            if event.get('converged') and event.get('exit')==0:return d
        raise ValueError('No converged current '+role+' engine snapshot')
    reader=a.reader_snapshot.resolve() if a.reader_snapshot else None;closure=a.closure_snapshot.resolve() if a.closure_snapshot else None
    if not reader:
        run('run_lualatex_20261130.py','--job','reader','--passes','1')
        run('run_lualatex_20261130.py','--job','reader','--passes','1','--bibtex')
        run('run_lualatex_20261130.py','--job','reader','--passes','7','--converge');reader=latest('reader')
    if not closure:
        run('run_lualatex_20261130.py','--job','closure','--passes','6','--converge');closure=latest('closure')
    probe=a.probe_root.resolve() if a.probe_root else out/'runtime-probe'
    if not a.probe_root:run('qa_classical_runtime_successor_20261130.py','--repo',repo,'--output-root',probe)
    run('validate_classical_production_closure_20261130.py','--repo',repo,'--reader-snapshot',reader,'--closure-snapshot',closure,'--probe-root',probe,'--output',out/'CURRENT_PRODUCTION_CLOSURE.json','--records-dir',out/'checks')
    run('create_current_classical_graphs_20261130.py','--repo',repo,'--reader-fls',reader/(READER+'.fls'),'--closure-fls',closure/(CLOSURE+'.fls'),'--output-dir',out/'graphs')
    for role,d,job,raw,linked in [('reader',reader,READER,'raw-reader.pdf',LINKED_READER),('closure',closure,CLOSURE,'raw-closure-supplement.pdf',LINKED_CLOSURE)]:
        shutil.copy2(d/(job+'.pdf'),out/raw)
        args=['--repo',repo,'--component',role,'--input',out/raw,'--output',out/linked,'--receipt',out/(role+'-link-repair.json')]
        if a.link_admission:args+=['--admission',a.link_admission.resolve()]
        run('repair_classical_links_successor_20261130.py',*args)
    final=out/'00-CLASSICAL-01_OPENLOGIC_ar_R3_READER.pdf'
    run('assemble_classical_722_reader.py','--reader',out/LINKED_READER,'--closure',out/LINKED_CLOSURE,'--output',final,'--receipt',out/'PDF_ASSEMBLY_RECEIPT.json')
    receipt={'schema':'openlogic-portable-classical-full-build-20261130-v1','status':'PASS','ai_provenance':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.','pdf':identity(final),'reader_snapshot':str(reader),'closure_snapshot':str(closure),'probe_root':str(probe),'production_gate':identity(out/'CURRENT_PRODUCTION_CLOSURE.json'),'commands':commands,'scope':'Source/engine/routing/runtime/link/merge acceptance. Independent complete-page visual acceptance and cumulative/source package manifests remain separately required.'}
    (out/'PORTABLE_BUILD_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'PASS','pdf':str(final),'sha256':receipt['pdf']['sha256']}))
if __name__=='__main__':main()
