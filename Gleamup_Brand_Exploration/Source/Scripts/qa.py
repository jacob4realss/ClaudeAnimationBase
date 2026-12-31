"""Programmatic checks on the delivered files. Prints a report; exits 1 on any failure."""
import os,re,sys,glob,io,subprocess; import xml.etree.ElementTree as ET; import numpy as np; from PIL import Image; import pathops; from fontTools.svgLib.path import parse_path; import pymupdf, cairosvg
R=os.environ['P']; bad=[]; n=0
SV=sorted(glob.glob(R+'/0[1-4]*/SVG/*.svg'))
ALLOWED={'svg','title','path','g','rect'}
def px(svg,w=600): return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_width=w))).convert('RGBA'))
for f in SV:
    t=open(f).read(); r=ET.fromstring(t); tags={e.tag.split('}')[1] for e in r.iter()}
    if tags-ALLOWED: bad.append((f,'elements',tags-ALLOWED))
    if re.search(r'filter|gradient|href|font|style|stroke|opacity',t): bad.append((f,'forbidden attr'))
    vb=[float(v) for v in r.get('viewBox').split()]; b=[1e9,1e9,-1e9,-1e9]
    for e in r.iter():
        if e.tag.endswith('path'):
            p=pathops.Path(); parse_path(e.get('d'),p.getPen(allow_open_paths=True) if 0 else p.getPen()); q=p.bounds
            b=[min(b[0],q[0]),min(b[1],q[1]),max(b[2],q[2]),max(b[3],q[3])]
            if any(abs(x)>1e5 for x in q): bad.append((f,'coords'))
    if 'avatar' not in f and max(abs(b[0]),abs(b[1]),abs(b[2]-vb[2]),abs(b[3]-vb[3]))>.6: bad.append((f,'bounds',b,vb))
    if f.endswith('_black.svg'):   # winding independence = no missing counters under either fill rule
        a=px(t); c=px(t.replace('<path ','<path fill-rule="evenodd" ')); dlt=(np.abs(a.astype(int)-c)[...,3]>40).sum()
        if dlt: bad.append((f,'fill-rule',int(dlt)))
    n+=1
print('SVG checked:',n)
PN=glob.glob(R+'/0[1-4]*/PNG/*.png'); 
for f in PN:
    im=Image.open(f); w=int(re.search(r'_(\d+)\.png',f)[1])
    if im.size[0]!=w or im.mode!='RGBA': bad.append((f,im.size,im.mode))
for f in PN:
    if f.endswith('_1024.png') and 'avatar' not in f and np.array(Image.open(f))[...,3].min()!=0: bad.append((f,'not transparent'))
print('PNG checked:',len(PN))
pd=glob.glob(R+'/**/*.pdf',recursive=True)
for f in pd:
    D=pymupdf.open(f)
    if sum(len(p.get_images()) for p in D): bad.append((f,'raster in pdf'))
print('PDF checked:',len(pd))
L=lambda h:sum(c*((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for c,v in zip((.2126,.7152,.0722),[int(h[i:i+2],16)/255 for i in(1,3,5)]))
cr=lambda a,b:(max(L(a),L(b))+.05)/(min(L(a),L(b))+.05)
print('Contrast');[print(f'  {nm}: {cr(a,b):.1f}:1') for nm,a,b in [('Precision ink / warm white','#151716','#F6F5F0'),('Precision ink / sage','#151716','#A8B9A3'),('Fresh aubergine / pink','#321633','#FFB9D5'),('Fresh aubergine / tangerine','#321633','#FF642E'),('Fresh tangerine / pink (not allowed)','#FF642E','#FFB9D5'),('Authority white / petrol','#FFFFFF','#003F47'),('Authority citron / petrol','#D2EB54','#003F47'),('Authority citron / white (not allowed)','#D2EB54','#FFFFFF'),('After Hours ivory / espresso','#F3EEE5','#281D19')]]
# thinnest horizontal/vertical runs of the small-size wordmarks, for embroidery
print('Embroidery estimate, small version at 90 mm wide')
for d,s in [('01_Precision','precision'),('02_Fresh_Club','fresh_club'),('03_Authority','authority'),('04_After_Hours','after_hours')]:
    a=px(open(f'{R}/{d}/SVG/gleamup_{s}_small_black.svg').read(),2700)[...,3]>128; runs=[]
    for m in (a,a.T):
        for row in m[::7]:
            e=np.flatnonzero(np.diff(np.concatenate(([0],row.astype(int),[0])))); runs+=list(e[1::2]-e[::2])
    runs=np.array(runs); print(f'  {d}: 5th-percentile stroke {np.percentile(runs,5)/30:.2f} mm')
print('FAILURES:',len(bad)); [print(' ',b) for b in bad[:20]]; sys.exit(bool(bad))
