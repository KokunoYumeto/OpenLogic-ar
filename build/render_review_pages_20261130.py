#!/usr/bin/env python3
"""Render legible review pages and record decoded RGB pixel identities."""
from pathlib import Path
import argparse,csv,hashlib,json
import fitz
p=argparse.ArgumentParser();p.add_argument('--pdf',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--component',choices=['reader','closure','assembled'],required=True);p.add_argument('--start',type=int,default=1);p.add_argument('--end',type=int);p.add_argument('--dpi',type=int,default=150);a=p.parse_args();doc=fitz.open(a.pdf);end=a.end or len(doc);assert 1<=a.start<=end<=len(doc);a.out.mkdir(parents=True,exist_ok=True);pdfsha=hashlib.sha256(a.pdf.read_bytes()).hexdigest();manifest=a.out/(a.component+'-'+f'{a.start:04d}-{end:04d}'+'-pixels.tsv')
with manifest.open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['component','component_page','pdf_sha256','dpi','width','height','rgb_sha256','png_sha256','png_path'])
 for n in range(a.start,end+1):
  pix=doc[n-1].get_pixmap(dpi=a.dpi,colorspace=fitz.csRGB,alpha=False);assert pix.width>=1200,'review raster too narrow';out=a.out/(a.component+f'-{n:04d}.png');pix.save(out);w.writerow([a.component,n,pdfsha,a.dpi,pix.width,pix.height,hashlib.sha256(pix.samples).hexdigest(),hashlib.sha256(out.read_bytes()).hexdigest(),str(out)]);f.flush()
print(json.dumps({'status':'PASS','pdf_sha256':pdfsha,'pages_rendered':end-a.start+1,'range':[a.start,end],'manifest':str(manifest),'renderer':fitz.VersionBind}))
