#!/usr/bin/env python3
"""Portable guarded execution of the canonical Classical LuaLaTeX/BibTeX jobs.

This replaces only the unavailable Windows process guard. It preserves the
canonical component drivers, engine switches, bibliography and convergence
state. Every real invocation has a command/environment/output receipt.
"""
import tempfile
from pathlib import Path
import argparse,datetime,fcntl,hashlib,json,os,re,shutil,signal,subprocess,time

STATE_EXTENSIONS=('aux','bbl','out','pcr','prb','thm','toc')
RERUN=re.compile(r'Rerun to get|Label\(s\) may have changed|There were undefined (?:references|citations)|There were multiply-defined labels',re.I)

def identity(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def states(work,job):
 return {e:identity(work/(job+'.'+e)) for e in STATE_EXTENSIONS if (work/(job+'.'+e)).exists()}
def environment(repo,work,locale):
 env=os.environ.copy();rt=Path(env.get('OLP_TEX_RUNTIME',str(repo.parent/'local_runtime')))
 if (rt/'tex').is_dir():
  td=rt/'tex/usr/share/texlive/texmf-dist';tm=rt/'tex/usr/share/texmf'
  env.update(TEXMF='{'+','.join(map(str,[td,tm,Path(os.sep,'usr','share','texlive','texmf-dist'),Path(os.sep,'usr','share','texmf'),Path(os.sep,'etc','texmf')]))+'}',TEXMFHOME='{'+str(td)+','+str(tm)+'}',TEXMFCACHE=str(rt/'texcache'),TEXFORMATS=str(rt/'formats')+':',TEXMFOUTPUT=str(rt/'texcache'))
 env.update(TEXINPUTS=str(locale)+os.pathsep+str(work)+os.pathsep,SOURCE_DATE_EPOCH='1783874174',FORCE_SOURCE_DATE='1',TZ='UTC',max_print_line='10000')
 return env

def validate_fixes(repo):
 for name in ['BUILD_INPUT_FIXES.json','CLOSURE_BUILD_INPUT_FIXES.json']:
  d=json.loads((repo/'evidence/classical/source-update-20261130'/name).read_text())
  for x in d['fixes']:
   b=(repo/x['path']).read_bytes()
   if len(b)!=x['bytes'] or hashlib.sha256(b).hexdigest()!=x['sha256'] or b.decode().splitlines()[x['line']-1]!=x['before']:raise ValueError('Build-input identity mismatch: '+x['id'])

def frozen_build_inputs(repo):
 paths=[Path(__file__).resolve()]
 paths+=sorted((repo).glob('open-logic-*.tex'))
 paths+=sorted((repo).glob('open-logic-*.lua'))
 paths+=[repo/'evidence/classical/source-update-20261130'/name for name in ['BUILD_INPUT_FIXES.json','CLOSURE_BUILD_INPUT_FIXES.json']]
 return [identity(p) for p in paths]

def run(jobrole,passes,bibtex,converge):
 repo=Path(__file__).resolve().parents[1];base=repo.parent;work=repo/'tmp/portable-build';work.mkdir(parents=True,exist_ok=True);locale=repo
 records=Path(os.environ.get('OLP_BUILD_RECORDS',str(base/'work_records/classical' if (base/'work_records').is_dir() else repo/'output/build-records-20261130')));records.mkdir(parents=True,exist_ok=True)
 env=environment(repo,work,locale);job='open-logic-complete-ar-classical-eastern-rtl' if jobrole=='reader' else 'open-logic-closure-supplement-ar-classical-eastern-rtl';converged=False
 with open(str(Path(tempfile.gettempdir())/'openlogic-classical-tex-20261130.lock'),'w') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  for i in range(passes):
   validate_fixes(repo);frozen=frozen_build_inputs(repo);before=states(work,job);stamp=time.strftime('%Y%m%dT%H%M%SZ',time.gmtime());start=datetime.datetime.now(datetime.timezone.utc).isoformat()
   cmd=['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-synctex=1','-output-directory='+str(work),job+'.tex'];run_cwd=locale
   if bibtex:
    cmd=['bibtex',job];run_cwd=work/'bibtex-stage/locale/ar-classical';run_cwd.mkdir(parents=True,exist_ok=True);biblink=work/'bibtex-stage/bib'
    if not biblink.exists():biblink.symlink_to(repo/'source/bib',target_is_directory=True)
    shutil.copy2(work/(job+'.aux'),run_cwd/(job+'.aux'))
   output=records/(jobrole+'-'+('bibtex' if bibtex else 'latex')+'-'+stamp+'.log')
   with output.open('w') as f:
    proc=subprocess.Popen(cmd,cwd=run_cwd,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
    try:code=proc.wait()
    except BaseException:
     os.killpg(proc.pid,signal.SIGTERM);proc.wait();raise
   if bibtex and code==0:
    for ext in ('bbl','blg'):shutil.copy2(run_cwd/(job+'.'+ext),work/(job+'.'+ext))
   after=states(work,job);text=output.read_text(errors='replace');unchanged=frozen==frozen_build_inputs(repo);converged=not bibtex and code==0 and unchanged and before==after and not RERUN.search(text)
   event={'schema':'openlogic-portable-engine-run-v1','started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':cmd,'cwd':str(run_cwd),'exit':code,'stdout':identity(output),'environment':{k:v for k,v in env.items() if k.startswith(('TEX','BIB','BST')) or k in ('SOURCE_DATE_EPOCH','FORCE_SOURCE_DATE','TZ','max_print_line')},'guard':'exclusive Unix flock; one process group; terminate/wait on interruption','lock':str(Path(tempfile.gettempdir())/'openlogic-classical-tex-20261130.lock'),'state_before':before,'state_after':after,'converged':converged,'runner':identity(Path(__file__)),'build_input_fixes':identity(repo/'evidence/classical/source-update-20261130/BUILD_INPUT_FIXES.json')}
   if not bibtex and code==0:event['pdf']=identity(work/(job+'.pdf'));event['fls']=identity(work/(job+'.fls'));event['log']=identity(work/(job+'.log'))
   event['frozen_build_inputs']=frozen;event['frozen_build_inputs_unchanged']=unchanged
   if not bibtex and code==0 and unchanged:
    snapshot=repo/'output/current-20261130'/('engine-pass-'+jobrole+'-'+stamp);snapshot.mkdir(parents=True,exist_ok=False)
    for ext in ['pdf','log','fls','synctex.gz','aux','toc','out','prb','thm','bbl']:
     p=work/(job+'.'+ext)
     if p.exists():shutil.copy2(p,snapshot/p.name)
    event['immutable_snapshot']=str(snapshot)
    (snapshot/'ENGINE_PASS.json').write_text(json.dumps(event,ensure_ascii=False,indent=2)+'\n')
   receipt=records/(jobrole+'-'+('bibtex' if bibtex else 'latex')+'-'+stamp+'.run.json');receipt.write_text(json.dumps(event,ensure_ascii=False,indent=2)+'\n')
   with (records/'COMMANDS.jsonl').open('a') as f:f.write(json.dumps(event,ensure_ascii=False)+'\n')
   print(job,stamp,'exit',code,'converged',converged,'log',output,flush=True)
   if code:print(text[-9000:]);raise SystemExit(code)
   if not unchanged:raise SystemExit('Build inputs changed during the engine pass; pass rejected')
   if converge and converged:break
 if converge and not converged:raise SystemExit('Convergence not established within the requested maximum passes')

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--job',choices=['reader','closure'],default='reader');p.add_argument('--passes',type=int,default=1);p.add_argument('--bibtex',action='store_true');p.add_argument('--converge',action='store_true');a=p.parse_args();run(a.job,a.passes,a.bibtex,a.converge)
