"""Checks for the brand package. env: B P"""
import os,glob,re,subprocess,tempfile,filecmp,xml.dom.minidom as X,pymupdf
B=os.environ['B'];P=os.environ['P'];bad=[]; ck=lambda c,m:None if c else bad.append(m)
for t in('SVG','PDF','PNG'):
    c=filecmp.dircmp(f'{P}/01_Precision/{t}',f'{B}/01_Logo/{t}'); ck(not(c.left_only or c.right_only) and not filecmp.cmpfiles(c.left,c.right,c.common_files,False)[1],t+' logo differs from approved')
sv=glob.glob(B+'/**/*.svg',recursive=True)
for f in sv: X.parse(f); ck(not re.search('<image|<filter',open(f).read()),f)
d=pymupdf.open(B+'/Gleamup_Brand_Guidelines.pdf'); ck(len(d)==42,'pages'); ck(not sum(len(p.get_images()) for p in d),'raster in guidelines'); ck(sum(len(p.get_links()) for p in d)>=36,'contents links')
tx=' '.join(p.get_text() for p in d); fn={f[3] for p in d for f in p.get_fonts()}; print('pdf fonts',fn)
for f in glob.glob(B+'/05_Templates/Business_Card/*.pdf'):
    c=pymupdf.open(f); s=b''.join(c.xref_stream(x) for x in range(1,c.xref_length()) if c.xref_is_stream(x)); ck(not re.search(rb'\b(rg|RG)\b',s) and len(c)==2,f)
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',t]+glob.glob(B+'/05_Templates/Letterhead_and_Invoice/*.docx'),capture_output=True)
    o=glob.glob(t+'/*.pdf'); ck(len(o)==4,'docx convert')
    for f in o:
        p=pymupdf.open(f); ck(len(p)==1,f); i=p[0].get_image_info()[0]['bbox'][0]; w=p[0].get_text('words')[0][0]; ck(abs(i-w)<1.5,f'logo/text edge {i} {w}')
print(len(sv),'svg;',len(bad),'failures',bad)
