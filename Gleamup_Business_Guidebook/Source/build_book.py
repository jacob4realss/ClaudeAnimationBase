import subprocess,sys,pymupdf,os
import book; out=sys.argv[1]; h=os.environ['S']+'/book.html'; J=os.environ['S']+'/letter.mjs'
open(J,'w').write("import {createRequire} from 'module';const {chromium}=createRequire('/opt/node-tools/node_modules/')('playwright');const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[3],preferCSSPageSize:true,printBackground:true,outline:true,tagged:true});await b.close();")
pg=None
for _ in range(2):
    open(h,'w').write(book.html(pg)); subprocess.run(['node',J,h,out],check=True); d=pymupdf.open(out); q=[p for l,t,p in d.get_toc() if l==2 and t.strip()!='Contents']; assert len(q)==len(book.CH),q; pg=q
from PIL import Image; import io
for i,p in enumerate(pg):                       # full-bleed chapter pictures, 8.5 x 2.8 in
    if i+1 in book.PIC:
        f,y,_=book.PIC[i+1]; im=Image.open(book.I+f+'.jpg'); W,H=im.size; h=int(W*2.8/8.5); t=int((H-h)*float(y[:-1])/100); q=io.BytesIO(); im.crop((0,t,W,t+h)).save(q,'JPEG',quality=88); d[p-1].insert_image(pymupdf.Rect(0,0,612,201.6),stream=q.getvalue(),keep_proportion=False)
T=d.get_toc()
fix=[[1,'Cover',1],[1,'Contents',2]]+[[1,f'{i+1}. {n}',p] for i,((n,_),p) in enumerate(zip(book.CH,pg))]
d.set_toc(fix); d.set_metadata({'title':'How to start an office cleaning company in New Jersey','author':'Gleamup'}); d.save(out+'.t',garbage=3,deflate=True); d.close(); os.replace(out+'.t',out); print(pg)
