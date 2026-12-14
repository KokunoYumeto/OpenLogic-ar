#!/usr/bin/env python3
"""Fresh paired LTR/RTL conformance fixture for the current Classical runtime.

This is a new, explicitly scoped successor proof, not the unavailable v7
historical probe. It uses the production preamble, native mathdirection and
pinned fonts. Forty-two visible cases cover directional faces, symmetric atoms,
delimiters, fractions, scripts, scoped numerals, arrays and proof geometry.
"""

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

import tempfile
from pathlib import Path
import argparse,collections,datetime,fcntl,hashlib,json,os,re,shutil,signal,subprocess,sys
import fitz
from run_lualatex_20261130 import environment,identity

CASES=[
 ('P01','simple arrow',r'\formula{A}\rightarrow \formula{B}',r'\formula{B}\leftarrow \formula{A}','flat'),
 ('P02','double arrow',r'A\Rightarrow B',r'B\Leftarrow A','flat'),
 ('P03','strict inequality',r'A<B',r'B>A','flat'),
 ('P04','weak inequality',r'A\leq B',r'B\geq A','flat'),
 ('P05','membership',r'A\in B',r'B\ni A','flat'),
 ('P06','subset',r'A\subseteq B',r'B\supseteq A','flat'),
 ('P07','syntactic consequence',r'A\vdash B',r'B\dashv A','flat'),
 ('P08','precedence',r'A\prec B',r'B\succ A','flat'),
 ('P09','literal parentheses',r'(A,B)',r'(B,A)','flat'),
 ('P10','literal brackets',r'[A,B]',r'[B,A]','flat'),
 ('P11','named braces',r'\{A,B\}',r'\{B,A\}','flat'),
 ('P12','angle delimiters',r'\langle A,B\rangle',r'\langle B,A\rangle','flat'),
 ('P13','symmetric equivalence',r'\OLId{latin-ordinary}{x}\equiv \OLId{latin-ordinary}{y}',r'\OLId{latin-ordinary}{y}\equiv \OLId{latin-ordinary}{x}','flat'),
 ('P14','fraction levels',r'\frac{A}{B}',r'\frac{A}{B}','fraction'),
 ('P15','subscript and superscript',r'A_B^C',r'{}_B^C A','scripts'),
 ('P16','scoped LTR fallback',r'A\nvdash B',r'B\nvdash A','flat'),
 ('P17','directional accent',r'\overrightarrow{AB}',r'\overleftarrow{BA}','accent'),
 ('P18','Eastern decimal digit run',r'A+\OLMathNumeral{120}',r'\OLMathNumeral{120}+A','flat'),
 ('P19','array row and column order',r'\begin{array}{cc}A&B\\C&D\end{array}',r'\begin{array}{cc}B&A\\D&C\end{array}','array'),
 ('P20','binary inference geometry',r'\AxiomC{$A$}\AxiomC{$B$}\BinaryInfC{$C$}\DisplayProof',r'\AxiomC{$B$}\AxiomC{$A$}\BinaryInfC{$C$}\DisplayProof','proof'),
 ('P21','fixed function stems',r'\fn{len}+\fn{dom}+\fn{ran}',r'\fn{ran}+\fn{dom}+\fn{len}','flat'),
 ('P22','fixed roman operator stems',r'\Id{A}+\mathrm{Cut}+\mathrm{Prov}',r'\mathrm{Prov}+\mathrm{Cut}+{}_{A}\mathrm{Id}','flat'),
 ('P23','logic and theory names',r'\Log{Hal}+\Log{S5}+\Th{ZF}',r'\Th{ZF}+\Log{S5}+\Log{Hal}','flat'),
 ('P24','bold Eastern digit runs',r'\OLBuildBoldMathNumeral{10}+\OLBuildBoldMathNumeral{23}',r'\OLBuildBoldMathNumeral{23}+\OLBuildBoldMathNumeral{10}','flat'),
 ('P25','fixed standard operators',r'\min+\max+\sin+\log',r'\log+\sin+\max+\min','flat'),
 ('P26','bold Classical variable glyphs',r'\OLBuildBoldId{latin-ordinary}{a}+\OLBuildBoldId{latin-ordinary}{s}',r'\OLBuildBoldId{latin-ordinary}{s}+\OLBuildBoldId{latin-ordinary}{a}','flat'),
 ('P27','object-language fixed names',r'\Obj{DrinksWine}+\Obj{zero}',r'\Obj{zero}+\Obj{DrinksWine}','flat'),
 ('P28','decimal value and ellipsis',r'A+\OLBuildNumericAtom{{\OLMathNumeral{1}}.{\OLMathNumeral{414213}}\ldots}',r'\OLBuildNumericAtom{{\OLMathNumeral{1}}.{\OLMathNumeral{414213}}\ldots}+A','flat'),
 ('P29','generated numeral counter',r'A+\OLBuildExpandedMathNumeral{12}',r'\OLBuildExpandedMathNumeral{12}+A','flat'),
 ('P30','remaining finite fixed stems',r'\mathrm{Fin}+\mathrm{trcl}+\mathrm{rank}+\mathrm{lsub}',r'\mathrm{lsub}+\mathrm{rank}+\mathrm{trcl}+\mathrm{Fin}','flat'),
 ('P31','modulo operator spelling',r'A\bmod B',r'B\bmod A','flat'),
 ('P32','complete literal URL direction',r'\url{https://example.org/a?x=12&y=3}',r'\url{https://example.org/a?x=12&y=3}','url'),
 ('P33','complete literal code direction',r"g(diag('g(diag(x), y)'), y)",r"g(diag('g(diag(x), y)'), y)",'verbatim'),
 ('P34','sans alphabet fallback and fixed stem',r'\mathsf{K}+\mathsf{Thm}',r'\mathsf{Thm}+\mathsf{K}','flat'),
 ('P35','signed generated numeral counter',r'A+\OLBuildExpandedMathNumeral{-2}',r'\OLBuildExpandedMathNumeral{2}-+A','flat'),
 ('P36','unbraced fixed-function subscript',r'A_\Add',r'{}_{\Add}A','flat'),
 ('P37','unbraced fixed-theory subscript',r'A_\Th{PA}',r'{}_{\Th{PA}}A','flat'),
 ('P38','unbraced fixed-axiom subscript',r'A_\Ax{4r}',r'{}_{\Ax{4r}}A','flat'),
 ('P39','generated numeric name indices',r'\TrmSOL+\FrmSOL+\PVar+\PAx',r'{}_{\OLMathNumeral{0}}\mathrm{Ax}+{}_{\OLMathNumeral{0}}\mathrm{At}+{}^{\OLMathNumeral{2}}\mathrm{Frm}+{}^{\OLMathNumeral{2}}\mathrm{Trm}','flat'),
 ('P40','fixed fraktur structure name',r'\Domain{{{\OLBuildNamedStem\mathfrak{HF}}}}',r'\left|\mathfrak{HF}\right|','flat'),
 ('P41','numeric theory superscript',r'\Th{PA}^{\OLMathNumeral{2}}',r'{}^{\OLMathNumeral{2}}\Th{PA}','flat'),
 ('P42','fixed italic ext rule name',r'A+\ext+\equal[\ext]',r'\equal[\ext]+\ext+A','flat'),
]

