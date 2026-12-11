#!/usr/bin/env python3
"""Collect exact current link geometry for finite successor review.

This diagnostic does not approve fallback spans. It runs the original strict
generic inference and records complete baseline glyph evidence for exceptions
and narrow rectangles. A separate exact admission must select/validate spans.
"""
from pathlib import Path
from collections import defaultdict
import argparse,hashlib,json
import pdfplumber
from pypdf import PdfReader
import repair_rtl_link_rects_letter_ar as repair

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();pdf=a.input.resolve();role=repair.document_role(pdf);reader=PdfReader(str(pdf),strict=True);collisions=[];small=[]
    for i,page in enumerate(reader.pages):
        for j,ref in enumerate(page.get('/Annots',[])):
            ob=ref.get_object()
            if str(ob.get('/Subtype'))!='/Link':continue
            rect=repair.CORE.rect_values(ob);action=ob.get('/A');act=action.get_object() if action else {};w=rect[2]-rect[0]
            if any(repair.close(w,v) for v in repair.EXPECTED_INFLATIONS) and str(act.get('/S'))=='/URI':
                if rect[0]<0 or rect[2]>612:raise ValueError('Out-of-page URI remains: '+str(i+1))
                collisions.append({'role':role,'page':i+1,'uri':str(act.get('/URI')),'rect':rect,'annotation_colour':list(repair.CORE.colour_tuple(ob.get('/C')))})
            if w<3 and str(act.get('/S')) in ['/GoTo','/GoToR']:small.append({'page_index':i,'annotation_index':j,'annot':ob})
    repair.AUDITED_VALID_WIDTH_COLLISIONS=tuple(collisions);repair.AUDITED_SPANS=()
    bad,sigs=repair.scan_bad_annotations(reader,expected_count=None,role=role);by_page=defaultdict(list)
    for x in bad:by_page[x['page_index']].append(('malformed',x))
    for x in small:by_page[x['page_index']].append(('narrow-review',x))
    good=[];exceptions=[];narrow=[]
    with pdfplumber.open(str(pdf)) as plumber:
        for idx,entries in sorted(by_page.items()):
            chars=plumber.pages[idx].chars;annots=[x.get_object() for x in reader.pages[idx].get('/Annots',[])]
            for kind,x in entries:
                ob=x['annot'];rect=repair.CORE.rect_values(ob);info={'page':idx+1,'annotation_index':x['annotation_index'],'target':repair.target_destination(ob),'target_file':repair.target_file(ob),'old_rect':rect,'annotation_colour':list(repair.CORE.colour_tuple(ob.get('/C')))}
                if kind=='malformed':
                    try:good.append(repair.CORE.infer_mapping(idx+1,x['annotation_index'],ob,annots,chars,612,792));continue
                    except RuntimeError as e:info['inference_error']=str(e)
                info['band_chars']=[{k:c.get(k) for k in ['text','x0','x1','top','bottom','non_stroking_color']} for c in chars if 792-rect[3]-.5 <= (float(c['top'])+float(c['bottom']))/2 <=792-rect[1]+.5]
                info['same_target']=[{'annotation_index':j,'rect':repair.CORE.rect_values(o)} for j,o in enumerate(annots) if repair.target_destination(o)==info['target']]
                (exceptions if kind=='malformed' else narrow).append(info)
            plumber.pages[idx].close()
    result={'schema':'openlogic-current-classical-link-diagnostic-20261130-v1','status':'DIAGNOSTIC_REQUIRES_ADMISSION','role':role,'input':{'path':str(pdf),'bytes':pdf.stat().st_size,'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest()},'pages':len(reader.pages),'malformed_count':len(bad),'width_signatures':dict(sigs),'generic_inference_passes':good,'generic_exceptions':exceptions,'narrow_rectangle_reviews':narrow,'valid_uri_width_collision_candidates':collisions}
    a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':result['status'],'malformed':len(bad),'generic_pass':len(good),'exceptions':len(exceptions),'narrow':len(narrow),'uri_collisions':len(collisions)}))
if __name__=='__main__':main()
