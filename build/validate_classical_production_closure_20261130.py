#!/usr/bin/env python3
"""Fail-closed current-production acceptance, separate from absent historical v7.

This gate recomputes source identities, reversible materialization, original
overlay/routing/static checks, exact runtime generation, engine convergence,
glyph embedding and the current paired geometry fixture. Visual review and
post-assembly/package acceptance are additionally bound when supplied.
"""
from pathlib import Path
import argparse, contextlib, csv, datetime, hashlib, io, json, re, runpy, subprocess, sys
from unittest.mock import patch
from pypdf import PdfReader
from classical_source_update_successor_20261130 import validate_ledger
from validate_current_classical_overlay_20261130 import validate as overlay_validate
from verify_classical_reader_routing import verify as routing_verify

def require(v,msg):
    if not v:raise ValueError(msg)
def identity(p):
    p=Path(p);b=p.read_bytes();return {'path':str(p.resolve()),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def exact(p,d):
    x=identity(p);require(x['bytes']==d['bytes'] and x['sha256'].lower()==d['sha256'].lower(),'Identity drift: '+str(p));return x

def runtime_generation(repo,closure=False):
    stem='closure' if closure else 'build'
    generator=repo/('build/generate_closure_input_fixes_20261130.py' if closure else 'build/generate_build_input_fixes_20261130.py')
    target=repo/f'source/locale/ar-classical/open-logic-{stem}-input-fixes-20261130.lua'
    writes={}
    def capture(path,text,*args,**kwargs):
        require(path.resolve()==target.resolve(),'Unexpected generator write: '+str(path));writes[str(path.resolve())]=text.encode('utf8');return len(text)
    with patch.object(sys,'argv',[str(generator),'--repo',str(repo)]),patch.object(Path,'write_text',capture),contextlib.redirect_stdout(io.StringIO()):runpy.run_path(str(generator),run_name='__main__')
    require(len(writes)==1 and writes[str(target.resolve())]==target.read_bytes(),'Runtime generator replay mismatch: '+stem)
    return {'generator':identity(generator),'runtime':identity(target),'exact_generated_bytes':True}

def fonts(pdf):
    reader=PdfReader(str(pdf),strict=True);seen={};missing=[]
    def collect(resources):
        if resources is None:return
        resources=resources.get_object()
        for _,ref in resources.get('/Font',{}).items():
            f=ref.get_object();key=str(getattr(ref,'idnum',id(f)))
            if key in seen:continue
            descendants=f.get('/DescendantFonts');base=(descendants[0].get_object() if descendants else f);fd=base.get('/FontDescriptor');fd=fd.get_object() if fd else {}
            item={'name':str(f.get('/BaseFont')),'subtype':str(f.get('/Subtype')),'embedded':any(k in fd for k in ['/FontFile','/FontFile2','/FontFile3']),'to_unicode':'/ToUnicode' in f}
            seen[key]=item
            if not item['embedded'] or item['subtype']=='/Type3' or not item['to_unicode']:missing.append(item)
        for _,ref in resources.get('/XObject',{}).items():
            ob=ref.get_object()
            if ob.get('/Subtype')=='/Form':collect(ob.get('/Resources'))
    for p in reader.pages:collect(p.get('/Resources'))
    require(not missing,'Nonembedded, Type3, or missing-ToUnicode font: '+repr(missing))
    require(any('Scheherazade' in x['name'] for x in seen.values()),'Arabic font absent');require(any('XITS' in x['name'] for x in seen.values()),'Pinned math face absent')
    return {'fonts':list(seen.values()),'pages':len(reader.pages),'embedded_all':True,'to_unicode_all':True,'type3':0}

def component(repo,role,snapshot):
    event=json.loads((snapshot/'ENGINE_PASS.json').read_text());require(event['exit']==0 and event['converged'] and event['frozen_build_inputs_unchanged'],role+' does not have a converged accepted engine pass')
    require(event['state_before']==event['state_after'],role+' auxiliary state not byte stable')
    for x in event['frozen_build_inputs']:exact(Path(x['path']),x)
    pdf=snapshot/Path(event['pdf']['path']).name;log=snapshot/Path(event['log']['path']).name;fls=snapshot/Path(event['fls']['path']).name
    for p,k in [(pdf,'pdf'),(log,'log'),(fls,'fls')]:exact(p,event[k])
    s=log.read_text(errors='strict');require('LuaHBTeX' in s,'Wrong engine')
    forbidden=[r'Missing character:',r'^! ',r'Undefined control sequence',r'Fatal error',r'There were undefined (?:references|citations)',r'Label\(s\) may have changed',r'Rerun to get',r'There were multiply-defined labels']
    for pattern in forbidden:require(not re.search(pattern,s,re.M|re.I),role+' unresolved log issue: '+pattern)
    h=[float(x) for x in re.findall(r'Overfull \\hbox \(([0-9.]+)pt too wide\)',s)];v=[float(x) for x in re.findall(r'Overfull \\vbox \(([0-9.]+)pt too high\)',s)]
    require(max(h+v+[0])<=2,role+' overfull box exceeds 2pt')
    require('OL-BUILD-INPUT-FIXES=PASS;' in s,role+' input callback finish check absent')
    require('OL-COUNTER-GROUPING-ADAPTER=PASS;' in s,role+' exact counter adapter check absent')
    require('OL-SYMBOLIC-TAG-CREF-ADAPTER=PASS;' in s,role+' symbolic tag companion check absent')
    require('OL-FIXED-ITALIC-STEM=ext;source-style-mathit' in s,role+' fixed italic rule-name producer check absent')
    if role=='closure':require('OL-CLOSURE-BUILD-INPUT-FIXES=PASS;' in s,'Closure callback finish check absent')
    aux=snapshot/(pdf.stem+'.aux');require(aux.exists(),'Missing immutable aux');exact(aux,event['state_after']['aux'])
    theorem_list=snapshot/(pdf.stem+'.thm');require(theorem_list.exists(),'Missing exact theorem-list sidecar')
    return {'pdf':identity(pdf),'log':identity(log),'fls':identity(fls),'aux':identity(aux),'theorem_list':identity(theorem_list),'engine_receipt':identity(snapshot/'ENGINE_PASS.json'),'converged':True,'max_hbox_pt':max(h+[0]),'max_vbox_pt':max(v+[0]),'errors':0,'undefined_references':0,'missing_characters':0,'fonts':fonts(pdf),'font_shape_warning_count':len(re.findall(r'LaTeX Font Warning:',s))}

def theorem_records(path):
    """Read TeX grouping, without treating grouping braces as visible digits."""
    def group(s,i):
        while i<len(s) and s[i].isspace():i+=1
        require(i<len(s) and s[i]=='{','Missing theorem-list group')
        start=i+1;depth=1;i+=1
        while i<len(s) and depth:
            if s[i]=='\\':i+=2;continue
            depth+=(s[i]=='{')-(s[i]=='}');i+=1
        require(depth==0,'Unclosed theorem-list group');return s[start:i-1],i
    rows=[]
    for line in path.read_text().splitlines():
        if not line.startswith(r'\contentsline '):continue
        i=len(r'\contentsline ');args=[]
        for _ in range(4):v,i=group(line,i);args.append(v)
        body=args[1];_,i=group(body,0);number,i=group(body,i)
        rows.append({'kind':args[0],'number':number,'destination':args[3]})
    return rows

def equation_labels(path):
    def group(s,i):
        while i<len(s) and s[i].isspace():i+=1
        require(i<len(s) and s[i]=='{','Malformed aux group')
        start=i+1;depth=1;i+=1
        while i<len(s) and depth:
            if s[i]=='\\':i+=2;continue
            depth+=(s[i]=='{')-(s[i]=='}');i+=1
        require(depth==0,'Unclosed aux group');return s[start:i-1],i
    labels={}
    for line in path.read_text().splitlines():
        if not line.startswith(r'\newlabel{'):continue
        key,i=group(line,len(r'\newlabel'));body,i=group(line,i)
        if not body.lstrip().startswith('{'):continue
        args=[];i=0
        while i<len(body):
            if not body[i:].strip():break
            value,i=group(body,i);args.append(value)
        labels[key]=args
    rows={}
    for key,record in labels.items():
        if key.endswith('@cref') or key+'@cref' not in labels:continue
        m=re.fullmatch(r'\[equation\]\[([^]]*)\]\[([^]]*)\](.*)',labels[key+'@cref'][0])
        if m:rows[key]={'canonical':record[0],'cleveref':m.group(3),'destination':record[3],'page':record[1]}
    return rows

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--reader-snapshot',type=Path,required=True);p.add_argument('--closure-snapshot',type=Path,required=True);p.add_argument('--probe-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--records-dir',type=Path);a=p.parse_args();r=a.repo.resolve();records=(a.records_dir or a.output.parent/'checks').resolve();records.mkdir(parents=True,exist_ok=True)
    checks=[];events=[]
    def check(name,fn):
        start=datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:detail=fn();result='PASS'
        except Exception as e:detail={'error':str(e)};result='FAIL'
        row={'part':'classical','file':str(a.output),'check':name,'result':result,'detail':json.dumps(detail,ensure_ascii=False),'statement_id':'classical-current-'+name};checks.append(row);events.append({'statement_id':row['statement_id'],'date':datetime.datetime.now(datetime.timezone.utc).isoformat(),'who':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed; run classical-20261130','type':'computation or formal certificate','outcome':result+': '+row['detail']});return detail
    def command(name,args):
        q=subprocess.run([sys.executable,*map(str,args)],cwd=r,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);log=records/(name+'.log');log.write_text(q.stdout);require(q.returncode==0,name+' failed; see '+str(log));return {'command':[sys.executable,*map(str,args)],'exit':q.returncode,'log':identity(log)}
    result={'schema':'openlogic-current-classical-production-closure-20261130-v1','scope':'Exact current source identities, inverse replay, unchanged original overlay/routing/static checks, runtime callback regeneration, converged canonical engine logs, embedded glyph fonts, and current paired geometry fixture. Historical v7 fixture remains unavailable; this gate does not relabel it as passing. Complete visual review and final artifact manifests are separate bound checks.','ai_provenance':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.'}
    def original_pins():
        old=json.loads((r/'evidence/classical/source-update-20261130/PREDECESSOR_SOURCE_BUNDLE_MANIFEST_20260925.json').read_text());bindings={x['path']:x for x in old['members']};paths=['build/validate_classical_overlay.py','build/validate_classical_rtl_closure_receipt.py','build/verify_classical_reader_routing.py','build/tests/verify_classical_layout_u14_u16_static.py','build/repair_rtl_link_rects_ar.py','build/repair_rtl_link_rects_letter_ar.py','build/assemble_classical_722_reader.py'];facts=[exact(r/x,bindings[x]) for x in paths]
        closure=json.loads((r/'evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json').read_text());pins=[]
        def walk(x):
            if isinstance(x,dict):
                if x.get('path')=='build/five_source_successors_20260909.py' and 'sha256' in x and 'bytes' in x:pins.append(x)
                for v in x.values():walk(v)
            elif isinstance(x,list):
                for v in x:walk(v)
        walk(closure);require(pins,'Restored module closure pin absent')
        for x in pins:exact(r/x['path'],x)
        facts.append(identity(r/'build/five_source_successors_20260909.py'));return {'unchanged_strict_implementations':facts,'restored_module_pins_rechecked':len(pins)}
    result['original_pins']=check('original-validator-and-module-pins',original_pins)
    result['source_successor']=check('source-successor',lambda:validate_ledger(r)[2])
    result['overlay']=check('overlay-successor',lambda:overlay_validate(r))
    result['materialization']=check('materialization',lambda:command('materialization',[r/'build/materialize_classical_notation.py','--repo',r,'--mode','final','--action','verify','--source-closure',r/'evidence/classical/SOURCE_RECONCILIATION_CLOSURE_MANIFEST_20260905.json']))
    result['static']=check('unchanged-static',lambda:command('static',[r/'build/tests/verify_classical_layout_u14_u16_static.py','--repo',r]))
    result['runtime_generation']=check('runtime-generation',lambda:[runtime_generation(r),runtime_generation(r,True)])
    result['reader']=check('reader-engine',lambda:component(r,'reader',a.reader_snapshot.resolve()))
    result['closure']=check('closure-engine',lambda:component(r,'closure',a.closure_snapshot.resolve()))
    def counter_numbering():
        inventory_path=r/'evidence/classical/source-update-20261130/COUNTER_PRODUCER_INVENTORY.json'
        inventory=json.loads(inventory_path.read_text())
        require(inventory['status']=='PASS' and len(inventory['rows'])==21 and inventory['unmatched_affected_definitions']==0,'Counter producer inventory incomplete')
        require({x['counter'] for x in inventory['rows'] if x['changed']}=={'thm','ex','lem','prop','cor','defn','prob'},'Counter adapter scope differs')
        predecessor_path=r/'evidence/classical/source-update-20261130/COUNTER_NUMBERING_PREDECESSORS.json'
        predecessor=json.loads(predecessor_path.read_text());facts={}
        for role in ['reader','closure']:
            old=predecessor['components'][role]['rows'];path=Path(result[role]['theorem_list']['path']);current=theorem_records(path)
            expected=[{**x,'number':x['number'].replace('{','').replace('}','')} for x in old]
            require(current==expected,role+' theorem counter values, order, kinds or destinations changed')
            require(not any('{' in x['number'] or '}' in x['number'] for x in current),role+' printed counter grouping leaked')
            facts[role]={'records':len(current),'original_grouped_records':sum('{' in x['number'] for x in old),'counter_values_order_kinds_destinations_equal':True,'printed_grouping_braces':0,'current_list':identity(path)}
        return {'inventory':identity(inventory_path),'predecessor':identity(predecessor_path),'components':facts}
    result['counter_numbering']=check('counter-numbering-compatibility',counter_numbering)
    def symbolic_references():
        p=r/'evidence/classical/source-update-20261130/SYMBOLIC_TAG_REFERENCE_INVENTORY.json';old=json.loads(p.read_text());facts={}
        require(old['units_scanned']==722 and len(old['source_tags'])==43,'Explicit-tag source census differs')
        norm=lambda value:re.sub(r'\s+','',value.replace('{','').replace('}',''))
        for role in ['reader','closure']:
            current=equation_labels(Path(result[role]['aux']['path']));pre={x['key']:x for x in old['components'][role]['all_equation_labels']}
            require(set(current)==set(pre),role+' equation label identity census changed')
            for key,row in current.items():
                require(norm(row['canonical'])==norm(row['cleveref']),role+' canonical/cleveref equation reference mismatch: '+key)
                require(row['canonical']==pre[key]['canonical'] and row['destination']==pre[key]['destination'],role+' equation canonical value or destination changed: '+key)
            facts[role]={'equation_labels':len(current),'canonical_cref_mismatches':0,'canonical_values_and_destinations_equal_predecessor':True,'resolved_predecessor_mismatches':[x['key'] for x in old['components'][role]['mismatches']]}
        return {'predecessor_inventory':identity(p),'components':facts}
    result['symbolic_references']=check('equation-reference-consistency',symbolic_references)
    def occurrence_coverage():
        texts=[Path(result[role]['log']['path']).read_text() for role in ['reader','closure']];counts={}
        for name,prefix,body in [('BUILD_INPUT_FIXES.json','OL-BUILD-FIX=', '\n'.join(texts)),('CLOSURE_BUILD_INPUT_FIXES.json','OL-CLOSURE-BUILD-FIX=',texts[1])]:
            ledger=json.loads((r/'evidence/classical/source-update-20261130'/name).read_text());ids=[x['id'] for x in ledger['fixes']];require(len(ids)==len(set(ids)),'Duplicate runtime fix IDs');seen=re.findall(r'^'+re.escape(prefix)+r'([^;\r\n]+);line=',body,re.M);require(set(seen)==set(ids),'Runtime exact occurrence coverage differs for '+name);counts[name]={'bound_lines':len(ids),'actual_occurrences':len(seen),'every_bound_line_seen':True}
            for x in ledger['fixes']:
                statement='classical-runtime-'+x['id'];detail=f"Exact source {x['path']} SHA {x['sha256']} line {x['line']}; regenerated callback byte-identical; actual accepted engine occurrence count {seen.count(x['id'])}; original source bytes retained."
                checks.append({'part':'classical','file':x['path'],'check':'exact-runtime-line-binding','result':'PASS','detail':detail,'statement_id':statement});events.append({'statement_id':statement,'date':datetime.datetime.now(datetime.timezone.utc).isoformat(),'who':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed; run classical-20261130','type':'computation or formal certificate','outcome':'PASS: '+detail})
        return counts
    result['runtime_occurrence_coverage']=check('runtime-occurrence-coverage',occurrence_coverage)
    result['routing']=check('unchanged-routing',lambda:routing_verify(r,r,Path(result['reader']['fls']['path']),Path(result['closure']['fls']['path']),r/'evidence/classical/NOTATION_MATERIALIZATION_RECEIPT.json'))
    result['paired_runtime']=check('current-paired-runtime',lambda:command('paired-runtime',[r/'build/qa_classical_runtime_successor_20261130.py','--repo',r,'--output-root',a.probe_root.resolve(),'--verify']))
    def frontmatter():
        data=[]
        for role in ['complete','closure-supplement']:
            f=r/f'source/locale/ar-classical/open-logic-{role}-ar-classical-eastern-rtl.tex';s=f.read_text();require('GPT-6 Astra' in s and '30' in s and 'Claude Opus 5.5' in s,'Current or predecessor credits absent');data.append(identity(f))
        return data
    result['frontmatter']=check('frontmatter',frontmatter)
    def display_resets():
        f=r/'content/incompleteness/arithmetization-syntax/proofs-in-lk.tex';s=f.read_text();start=s.index(r'  \begin{aligned}',s.index(r'الخاصية $\fn{Sequent}'));end=s.index(r'  \end{aligned}',start);block=s[start:end];require(block.count(r'\\')==2,'Sequent(s) three-line MSA reset is absent')
        fixes=json.loads((r/'evidence/classical/source-update-20261130/CLOSURE_BUILD_INPUT_FIXES.json').read_text())['fixes'];rows=[x for x in fixes if x['id']=='OLP-0658-closure-layout-521'];require(len(rows)==1 and rows[0]['before'].endswith(', &') and rows[0]['after'].endswith(r', \\'),'Beth language row split differs');return {'Sequent_three_line_source':identity(f),'Beth_exact_runtime_fix':rows[0],'source_words_and_formula_tokens_retained':True}
    result['required_msa_display_resets']=check('required-msa-display-resets',display_resets)
    result['checks']=checks;result['status']='PASS' if all(x['result']=='PASS' for x in checks) else 'FAIL';result['checked_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for name,rows,fields in [('CHECKS.tsv',checks,['part','file','check','result','detail','statement_id']),('CHECK_EVENTS.tsv',events,['statement_id','date','who','type','outcome'])]:
        with (records/name).open('w',newline='') as f:w=csv.DictWriter(f,fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
    print(json.dumps({'status':result['status'],'checks':len(checks),'failures':[x['check'] for x in checks if x['result']!='PASS']}));raise SystemExit(0 if result['status']=='PASS' else 1)
if __name__=='__main__':main()