def source():
 out=[r'\input{../ar/open-logic-readable-letter-r2-layout-ar.tex}',r'\documentclass[openany]{memoir}',r'\input{open-logic-ar-classical-eastern-rtl-preamble.tex}',r'\begin{document}',r'\pagestyle{empty}']
 for i,(key,name,frm,expected,kind) in enumerate(CASES):
  if i:out.append(r'\clearpage')
  out += [r'\begin{center}',r'{\Large\foreignlanguage{english}{'+key+': '+name+r'}\par}',r'\vspace{1cm}']
  for label,text,direction in [('CONTROL',frm,'LTR'),('EXPECTED',expected,'LTR'),('RTL',frm,'RTL')]:
   out += [r'\foreignlanguage{english}{'+label+'-'+key+r'}\par',r'\vspace{6pt}']
   if kind=='proof':out.append(r'\begin{OLClassical'+direction+r'MathScope}\[ '+text+r' \]\end{OLClassical'+direction+r'MathScope}')
   elif kind=='url':out.append(r'\begin{OLClassical'+direction+r'MathScope}'+text+r'\end{OLClassical'+direction+r'MathScope}\par')
   elif kind=='verbatim':out.extend([r'\begin{verbatim}',text,r'\end{verbatim}'])
   else:out.append(r'\OLClassical'+direction+r'Math{'+text+r'}\par')
   out.append(r'\vspace{1.6cm}')
  out.append(r'\end{center}')
 out.append(r'\end{document}');return '\n'.join(out)+'\n'

