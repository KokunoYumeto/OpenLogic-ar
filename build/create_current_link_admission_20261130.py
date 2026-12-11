#!/usr/bin/env python3
"""Construct the finite, SHA-bound current link successor after glyph audit.

Only the five observed split citation-author slivers and the three original
whole-line URL collision identities are admitted automatically here. Any
generic-inference exception requires a separately supplied exact witness row.
The unchanged repair code rechecks every witness against the actual PDF.
"""
from pathlib import Path
import argparse,hashlib,json
import repair_rtl_link_rects_letter_ar as original

CITATIONS={'cite.ButtonLT1':'Button','cite.Sigmund2007':'Sigmundetal.','cite.Russell1967':'Russell','cite.Russell1905':'Russell','cite.RussellND':'Russell'}
def require(v,m):
    if not v:raise ValueError(m)
def ident(p):
    b=p.read_bytes();return {'path':str(p.resolve()),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def main():
    p=argparse.ArgumentParser();p.add_argument('--reader-diagnostic',type=Path,required=True);p.add_argument('--closure-diagnostic',type=Path,required=True);p.add_argument('--explicit-spans',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();require(not a.output.exists(),'Refusing admission overwrite');extra=json.loads(a.explicit_spans.read_text())['spans'] if a.explicit_spans else [];used=[];components={}
    for role,path in [('reader',a.reader_diagnostic),('supplement',a.closure_diagnostic)]:
        d=json.loads(path.read_text());require(d['schema']=='openlogic-current-classical-link-diagnostic-20261130-v1' and d['role']==role,'Wrong diagnostic scope');raw=Path(d['input']['path']);actual=ident(raw);require(actual==d['input'],'Diagnostic raw PDF identity drift');spans=[]
        for x in d['generic_exceptions']:
            matches=[s for s in extra if s['role']==role and s['page']==x['page'] and s['target']==x['target'] and s['old_rect']==x['old_rect'] and s['annotation_colour']==x['annotation_colour']]
            require(len(matches)==1,'Unadmitted generic exception: '+str((role,x['page'],x['target'])));spans+=matches;used+=matches
        observed=[]
        for x in d['narrow_rectangle_reviews']:
            require(role=='reader' and x['target'] in CITATIONS,'Unknown narrow rectangle requires independent review: '+repr(x));expected=CITATIONS[x['target']];chars=x['band_chars'];coloured=[c for c in chars if original.CORE.colours_match(c['non_stroking_color'],x['annotation_colour'])];runs=original.CORE.group_runs(coloured,chars)
            matches=[g for g in runs if g['text'].replace(' ','')==expected and abs(g['x1']+1-x['old_rect'][2])<.03]
            require(len(matches)==1,'Citation author witness ambiguous or changed: '+x['target']);g=matches[0]
            span={'role':role,'page':x['page'],'target':x['target'],'old_rect':x['old_rect'],'annotation_colour':x['annotation_colour'],'glyph_x0':g['x0'],'glyph_x1':g['x1'],'text_ascii':original.CORE.text_ascii(g['text']).replace(' ',''),'new_x0':g['x0']-1,'new_x1':g['x1']+1,'force_scan':True,'malformation_kind':'audited-undersized','method':'exact-current-source-citation-author-glyph-span','source_scope':'Author fragment in the source bibliography citation matching this unchanged target key; original annotation only encloses the right-edge padding.'}
            if x.get('target_file') is not None:span['target_file']=x['target_file']
            spans.append(span);observed.append(x['target'])
        if role=='reader':require(sorted(observed)==sorted(CITATIONS),'Exact five citation sliver census changed')
        else:require(not observed,'Unexpected closure slivers')
        collisions=d['valid_uri_width_collision_candidates']
        allowed={x['uri']:x for x in original.AUDITED_VALID_WIDTH_COLLISIONS}
        for x in collisions:
            require(role=='reader' and x['uri'] in allowed,'Unknown URI-width collision');old=allowed[x['uri']];require(x['annotation_colour']==old['annotation_colour'] and all(original.close(v,w) for v,w in zip(x['rect'],old['rect'])),'URI-width collision geometry changed beyond page rebinding')
        if role=='reader':require({x['uri'] for x in collisions}==set(allowed),'Original exact three URI collision census changed')
        else:require(not collisions,'Unexpected closure URI collision')
        components[role]={'input':actual,'pages':d['pages'],'expected_malformed_count':d['malformed_count']+len(d['narrow_rectangle_reviews']),'audited_spans':spans,'valid_width_collisions':collisions,'diagnostic':ident(path),'generic_inference_passes':len(d['generic_inference_passes']),'generic_exceptions_with_exact_witnesses':len(d['generic_exceptions'])}
    require(len(used)==len(extra),'Unused explicit fallback span');out={'schema':'openlogic-current-classical-link-admission-20261130-v1','status':'PASS','ai_provenance':'GPT-6 Astra Pro (OpenAI); ChatGPT Pro mode; effort not separately exposed.','scope':'Exact current PDF identities, unchanged strict generic inference, finite audited citation-author slivers, unchanged whole-line URI collisions with current page identities, and separately supplied exact glyph witnesses. No tolerance or unknown-rectangle rule is relaxed.','components':components,'explicit_witness_source':ident(a.explicit_spans) if a.explicit_spans else None};a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'PASS','counts':{k:v['expected_malformed_count'] for k,v in components.items()}}))
if __name__=='__main__':main()
