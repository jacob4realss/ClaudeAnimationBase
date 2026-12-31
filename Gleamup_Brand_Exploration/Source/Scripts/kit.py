"""Working brand kit for Precision: logos, app icons, icons, tokens, fonts, stationery, signature, social, motion."""
import re,os,shutil,json,cairosvg,pymupdf; from comp import *; from icons import IC,svg_inner; from PIL import Image,ImageDraw
from docx import Document; from docx.shared import Mm,Pt,RGBColor
B=os.environ['B']; mk=lambda *p:(os.makedirs(os.path.join(B,*p),exist_ok=True),os.path.join(B,*p))[1]
INK,WH,SG,DS,ST='#151716','#F6F5F0','#A8B9A3','#4A5746','#DEDCD2'; k='precision'
# ---- 01 logo
src=f'{ROOT}/01_Precision'
for t in ('SVG','PNG','PDF'): shutil.copytree(f'{src}/{t}',mk('01_Logo')+'/'+t,dirs_exist_ok=True)
ai=mk('01_Logo','App_Icons'); av=open(f'{src}/SVG/gleamup_precision_avatar_ink.svg').read()
sm=svg(1000,1000,logo(k,'symbol_small','reversed',514,500,w=700,ax=.5,ay=.5),INK); open(ai+'/favicon.svg','w').write(sm)
for n in (16,32,48): cairosvg.svg2png(bytestring=sm.encode(),write_to=f'{ai}/favicon-{n}.png',output_width=n,output_height=n)
for n in (180,192,512): cairosvg.svg2png(bytestring=av.encode(),write_to=f'{ai}/icon-{n}.png',output_width=n,output_height=n)
Image.open(f'{ai}/favicon-48.png').save(f'{ai}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
# ---- 02 colour
C=[('ink','Ink Black',INK,(17,5,13,100)),('white','Warm White',WH,(0,0,3,4)),('sage','Muted Sage',SG,(25,7,31,15)),('deep-sage','Deep Sage',DS,(26,5,37,73)),('stone','Stone',ST,(0,0,6,15))]
c=mk('02_Colour'); open(c+'/gleamup-colours.css','w').write(':root {\n'+''.join(f'  --gleamup-{a}: {h};\n' for a,_,h,_ in C)+'}\n')
json.dump({a:{'name':n,'hex':h,'rgb':[int(h[i:i+2],16) for i in(1,3,5)],'cmyk_starting_point':list(q)} for a,n,h,q in C},open(c+'/gleamup-colours.json','w'),indent=2)
open(c+'/gleamup-swatches.svg','w').write(svg(1000,200,''.join(f'<rect id="{a}" x="{i*200}" width="200" height="200" fill="{h}"/>' for i,(a,_,h,_) in enumerate(C))))
# ---- 03 fonts
fd=mk('03_Fonts'); shutil.copy(f'{FONTS}/InterTight.ttf',fd+'/InterTight-Variable.ttf'); shutil.copy(f'{ROOT}/Source/Font_Licenses/OFL_InterTight.txt',fd+'/OFL.txt')
for nm,w in (('Regular',400),('Medium',500),('SemiBold',600)):
    f=instantiateVariableFont(TTFont(f'{FONTS}/InterTight.ttf'),{'wght':w},updateFontNames=True); f.save(f'{fd}/InterTight-{nm}.ttf')
# ---- 04 icons
ic=mk('04_Icons'); 
for q in IC: open(f'{ic}/gleamup-icon-{q}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><title>{IC[q][0]}</title>{svg_inner(q,INK)}</svg>')
# ---- 05 templates : cards
T_=mk('05_Templates','Business_Card')
def live(s,x,y,sz,f,w=450): return f'<text x="{x}" y="{y}" font-family="Inter Tight, Arial, sans-serif" font-size="{sz}" font-weight="{w}" fill="{f}">{s}</text>'
def card(w,h,bl,side,edit=False):
    "millimetre units, bleed included"
    W,H=w+2*bl,h+2*bl; tt=(lambda s,x,y,sz,f,w=450:live(s,x,y,sz,f,w)) if edit else (lambda s,x,y,sz,f,w=450:tx(s,x,y,sz,f,wght=w)); m=bl+6
    if side=='front': bg,b=WH,logo(k,'primary','color',W/2,H/2,w=w*.52,ax=.5,ay=.43)
    else:
        bg=INK; b=logo(k,'symbol','reversed',m,m,h=9); y=bl+h-6
        b+=tt('Name Surname',m,y-4.1,2.9,WH,600)+tt('Role',m,y,2.9,SG); x=bl+w*.5
        b+=tt('000 000 0000',x,y-8.2,2.9,WH)+tt('name@website',x,y-4.1,2.9,WH)+tt('website',x,y,2.9,WH)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{b}</svg>'
for nm,w,h,bl in (('EU_85x55mm',85,55,3),('US_3.5x2in',88.9,50.8,3.175)):
    out=pymupdf.open()
    for sd in ('front','back'):
        open(f'{T_}/Business_Card_{nm}_{sd}_editable.svg','w').write(card(w,h,bl,sd,True))
        p=pymupdf.open(stream=cairosvg.svg2pdf(bytestring=card(w,h,bl,sd).encode()),filetype='pdf'); out.insert_pdf(p)
    mm=72/25.4
    # device CMYK: swap every fill for its documented build
    cm=[([int(h[i:i+2],16)/255 for i in(1,3,5)],q) for _,_,h,q in C]
    def sw(m):
        v=[float(x) for x in m[0].split()[:3]]; q=min(cm,key=lambda t:sum((a-b)**2 for a,b in zip(t[0],v))); assert sum(abs(a-b) for a,b in zip(q[0],v))<.02,v
        return (' '.join(f'{x/100:g}' for x in q[1])+(' k' if m[0].split()[3]==b'rg' else ' K')).encode()
    for x in range(1,out.xref_length()):
        if out.xref_is_stream(x):
            z=out.xref_stream(x); n=re.sub(rb'[\d.]+ [\d.]+ [\d.]+ (rg|RG)\b',sw,z)
            if n!=z: out.update_stream(x,n)
        o=out.xref_object(x)
        if '/DeviceRGB' in o: out.update_object(x,o.replace('/DeviceRGB','/DeviceCMYK'))
    for p in out: 
        r=p.rect; t=pymupdf.Rect(bl*mm,bl*mm,r.width-bl*mm,r.height-bl*mm); p.set_bleedbox(r); p.set_trimbox(t)
    out.save(f'{T_}/Business_Card_{nm}_print.pdf')
# ---- letterhead / invoice docx
L=mk('05_Templates','Letterhead_and_Invoice'); png=f'{src}/PNG/gleamup_precision_primary_color_2048.png'
def doc(size,invoice):
    D=Document(); s=D.sections[0]; s.page_width,s.page_height=(Mm(210),Mm(297)) if size=='A4' else (Mm(215.9),Mm(279.4))
    s.left_margin=Mm(25);s.right_margin=Mm(25);s.top_margin=Mm(48);s.bottom_margin=Mm(32);s.header_distance=Mm(16);s.footer_distance=Mm(12)
    st=D.styles['Normal']; st.font.name='Inter Tight'; st.font.size=Pt(10); st.font.color.rgb=RGBColor(0x15,0x17,0x16); st.paragraph_format.space_after=Pt(8); st.paragraph_format.line_spacing=1.35
    s.header.paragraphs[0].add_run().add_picture(png,width=Mm(42)); [s.header.paragraphs[0]._p.xpath('.//wp:inline')[0].set('dist'+q,'0') for q in 'TBLR']; f=s.footer.paragraphs[0]; r=f.add_run('Company address    000 000 0000    name@website    website'); r.font.size=Pt(8)
    if not invoice:
        for t in ('Date','Recipient name\nCompany\nAddress','Dear name,','Write the letter here. Keep to one page where you can. Say what will happen, when, and who to call.','Kind regards,','Name Surname\nRole'): D.add_paragraph(t)
    else:
        h=D.add_paragraph(); r=h.add_run('Invoice'); r.font.size=Pt(24); r.font.bold=False
        D.add_paragraph('Invoice number\nInvoice date\nPayment due'); D.add_paragraph('Billed to\nCompany\nAddress')
        rows=[('Service','Visits','Rate','Amount'),('Description of service','0','0.00','0.00'),('Description of service','0','0.00','0.00'),('Total','','','0.00')]
        t=D.add_table(rows=4,cols=4); ws=(Mm(82),Mm(22),Mm(28),Mm(28))
        from docx.oxml import OxmlElement; from docx.oxml.ns import qn
        cm=OxmlElement('w:tblCellMar')
        for q in('left','right'): e=OxmlElement('w:'+q); e.set(qn('w:w'),'0'); e.set(qn('w:type'),'dxa'); cm.append(e)
        t._tbl.tblPr.append(cm)
        for i,rw in enumerate(rows):
            for j,v in enumerate(rw):
                ce=t.cell(i,j); ce.width=ws[j]; p=ce.paragraphs[0]; p.paragraph_format.space_before=Pt(5); p.paragraph_format.space_after=Pt(5); r=p.add_run(v); r.font.bold=i in(0,3); p.alignment=2 if j else 0
                bd=OxmlElement('w:tcBorders'); e=OxmlElement('w:bottom'); [e.set(qn('w:'+a),b) for a,b in(('val','single'),('sz','8' if i in(0,2) else '4'),('color','151716' if i in(0,2) else 'DEDCD2'))]; bd.append(e); ce._tc.get_or_add_tcPr().append(bd)
        D.add_paragraph(); D.add_paragraph('Payment details\nAccount name, account number, reference')
    D.core_properties.author='Gleamup'; D.core_properties.title='Invoice' if invoice else 'Letterhead'; D.save(f'{L}/{"Invoice" if invoice else "Letterhead"}_{size}.docx')
for z in ('A4','US_Letter'): doc(z,0); doc(z,1)
# ---- signature
e=mk('05_Templates','Email_Signature'); cairosvg.svg2png(url=f'{src}/SVG/gleamup_precision_small_color.svg',write_to=e+'/gleamup-logo.png',output_width=360,background_color='#FFFFFF')
open(e+'/email-signature.html','w').write(f'''<!doctype html><meta charset="utf-8"><title>Gleamup email signature</title>
<table cellpadding="0" cellspacing="0" style="font:14px/20px 'Inter Tight',Arial,sans-serif;color:{INK}">
<tr><td style="padding-bottom:14px"><strong>Name Surname</strong><br><span style="color:{DS}">Role</span></td></tr>
<tr><td style="padding-bottom:18px">000 000 0000<br>name@website</td></tr>
<tr><td><img src="gleamup-logo.png" width="120" height="29" alt="Gleamup" style="display:block;border:0"></td></tr></table>''')
# ---- social
so=mk('05_Templates','Social')
def shapes(cx,base,H,f1,f2=None,slit=36/745):
    """the graphic system: half-disc, slit, square, in the logo's own proportions"""
    g=H*slit; R_=H/2
    return f'<path fill="{f1}" d="M{cx} {base-H}C{cx-R_*K:.2f} {base-H} {cx-R_} {base-R_-R_*K:.2f} {cx-R_} {base-R_}S{cx-R_*K:.2f} {base} {cx} {base}Z"/>'+f'<rect x="{cx+g:.2f}" y="{base-R_}" width="{R_}" height="{R_}" fill="{f2 or f1}"/>'
def post(n,w,h,edit):
    t=(lambda s,x,y,z,f,wg=500:live(s,x,y,z,f,wg)) if edit else (lambda s,x,y,z,f,wg=500:tx(s,x,y,z,f,wght=wg,track=-15))
    m=80
    if n=='statement': bg=SG; b=t('Headline in one',m,m+92,104,INK)+t('or two lines',m,m+204,104,INK)+logo(k,'primary','color',m,h-m,w=300,ay=1)
    if n=='graphic': bg=INK; b=shapes(w*.56,h,w*1.02,SG,WH)+logo(k,'primary','reversed',m,m,w=300)
    if n=='photo':
        s=w*.5-18*.5; bg=WH; b=f'<rect x="{w/2+9}" y="{h-w/2+9-0}" width="{w/2-9}" height="{w/2-9}" fill="{ST}"/><rect x="0" y="0" width="{w/2-9}" height="{h}" fill="{ST}"/>'+tx('Photo',w/2-9-150,60,28,DS)+tx('Photo',w/2+41,h-w/2+69,28,DS)
        b+=t('Caption in',w/2+41,130,60,INK)+t('two short lines',w/2+41,200,60,INK)+logo(k,'primary','color',w/2+41,h-w/2-60,w=300,ay=1)
    if n=='story': bg=SG; b=shapes(w*.52,h,w*1.1,INK,WH)+t('Headline in one',m,500,104,INK)+t('or two lines',m,612,104,INK)+logo(k,'primary','color',m,250,w=300,ay=1)
    return svg(w,h,b,bg)
POST={n:(1080,1920 if n=='story' else 1350) for n in ('statement','graphic','photo','story')}
if __name__=='__main__':
    for n,(w,h) in POST.items():
        open(f'{so}/social-{n}_editable.svg','w').write(post(n,w,h,True)); cairosvg.svg2png(bytestring=post(n,w,h,False).encode(),write_to=f'{so}/social-{n}.png',output_width=w)
    for nm in ('sage','ink'): shutil.copy(f'{src}/PNG/gleamup_precision_avatar_{nm}_1024.png',f'{so}/profile-{nm}.png')
    # ---- motion
    G=shapes; w=precision(); R_=372.5; H=745; X=w[-1][1]+w[-1][0].bounds[2]; let=''.join(f'<path class="l" style="animation-delay:{1.05+i*.05:.2f}s" d="{d(T(q,x))}"/>' for i,(q,x,c) in enumerate(w[1:]))
    mo=mk('06_Motion'); open(mo+'/gleamup-logo-motion.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-200 -960 {X+400:.0f} 1400" role="img"><title>Gleamup</title><style>
.t{{transform-box:fill-box;transform-origin:50% 0;animation:c .5s cubic-bezier(.65,0,.2,1) .35s both}}.s{{animation:g .35s cubic-bezier(.2,0,0,1) .8s both}}.l{{animation:a .3s ease-out both}}
@keyframes c{{from{{transform:scaleY(1)}}to{{transform:scaleY(0)}}}}@keyframes g{{from{{transform:translateX(-38px)}}to{{transform:none}}}}@keyframes a{{from{{opacity:0}}to{{opacity:1}}}}
@media(prefers-reduced-motion:reduce){{.t,.s,.l{{animation-duration:.01s;animation-delay:0s!important}}}}</style>
<g fill="{INK}"><path d="{d(w[0][0]).split('Z')[0]}Z"/><path class="s" d="{'Z'.join(d(w[0][0]).split('Z')[1:])}"/><rect class="t" x="368" y="-736" width="366" height="380"/>{let}</g></svg>''')