def glyphs(page,lo,hi):
 rows=[]
 for span in page.get_texttrace():
  for cp,gid,origin,bbox in span['chars']:
   if lo < origin[1] < hi:
    if chr(cp).isspace():continue
    rows.append({'char':chr(cp),'glyph':gid,'font':span['font'].split('+')[-1],'x':origin[0],'y':origin[1],'bbox':list(bbox)})
 return rows

def symbol_sequence(items):
 return [(x['font'],x['glyph'],x['char']) for x in sorted(items,key=lambda z:z['x'])]
def select(items,ch):
 return [x for x in items if x['char']==ch]
def centre(g):return ((g['bbox'][0]+g['bbox'][2])/2,(g['bbox'][1]+g['bbox'][3])/2)
def require(v,msg):
 if not v:raise ValueError(msg)

def inspect(pdf):
 doc=fitz.open(pdf);require(len(doc)==len(CASES),'probe page count');facts=[]
 for pg,(key,name,frm,expected,kind) in zip(doc,CASES):
  require(tuple(pg.rect)==(0.0,0.0,612.0,792.0),key+': page box')
  labels={}
  for name in ['CONTROL','EXPECTED','RTL']:
   found=pg.search_for(name+'-'+key);require(len(found)==1,key+': label '+name);labels[name]=found[0]
  regs={}
  for name,end in [('CONTROL',labels['EXPECTED'].y0),('EXPECTED',labels['RTL'].y0),('RTL',710)]:
   regs[name]=glyphs(pg,labels[name].y1+1,end-1);require(regs[name],key+': empty glyph region '+name)
  ctr,exp,rtl=regs['CONTROL'],regs['EXPECTED'],regs['RTL']
  for region,items in regs.items():
   require(min(x['bbox'][0] for x in items)>=70 and max(x['bbox'][2] for x in items)<=542,key+': region outside text block '+region)
  def alnum(items):return collections.Counter(x['char'] for x in items if x['char'].isalnum())
  require(alnum(ctr)==alnum(rtl),key+': alphanumeric inventory changed')
  checks=[]
  if kind in ('flat','accent','url','verbatim'):
   require(symbol_sequence(exp)==symbol_sequence(rtl),key+': visible glyph order/faces differ from explicit LTR physical reference');checks.append('visible glyph order and directional faces equal explicit LTR reference')
  if kind=='fraction':
   for region,items in regs.items():
    a=select(items,'A');b=select(items,'B');require(len(a)==len(b)==1,key+': fraction atoms');require(centre(a[0])[1]<centre(b[0])[1],key+': fraction levels');require(abs(centre(a[0])[0]-centre(b[0])[0])<4,key+': fraction alignment')
   checks.append('numerator remains above denominator with aligned centres')
  if kind=='scripts':
   for region,items in [('CONTROL',ctr),('RTL',rtl)]:
    a,b,c=[select(items,k)[0] for k in 'ABC'];require(centre(c)[1]<centre(a)[1]<centre(b)[1],key+': script vertical levels')
    require((centre(b)[0]>centre(a)[0]) if region=='CONTROL' else (centre(b)[0]<centre(a)[0]),key+': script direction')
   checks.append('superscript above, subscript below; script side follows math direction')
  if kind=='array':
   for items,order in [(ctr,'ABCD'),(rtl,'BADC')]:
    a={k:centre(select(items,k)[0]) for k in 'ABCD'};require(a[order[0]][0]<a[order[1]][0] and a[order[2]][0]<a[order[3]][0],key+': array columns');require(a['A'][1]<a['C'][1] and a['B'][1]<a['D'][1],key+': array row order')
   checks.append('row order preserved and physical column order follows native RTL array direction')
  if kind=='proof':
   for region,items in regs.items():
    a,b,c=[centre(select(items,k)[0]) for k in 'ABC'];left,right=(a,b) if region=='CONTROL' else (b,a);require(left[0]<right[0] and a[1]<c[1] and b[1]<c[1] and left[0]<c[0]<right[0],key+': inference node geometry '+region)
   checks.append('both premises above conclusion; source branch order follows the enclosing math-list reading direction')
  facts.append({'probe':key,'kind':kind,'checks':checks,'regions':regs,'alphanumeric_inventory':dict(alnum(rtl))})
 fonts=subprocess.run(['pdffonts',str(pdf)],check=True,capture_output=True,text=True,timeout=30).stdout
 fontrows=[]
 for line in fonts.splitlines()[2:]:
  if not line.strip():continue
  parts=line.split();require(parts[-5]=='yes' and parts[-3]=='yes','unembedded font or missing ToUnicode: '+line);require('Type 3' not in line,'bitmap Type 3 font')
  fontrows.append(line.strip())
 require(any('Scheherazade-Regular' in x for x in fontrows) and any('XITSMath-Regular' in x for x in fontrows),'pinned Arabic/math faces not used')
 return {'pdf':identity(pdf),'pages':len(doc),'font_rows':fontrows,'cases':facts}

def compile_probe(repo,root,run_name):
 w=root/run_name;w.mkdir(parents=True,exist_ok=True);texfile=root/'runtime-probe-20261130.tex';loc=repo;env=environment(repo,w,loc);receipts=[];prior=None
 for n in range(1,5):
  before={x:identity(w/('runtime-probe-20261130.'+x))['sha256'] for x in ['aux','out'] if (w/('runtime-probe-20261130.'+x)).exists()}
  cmd=['lualatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-synctex=1','-output-directory='+str(w),str(texfile)]
  log=root/(run_name+'-pass-'+str(n)+'.log');start=datetime.datetime.now(datetime.timezone.utc).isoformat()
  with log.open('w') as f:q=subprocess.run(cmd,cwd=loc,env=env,stdout=f,stderr=subprocess.STDOUT)
  require(q.returncode==0,run_name+': LuaLaTeX failure, see '+str(log));s=log.read_text();require(not re.search(r'Missing character:|Overfull \\[hv]box|Undefined control sequence|Fatal error',s),run_name+': glyph/box/engine diagnostic')
  after={x:identity(w/('runtime-probe-20261130.'+x))['sha256'] for x in ['aux','out'] if (w/('runtime-probe-20261130.'+x)).exists()}
  require(s.count('OLC-RTL-OWNERSHIP=PASS')>=2,'runtime ownership before/after')
  require('OLC-RTL-REGISTRY-COUNTS=pairs-32;aliases-6;invariants-14;fallbacks-9;boxed-accents-13' in s,'typed registry coverage')
  fls=w/'runtime-probe-20261130.fls';transitive={}
  for line in fls.read_text().splitlines():
   if not line.startswith('INPUT '):continue
   ip=Path(line[6:]);ip=(ip if ip.is_absolute() else _olp_live_path(repo, ip)).resolve()
   if ip.is_file() and not ip.is_relative_to(w):transitive[str(ip)]=identity(ip)
  receipts.append({'recorder':identity(fls),'transitive_inputs':list(transitive.values()),'pass':n,'started_utc':start,'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':cmd,'cwd':str(loc),'exit':q.returncode,'log':identity(log),'before':before,'after':after})
  if before==after and n>1:break
 else:raise ValueError('probe convergence not established')
 return w/'runtime-probe-20261130.pdf',receipts

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[1]);ap.add_argument('--output-root',type=Path);ap.add_argument('--verify',action='store_true');a=ap.parse_args();r=a.repo.resolve();root=(a.output_root or r/'evidence/classical/rtl-successor-20261130-v2').resolve();root.mkdir(parents=True,exist_ok=True)
 receipt=root/'RUNTIME_PROBE_RECEIPT.json'
 if a.verify:
  d=json.loads(receipt.read_text());require(d['schema']=='openlogic-current-classical-paired-runtime-probe-20261130-v2','probe schema')
  for x in d['inputs']:
   p=Path(x['path']);require(identity(p)==x,'probe input drift: '+str(p))
  for label in ['primary','replay']:
   facts=inspect(root/label/'runtime-probe-20261130.pdf');require(facts==d[label],label+': recomputed geometry differs')
  require(d['primary']['pdf']['sha256']==d['replay']['pdf']['sha256'],'probe deterministic replay')
  for label in ['primary','replay']:
   for x in d['runs'][label][-1]['transitive_inputs']:require(identity(Path(x['path']))==x,'transitive input drift: '+x['path'])
   for run in d['runs'][label]:require(identity(Path(run['log']['path']))==run['log'],'probe log drift')
  print(json.dumps({'status':'PASS','cases':len(CASES),'recomputed_pdfs':2,'scope':d['scope']}));return
 (root/'runtime-probe-20261130.tex').write_text(source());(root/'PROBE_SPEC.json').write_text(json.dumps(CASES,ensure_ascii=False,indent=2)+'\n')
 inputs=[identity(Path(__file__).resolve()),identity(root/'runtime-probe-20261130.tex')]
 for p in sorted((r).glob('open-logic-*.tex')):
  if 'complete' not in p.name and 'closure-supplement' not in p.name:inputs.append(identity(p))
 for p in [r/'source/locale/ar-classical/open-logic-build-input-fixes-20261130.lua',r/'fonts/scheherazade-2.100/Scheherazade-Regular.ttf',r/'fonts/scheherazade-2.100/Scheherazade-Bold.ttf',r/'source/locale/ar/fonts/vendor/xits-1.302/XITSMath-Regular.otf']:inputs.append(identity(p))
 with open(str(Path(tempfile.gettempdir())/'openlogic-classical-tex-20261130.lock'),'w') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX);primary,pr=compile_probe(r,root,'primary');pf=inspect(primary);replay,rr=compile_probe(r,root,'replay');rf=inspect(replay)
 require(pf['pdf']['sha256']==rf['pdf']['sha256'],'probe replay PDF bytes differ')
 require(pr[-1]['transitive_inputs']==rr[-1]['transitive_inputs'],'probe replay transitive input inventories differ')
 for x in inputs:require(identity(Path(x['path']))==x,'probe input changed during run')
 out={'schema':'openlogic-current-classical-paired-runtime-probe-20261130-v2','status':'PASS','scope':'Fresh forty-two-case paired LTR/RTL geometry fixture using the current production preamble; not the absent historical v7 fixture. Full-reader visual acceptance is a separate journal.','inputs':inputs,'guard':'exclusive Unix flock; canonical LuaLaTeX and production preamble','primary':pf,'replay':rf,'runs':{'primary':pr,'replay':rr}}
 receipt.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'PASS','cases':len(CASES),'pages_each':len(CASES),'replay_sha256':pf['pdf']['sha256']}))
if __name__=='__main__':main()
