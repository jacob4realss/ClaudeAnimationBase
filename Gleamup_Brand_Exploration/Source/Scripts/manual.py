"""Gleamup brand guidelines -> HTML -> vector PDF (1600 x 900 pages)."""
import base64; from kit import *; from scenes import *; from guides import FF,art,fitbox,sz; import diagrams as Dg
pages=[]; toc=[]
CSS=FF+f"""@page{{size:1600px 900px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font:400 20px/1.5 IT;color:{INK}}}
.p{{width:1600px;height:900px;position:relative;overflow:hidden;break-after:page;background:{WH}}}.p svg{{display:block}}.a{{position:absolute}}
.f{{position:absolute;left:64px;right:64px;bottom:36px;display:flex;justify-content:space-between;font-size:15px}}
h1{{font:500 44px/1.1 IT;letter-spacing:-.022em;text-wrap:balance}}h2{{font:600 20px/1.4 IT}}.L{{position:absolute;left:64px;top:60px;width:392px}}.L p{{margin-top:24px}}.L p+p{{margin-top:16px}}
.R{{position:absolute;left:528px;top:60px;width:1008px;height:740px}}.n{{font-size:16px;line-height:1.45;color:{DS}}}.g{{display:grid}}.c{{display:grid;place-items:center}}
table{{border-collapse:collapse;width:100%;font-size:18px}}td,th{{text-align:left;padding:13px 20px 13px 0;border-bottom:1px solid {ST};vertical-align:top;font-weight:400}}th{{font-weight:600;border-bottom-color:{INK}}}
a{{color:inherit;text-decoration:none}}"""
def page(body,bg=WH,fg=INK,foot=True,sec=''):
    n=len(pages)+1; pages.append(f'<section class="p" id="p{n}" style="background:{bg};color:{fg}">{body}'+(f'<div class="f"><span>{sec}</span><span>{n}</span></div>' if foot else '')+'</section>')
SEC=''
def section(t,bg,f1,f2,fg):
    global SEC; SEC=t; toc.append((1,t,len(pages)+1)); s=svg(1600,900,shapes(1090,900,800,f1,f2))
    page(f'<div class="a" style="inset:0">{s}</div><h1 class="a" style="left:64px;top:56px;font-size:88px">{t}</h1>',bg,fg,False)
def pg(title,paras,right,bg=WH,fg=INK):
    toc.append((2,title,len(pages)+1)); ps=''.join(f'<p>{x}</p>' for x in (paras if isinstance(paras,list) else [paras]))
    page(f'<div class="L"><h1>{title}</h1>{ps}</div><div class="R">{right}</div>',bg,fg,sec=SEC)
def full(title,s,cap,fg=INK,bg=WH):
    toc.append((2,title,len(pages)+1)); m=re.sub(r'^<svg [^>]*>','<svg width="1184" height="740" viewBox="0 0 1600 1000">',s); i=f'q{len(pages)}'
    m=re.sub(r'id="([^"]+)"',lambda q:f'id="{i}{q[1]}"',m); m=re.sub(r'url\(#([^)]+)\)',lambda q:f'url(#{i}{q[1]})',m)
    page(f'<div class="a" style="left:352px;top:60px">{m}</div><div class="a" style="left:64px;top:60px;width:256px"><h1 style="font-size:32px">{title}</h1><p style="margin-top:20px;font-size:18px">{cap}</p></div>',bg,fg,sec=SEC)
box=lambda x,y,w,h,bg,inner,cap='',ex='':f'<div class="a c" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};{ex}">{inner}</div>'+(f'<div class="a n" style="left:{x}px;top:{y+h+10}px;width:{w}px">{cap}</div>' if cap else '')
mock=lambda n:open(f'{ROOT}/01_Precision/Mockups/gleamup_precision_{n}.svg').read()
P_,S_='primary','symbol'
# ---------------------------------------------------------------- cover, contents
page(f'<div class="a" style="inset:0">{svg(1600,900,shapes(1090,900,800,INK,WH))}</div><div class="a" style="left:64px;top:64px">{art(k,P_,"color",w=260)}</div><div class="a" style="left:64px;bottom:60px;font:500 44px/1.1 IT;letter-spacing:-.022em">Brand<br>guidelines</div>',SG,INK,False)
page('@@TOC@@',sec='Contents')
# ---------------------------------------------------------------- brand
section('Brand',INK,SG,WH,WH)
pg('The idea',['A clean room is what is left when everything unnecessary has gone.','The logo works the same way. A G is reduced to two solids and one cut. The empty quarter above the square is the cleared surface.','Use this as the test for every design decision: take something away, and see whether it improved.'],
   ''.join(f'<div class="a" style="left:{i*346}px;top:210px"><svg width="300" height="300" viewBox="-20 -770 800 800">{b}</svg><div class="n" style="margin-top:24px">{c}</div></div>' for i,(b,c) in enumerate([
    (f'<path fill="{INK}" d="M363.5 -727C162.7 -727 0 -564.3 0 -363.5S162.7 0 363.5 0H727V-727Z"/>','A full block'),
    (f'<path fill="{INK}" d="M363.5 -727C162.7 -727 0 -564.3 0 -363.5S162.7 0 363.5 0H727V-363.5H363.5Z"/><rect x="367" y="-724" width="357" height="357" fill="none" stroke="{DS}" stroke-width="5" stroke-dasharray="14 12"/>','A quarter is cleared'),
    (f'<path fill="{INK}" d="{d(precision_G()[0])}"/>','One cut gives each part an edge')])))
pg('What people should feel','Four qualities, and what each one asks of a design. If a layout, a uniform or a letter fails one of these, change it.',
   '<table style="margin-top:4px"><tr><th style="width:190px">Quality</th><th style="width:400px">In practice</th><th>Avoid</th></tr>'+''.join(f'<tr><td><b style="font-weight:600">{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in [
   ('Precise','Things line up. Margins are equal. Times and amounts are exact.','Tilted type, near-alignments, vague promises'),('Calm','One message at a time, with room around it.','Badges, bursts, exclamation marks, crowded flyers'),('Trustworthy','Plain facts, a named person, a clear way to complain.','Claims without proof, invented awards or numbers'),('Fresh','Natural light, warm white, a field of sage.','Icy blue, sparkles, droplets, foam')])+'</table>')
pg('Voice',['We write the way a good supervisor talks: short, specific and polite.','Say what will happen, when, and who is responsible. If something went wrong, say so first, then say what we are doing about it.','The name is always written <b style="font-weight:600">Gleamup</b> in text: one word, capital G, no other capitals.'],
   '<table style="margin-top:4px"><tr><th style="width:50%">Write</th><th>Not</th></tr>'+''.join(f'<tr><td>{a}</td><td style="color:{DS}">{b}</td></tr>' for a,b in [
   ('We clean between 6 and 8 pm, after your team has left.','We offer flexible, tailored scheduling solutions.'),('We missed the third-floor kitchen last night. It will be done by noon today.','We apologise for any inconvenience caused.'),('Your cleaner on Tuesdays is [name]. Call [name] if anything is not right.','Our dedicated team is always here for you!'),('Desks, floors, kitchens and washrooms, every weekday.','A comprehensive suite of premium cleaning services.'),('Gleamup','GleamUp, Gleam Up, GLEAMUP, gleamup')])+'</table><p class="n" style="margin-top:20px">Times, places and names in these examples are placeholders.</p>')
# ---------------------------------------------------------------- logo
section('Logo',SG,INK,WH,INK)
pg('Primary logo',['This is the logo. Use it first and most often.','The G and the letters are one piece of artwork. Never type the letters and never rebuild the G.',f'<span class="n">01_Logo / SVG / gleamup_precision_primary_color.svg</span>'],f'<div class="c" style="height:740px">{art(k,P_,"color",w=880)}</div>')
pg('Symbol',['The symbol is the G on its own. Use it where the full name does not fit or already appears nearby: a profile picture, an app icon, a stamp on equipment.','Until people know it, keep the full logo somewhere in the same view.'],
   box(0,0,496,740,SG,art(k,S_,'color',h=250))+box(512,0,496,362,INK,art(k,S_,'reversed',h=130))+box(512,378,496,362,'#FFFFFF',art(k,S_,'black',h=130)))
c_=sz(Dg.cons('precision')).replace('<svg ','<svg width="760" height="667" ',1).replace(Dg.C_,DS)
pg('Construction',['Cap height is 727 units. The half-disc is 9 units taller at the top and bottom so that it looks the same height as the flat letters.','The square is half the cap height. The slit is 36 units.','These values explain the artwork. They are not instructions for redrawing it.'],f'<div style="margin:30px 0 0 80px">{c_}</div>')
cl=Dg.clear('precision').replace(Dg.C_,DS).replace('fill-opacity=".14"','fill-opacity=".22"').replace('<svg ','<svg width="1008" height="420" ',1).replace('#000000',INK).replace('#000"',INK+'"')
pg('Clear space',['Keep an area the size of the square clear on every side. No text, edge, fold or other logo goes inside it.','For the symbol alone, use half the square.'],f'<div style="margin-top:160px">{cl}</div>')
pg('Size and version',['Small sizes need wider openings, or the slit closes up. The small version is drawn for this; it is not the primary logo scaled down.','Never use the logo below its minimum.'],
   '<table style="margin-top:4px"><tr><th style="width:290px">Version</th><th style="width:240px">On screen</th><th style="width:240px">In print</th><th>Example</th></tr>'+''.join(f'<tr style="height:128px"><td style="vertical-align:middle">{a}</td><td style="vertical-align:middle">{b}</td><td style="vertical-align:middle">{c}</td><td style="vertical-align:middle">{e}</td></tr>' for a,b,c,e in [
   ('Primary logo','Over 180 px wide','Over 40 mm wide',art(k,P_,'color',w=200)),('Small logo','80 to 180 px wide','18 to 40 mm wide',art(k,'small','color',w=100)),('Symbol','Over 48 px','Over 12 mm',art(k,S_,'color',h=64)),('Small symbol','16 to 48 px','5 to 12 mm',art(k,'symbol_small','color',h=24))])+'</table>')
pg('Colour versions',['The logo is always one colour. The two parts of the G are never coloured differently.','Use the black and white files for one-colour printing, stamps, engraving and vinyl.'],
   box(0,0,496,320,WH,art(k,P_,'color',w=300),'Ink on Warm White',f'box-shadow:inset 0 0 0 1px {ST}')+box(512,0,496,320,INK,art(k,P_,'reversed',w=300),'Warm White on Ink')+box(0,378,328,320,SG,art(k,P_,'color',w=220),'Ink on Sage')+box(340,378,328,320,'#FFFFFF',art(k,P_,'black',w=220),'Black on white')+box(680,378,328,320,'#000000',art(k,P_,'white',w=220),'White on black'))
grid=lambda n:''.join(f'<rect x="{x}" y="{y}" width="46" height="46" fill="{INK if (x+y)//46%2 else WH}"/>' for x in range(0,328,46) for y in range(0,300,46))
no=lambda i:box(i%3*340,i//3*370,328,300,NO[i][0],NO[i][1],NO[i][2],'overflow:hidden;position:absolute')
W2=220
wm=lambda cw='color',w=W2:art(k,P_,cw,w=w)
NO=[('#C9B8A0',wm(),'Any ground outside the palette'),(DS,wm(),'Too little contrast'),('#fff',f'<div style="position:relative"><svg width="328" height="300">{grid(0)}</svg><div class="a" style="left:54px;top:124px">{wm()}</div></div>','A busy pattern or photo'),
    (f'linear-gradient(120deg,{SG},{WH} 60%,#8aa0b8)',wm(),'A gradient'),(WH,f'<div style="background:#fff;border-radius:40px;padding:26px 34px;border:1px solid {ST}">{wm()}</div>','A badge or box around the logo'),(SG,wm('white'),'White on Sage')]
pg('Backgrounds to avoid',['Put the logo on Warm White, Ink, Sage, or plain white.','On a photograph, use it only where the area behind it is even in tone. If you have to look for the logo, move it.'],''.join(no(i) for i in range(6)))
s_=re.sub
t_,Wv,Hv=raw(k,P_,'color'); vb=f'viewBox="0 0 {Wv:g} {Hv:g}"'
G_,rest=precision_G()[0],T(U(*[T(q,x) for q,x,_ in precision()[1:]]),0,0)
raw2=lambda inner,w=W2,h=None:f'<svg width="{w}" height="{h or w*Hv/Wv:.0f}" viewBox="0 -745 {Wv:g} {Hv:g}" preserveAspectRatio="none">{inner}</svg>'
MIS=[(raw2(f'<path fill="{SG}" d="{d(G_)}"/><path fill="{INK}" d="{d(rest)}"/>'),'Do not colour the G separately'),(raw2(f'<path fill="{INK}" d="{d(G_)}{d(rest)}"/>',220,96),'Do not stretch or squash'),(f'<div style="transform:rotate(-12deg)">{wm()}</div>','Do not tilt'),
     (raw2(f'<path fill="none" stroke="{INK}" stroke-width="34" d="{d(G_)}{d(rest)}"/>'),'Do not outline'),(f'<div style="display:flex;align-items:baseline;gap:4px;font:500 46px/1 Georgia,serif">{art(k,S_,"color",h=36)}<span>leamup</span></div>','Do not retype the letters'),
     (raw2(f'<path fill="{INK}" d="{d(precision_G(slit=150)[0])}{d(T(rest,114))}"/>').replace(vb.split('"')[1].replace('0 0','0 -745'),f'0 -745 {Wv+114:g} {Hv:g}'),'Do not change the slit'),(f'<div style="position:relative"><div class="a" style="left:7px;top:7px">{raw2(f'<path fill="#b9b8b2" d="{d(G_)}{d(rest)}"/>')}</div><div style="position:relative">{wm()}</div></div>','Do not add effects'),
     (f'<div>{wm()}<div style="font-size:17px;margin-top:-4px;text-align:center">Office experts since 0000</div></div>','Do not add lines of text'),(f'<div style="display:flex;align-items:center;gap:14px">{art(k,S_,"color",h=52)}{wm(w=190)}</div>','Do not place symbol and logo side by side')]
pg('Misuse',['Each of these weakens the logo or makes it harder to recognise.','If the files do not cover what you need, ask before you make something new.'],''.join(box(i%3*340,i//3*248,328,190,'#FFFFFF',a,b) for i,(a,b) in enumerate(MIS)))
pg('Descriptor and partners',['The descriptor version adds CLEANING SERVICES. Use it where the reader may not know what we do: a first advert, a directory, a vehicle. Below 60 mm wide, leave it off.','With another company\u2019s logo, match visual size, separate them with two squares of space, and use no dividing line.'],
   box(0,0,1008,350,'#FFFFFF',art(k,'descriptor','color',w=460),'With descriptor')+box(0,400,1008,290,'#FFFFFF',f'<div style="display:flex;align-items:center;gap:52px">{art(k,P_,"color",w=300)}<div style="width:210px;height:56px;background:{ST};display:grid;place-items:center;font-size:17px">Partner logo</div></div>','With a partner'))
# ---------------------------------------------------------------- colour
section('Colour',WH,SG,INK,INK)
cm={a:q for a,_,_,q in C}
sw=''
for (a,n,h,q),(x,y,w,hh) in zip(C,[(0,0,496,380),(512,0,496,380),(0,396,496,344),(512,396,240,344),(768,396,240,344)]):
    fgc=WH if a in('ink','deep-sage') else INK; r=[int(h[i:i+2],16) for i in(1,3,5)]
    sw+=f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px;background:{h if a!="white" else "#F6F5F0"};color:{fgc};padding:24px;{"box-shadow:inset 0 0 0 1px "+ST if a=="white" else ""}"><h2>{n}</h2><div style="font-size:17px;margin-top:8px">{h}<br>RGB {r[0]} {r[1]} {r[2]}<br>CMYK {" ".join(map(str,q))}</div></div>'
pg('Palette',['Ink, Warm White and Sage are the brand. Deep Sage and Stone support them: secondary text, table rules, image placeholders.','CMYK values are calculated for coated US web stock (SWOP). Treat them as a first proof, and have the printer match the screen colour to a swatch. No Pantone reference has been chosen yet.'],sw)
bar=lambda ps:'<div style="display:flex;height:120px">'+''.join(f'<div style="width:{w}%;background:{h};{"box-shadow:inset 0 0 0 1px "+ST if h==WH else ""}"></div>' for h,w in ps)+'</div>'
pg('Proportion',['Most of any layout is empty. Choose one of these three balances for a whole piece and keep to it.','Sage always covers a full area. On light grounds it is never used for text or thin lines.'],
   ''.join(f'<div style="margin-bottom:46px"><h2 style="margin-bottom:12px">{t} <span style="font-weight:400;color:{DS}">{u}</span></h2>{bar(p)}</div>' for t,u,p in [('Everyday','letters, invoices, website, cards',[(WH,72),(INK,18),(SG,10)]),('Signature','covers, social posts, vehicles',[(SG,68),(INK,20),(WH,12)]),('Evening','uniforms, presentations, plaques',[(INK,74),(WH,16),(SG,10)])]))
Lm=lambda h:sum(c*((v/12.92) if v<=.04045 else ((v+.055)/1.055)**2.4) for c,v in zip((.2126,.7152,.0722),[int(h[i:i+2],16)/255 for i in(1,3,5)]))
cr=lambda a,b:(max(Lm(a),Lm(b))+.05)/(min(Lm(a),Lm(b))+.05)
rows=''
for _,n,h,_q in C:
    rows+=f'<div class="n" style="align-self:center;color:{INK}">{n}<br>text</div>'
    for _,n2,h2,_q in C:
        r=cr(h,h2); ok='Any text' if r>=4.5 else 'Large text only' if r>=3 else 'Do not use'
        rows+=f'<div style="background:{h2};height:118px;padding:12px;{"" if h!=h2 else "visibility:hidden;"}{"box-shadow:inset 0 0 0 1px "+ST if h2==WH else ""}">'+('' if h==h2 else f'<span style="color:{h};font:600 24px/1 IT">Aa</span><div style="font-size:14px;line-height:1.35;margin-top:14px;color:{INK if Lm(h2)>.2 else WH}">{int(r*10)/10:.1f}:1<br>{ok}</div>')+'</div>'
pg('Readable combinations',['Contrast ratios follow WCAG 2.2: 4.5:1 for any text, 3:1 for large text (24 px and up).','When in doubt, use Ink on Warm White.'],f'<div class="g" style="grid-template-columns:100px repeat(5,1fr);gap:8px">'+'<div></div>'+''.join(f'<div class="n" style="color:{INK}">on {n}</div>' for _,n,_,_ in C)+rows+'</div>')
# ---------------------------------------------------------------- type
section('Typography',INK,WH,SG,WH)
pg('Inter Tight',['One typeface, three weights. It is the starting point of the logo\u2019s own letters, so text and logo sit together easily.','It is free to use commercially under the SIL Open Font License and is included in this package.','If it cannot be installed, for example in email, use Arial.'],
   f'<div style="font:500 280px/1 IT;letter-spacing:-.03em;margin:-10px 0 34px -14px">Aa</div><div style="font:400 40px/1.35 IT">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; @ ? ( ) / %</div><div class="g" style="grid-template-columns:repeat(3,1fr);margin-top:56px;font-size:30px"><div>Regular 400</div><div style="font-weight:500">Medium 500</div><div style="font-weight:600">SemiBold 600</div></div>')
pg('Hierarchy',['Four sizes are enough for almost everything. Each step is clearly bigger than the last.','Set text flush left. Keep lines under about 70 characters. Use sentence case: capitals are for the descriptor only.'],
   ''.join(f'<div class="g" style="grid-template-columns:240px 1fr;border-bottom:1px solid {ST};padding:{p}px 0;align-items:baseline"><div class="n">{a}<br>{b}</div><div style="{st}">{t}</div></div>' for a,b,st,t,p in [('Headline','Medium, line 105%, spacing -2%','font:500 88px/1.05 IT;letter-spacing:-.02em','Clean by eight',26),('Title','Medium, line 115%, spacing -1.5%','font:500 44px/1.15 IT;letter-spacing:-.015em','What we do each evening',26),('Body','Regular, line 150%','font:400 21px/1.5 IT;max-width:680px','We start with the kitchens and washrooms, then work through the open areas. Desks are wiped only when they are clear, and nothing on them is moved.',26),('Note','Regular, line 145%, Deep Sage',f'font:400 16px/1.45 IT;color:{DS}','Prices exclude tax. Schedule subject to building access.',26)])+'<p class="n" style="margin-top:20px">Sample copy, for setting only.</p>')
# ---------------------------------------------------------------- graphic system
section('Graphic system',SG,WH,INK,INK)
def gs(b1,f1,f2,cx,H,w=496,h=350): return svg(w,h,shapes(cx,h,H,f1,f2),b1)
pg('Shapes',['The half-disc and the square can leave the logo and work at large scale. They always stand on the bottom edge, in the logo\u2019s proportions, with the slit between them.','As a graphic, the two parts may take two colours. As the logo, they never do.','Run them off the right or left edge if you like. Never float, rotate or repeat them as a pattern.','When they are used large, the logo still appears in full somewhere on the piece.'],
   box(0,0,496,350,INK,gs(INK,SG,WH,270,300))+box(512,0,496,350,SG,gs(SG,INK,WH,300,420))+box(0,366,496,350,WH,gs(WH,SG,INK,200,340),'',f'box-shadow:inset 0 0 0 1px {ST}')+box(512,366,496,350,ST,gs(ST,INK,SG,330,330)))
lay_=lambda inner:f'<svg width="312" height="440" viewBox="0 0 312 440">{inner}</svg>'
RR=lambda x,y,w,h,f:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>'
lgo=lambda x,y,cw='color',w=84:logo(k,P_,cw,x,y,w=w)
tb=lambda x,y,ws,f:''.join(RR(x,y+i*18,w,8,f) for i,w in enumerate(ws))
pg('Layout',['Divide the page in two with a slit. One side carries the image or a solid colour; the other carries the words. The slit is always open space, never a drawn line.','Margins are equal on all four sides. Text and logo share the same left edge.','A quarter of the page, at least, stays empty.'],
   ''.join(f'<div class="a" style="left:{i*348}px;top:110px">{lay_(a)}<div class="n" style="margin-top:16px">{c}</div></div>' for i,(a,c) in enumerate([
   (RR(0,0,312,440,'#fff')+RR(0,0,150,440,SG)+lgo(180,24)+tb(180,320,(100,84,96,70),INK),'Cover: solid half, words half'),
   (RR(0,0,312,440,'#fff')+RR(0,0,150,440,ST)+RR(162,290,150,150,INK)+tb(180,28,(104,80),INK)+lgo(180,230),'Feature: image half, square block'),
   (RR(0,0,312,440,INK)+shapes(170,440,250,SG,WH)+lgo(24,24,'reversed')+tb(24,82,(150,110),WH),'Poster: shapes on the base')])))
cr_=lambda a:f'<svg width="496" height="330" viewBox="0 0 496 330">{a}</svg>'
sc1=RR(0,0,496,330,'#E9E7DF')+RR(0,250,496,80,'#CFCCC2')+f'<path d="M70 0H190V250L330 330H130L70 250Z" fill="#F6F5F0"/>'+RR(300,170,150,12,INK)+RR(306,182,8,80,INK)+RR(436,182,8,80,INK)
sc2=RR(0,0,496,330,ST)+RR(0,210,496,120,'#F6F5F0')+f'<path d="M190 210A58 58 0 0 1 306 210Z" fill="{SG}"/>'+RR(330,120,70,90,INK)
pg('Photography',['Photograph the room after the work is done. Low, natural light from one side. A clear floor or table in the foreground.','Show people as they are: at work, in uniform, looking at the task and not at the camera. Ask for written consent.','Colour is neutral and slightly warm. No blue cast, no added glow.'],
   box(0,0,496,330,ST,cr_(sc1),'Light enters from one side and crosses an empty surface')+box(512,0,496,330,ST,cr_(sc2),'One object, close to the edge of a clean plane')+f'<div class="a" style="left:0;top:420px;width:1008px"><table><tr><th style="width:50%">Look for</th><th>Avoid</th></tr><tr><td>Real offices, real staff, real daylight</td><td>Stock models in rubber gloves holding spray bottles</td></tr><tr><td>Straight verticals, level horizon</td><td>Tilted or wide-angle views that bend the walls</td></tr><tr><td>Space where a headline can sit</td><td>Before-and-after dirt, foam, sparkle retouching</td></tr></table><p class="n" style="margin-top:14px">The frames above are composition sketches, not photographs.</p></div>')
pg('Icons',['Twelve icons for services and areas, drawn with the logo\u2019s own parts: bars, squares, half-discs and one slit width.','Use them in one colour at 24 px or larger, always with a label. To add one, start on the 48-unit grid, keep every gap at 2 units, and use no outlines.'],
   '<div class="g" style="grid-template-columns:repeat(4,1fr);gap:26px 16px">'+''.join(f'<div><div class="c" style="background:#fff;height:176px"><svg width="86" height="86" viewBox="0 0 48 48">{svg_inner(q,INK)}</svg></div><div class="n" style="margin-top:8px;color:{INK}">{IC[q][0]}</div></div>' for q in IC)+'</div>')
G0=lambda b:f'<svg width="312" height="108" viewBox="-60 -780 {Wv+120:.0f} 1060">{b}</svg>'
fL=f'M372.5 -736C166.8 -736 0 -569.2 0 -363.5S166.8 9 372.5 9Z'
fr=[(f'<path d="{fL}"/><rect x="368" y="-736" width="366" height="736"/>','0.0 s','The block is solid'),(f'<path d="{fL}"/><rect x="368" y="-363.5" width="366" height="363.5"/><rect x="368" y="-736" width="366" height="150"/>','0.4 to 0.9 s','The quarter clears upward'),(f'<path d="{d(G_)}"/>','0.8 to 1.2 s','The slit opens'),(f'<path d="{d(G_)}"/><path d="{d(rest)}"/>','1.1 to 1.6 s','The letters appear, left to right')]
pg('Motion',['The logo assembles by taking something away. It plays once and stops. It never loops, bounces, spins or shines.','Elsewhere, movement is short (200 to 500 ms), in a straight line, and eases to a stop. Respect the reduced-motion setting.',f'<span class="n">06_Motion / gleamup-logo-motion.svg</span>'],
   '<div style="margin-top:20px">'+''.join(f'<div class="g" style="grid-template-columns:360px 180px 1fr;align-items:center;border-bottom:1px solid {ST};padding:28px 0"><div style="fill:{INK}">{G0(a)}</div><div>{b}</div><div>{c}</div></div>' for a,b,c in fr)+'</div>')
# ---------------------------------------------------------------- applications
section('In use',INK,SG,WH,WH)
sc=svg(1600,1000,R(0,0,1600,1000,SG)+R(150,240,620,400,WH)+logo(k,P_,'color',460,430,w=322,ax=.5,ay=.45)+R(830,360,620,400,INK)+logo(k,S_,'reversed',874,404,h=66)+tx('Name Surname',874,686,21,WH,wght=600)+tx('Role',874,716,21,SG)+tx('000 000 0000',1140,656,21,WH)+tx('name@website',1140,686,21,WH)+tx('website',1140,716,21,WH))
full('Business card',sc,'Logo alone on the front. Symbol and details on the back, sharing one left edge. Uncoated stock, 400 gsm or heavier. A blind emboss suits the symbol.<br><br><span class="n">CMYK print PDFs with bleed: 85 × 55 mm and 3.5 × 2 in.</span>')
def a4(x,y,s,kind):
    h=420*1.414; b=R(0,0,420,h,'#FFFFFF')+logo(k,P_,'color',48,40,w=84)
    if kind: b+=tx('Invoice',48,150,24,INK)+tb(48,180,(70,60,66),'#8c8f89')+''.join(R(48,268+i*32,324,1 if i not in(0,3) else 2,INK if i in(0,3) else ST)+(R(48,280+i*32,120-i*10,7,'#8c8f89')+R(332,280+i*32,40,7,'#8c8f89') if i<3 else '') for i in range(4))+R(312,380,60,9,INK)
    else: b+=tb(48,150,(60,),'#8c8f89')+tb(48,186,(90,70,80),'#8c8f89')+''.join(tb(48,268+j*92,(318,324,306,(190,240)[j]),'#8c8f89') for j in range(2))
    return f'<g transform="translate({x} {y}) scale({s})">{b}{tb(48,h-46,(210,),"#8c8f89")}</g>'
full('Letter and invoice',svg(1600,1000,R(0,0,1600,1000,ST)+a4(230,90,1.36,0)+a4(840,90,1.36,1)),'White paper, logo top left, text on the same edge below it. Invoices use the same page with one table. No colour, so they print well on any office printer.<br><br><span class="n">Word templates in A4 and US Letter.</span>')
sig=R(0,0,1600,1000,ST)+R(210,130,1180,740,'#FFFFFF')+R(210,130,1180,64,WH)+tx('New message',246,171,19,INK,wght=600)+R(246,262,1108,1,ST)+tx('To',246,240,19,DS)+tx('Hello [name],',246,330,22,INK)+tx('We will start on Monday at 6 pm. [Name] will meet you at reception.',246,376,22,INK)+tx('Name Surname',246,560,22,INK,wght=600)+tx('Role',246,590,22,DS)+tx('000 000 0000',246,640,22,INK)+tx('name@website',246,670,22,INK)+logo(k,'small','color',246,720,w=190)
full('Email signature',svg(1600,1000,sig),'Name, role, phone, email, logo. No quotes, banners, social icons or legal text unless the law requires it.<br><br><span class="n">HTML signature. Host the logo image on your website before use.</span>')
full('Uniform',mock('uniform_embroidery'),'Ink garments, Warm White thread. Logo on the left chest, 80 to 90 mm wide, using the small version. Nothing on the sleeves.<br><br>Order one sewn sample before a full run. The close-up is a simulation.')
v=van(WH,INK,INK,ST,'#8D9E88')
v=v.replace(R(150,700,1328,62,INK,16),R(150,700,1328,62,INK,16))
liv=f'<clipPath id="vb"><path d="M150 330Q150 262 218 262H1048V700H150Z"/></clipPath><g clip-path="url(#vb)">{shapes(872,700,296,SG,INK)}</g>'
i_=v.index('<path d="M1078 322'); v=v[:i_]+liv+v[i_:]
full('Vehicle',svg(1600,1000,R(0,0,1600,1000,SG)+v+logo(k,P_,'color',206,400,w=430)),'Warm White body, one logo per side, as large as the panel allows with clear space. The shapes stand on the sill behind the cab.<br><br>Rear doors: logo and phone number only. Use cut vinyl, not a printed wrap.')
full('Glass and signs',mock('glass_signage'),'Frosted vinyl at eye level, about 1.5 m from the floor to the baseline. One full logo per entrance; the symbol may mark the second door. Frost reads as a material, so this is the one case where white may sit on a sage tint.<br><br>Outside, use solid cut letters in Ink or Warm White. No light boxes.')
pi=lambda n,x,y,h:(lambda W,H:f'<svg x="{x}" y="{y}" width="{h*W/H:.0f}" height="{h}" viewBox="0 0 {W} {H}">{re.sub(r"^<svg[^>]*>|</svg>$","",post(n,W,H,False))}</svg>')(*POST[n])
full('Social media',svg(1600,1000,R(0,0,1600,1000,WH)+pi('graphic',70,200,480)+pi('statement',474,200,480)+pi('photo',878,200,480)+pi('story',1282,200,480)),'Four layouts cover most posts. Rotate them so that the profile grid stays calm: roughly one shape post, one statement and two photographs in every four.<br><br><span class="n">Editable SVG and PNG, 1080 px wide.</span>')
web=R(0,0,1600,1000,ST)+R(120,90,1360,910,'#FFFFFF')+R(120,90,1360,44,'#ECEAE3')+R(480,102,640,20,'#FFFFFF',10)+R(120,134,1360,866,WH)+logo(k,P_,'color',176,166,w=200)+tx('Services',1010,200,19,INK)+tx('About',1118,200,19,INK)+R(1226,170,198,48,INK)+tx('Book a visit',1325,201,19,WH,anchor=.5,wght=600)
web+=tx('Headline in one',176,420,84,INK,wght=500,track=-20)+tx('or two lines',176,512,84,INK,wght=500,track=-20)+tx('One sentence that says what we clean, where and when.',176,572,22,INK)+R(176,616,230,58,INK)+tx('Book a visit',291,652,21,WH,anchor=.5,wght=600)
web+=f'<clipPath id="wb"><rect x="860" y="250" width="620" height="750"/></clipPath><g clip-path="url(#wb)">{R(860,250,620,750,SG)}{shapes(1190,1000,560,INK,WH)}</g>'
full('Website',svg(1600,1000,web),'Logo top left, over 180 px wide on desktop. On phones, switch to the small logo. One Ink button per view, square corners. Sage marks one large area, not many small ones.<br><br>Links in text are Ink with an underline.')
bt=lambda x,l,ic:f'<g transform="translate({x} 0)">{R(-46,150,92,86,INK,0)}{P_v}{logo(k,P_,"color",-104,470,w=128)}<svg x="-104" y="600" width="70" height="70" viewBox="0 0 48 48">{svg_inner(ic,INK)}</svg>{tx(l,-104,740,22,INK,wght=600)}</g>'
P_v='<path d="M-52 244H52V276C52 312 140 322 140 396V850H-140V396C-140 322 -52 312 -52 276Z" fill="#FFFFFF"/>'+f'<rect x="-140" y="430" width="280" height="350" fill="{WH}"/>'
full('Supplies and labels',svg(1600,1000,R(0,0,1600,1000,SG)+R(0,850,1600,150,'#8D9E88')+bt(420,'Glass','window')+bt(800,'Floors','floor')+bt(1180,'Kitchens','kitchen')),'White containers, one label layout, one icon per area. The label names the place it is for.<br><br>Safety and hazard information goes on the back in full, in the format local law requires. It always takes priority over the design.')
# ---------------------------------------------------------------- reference
section('Reference',WH,INK,SG,INK)
pg('Which file to use',['Vector files (SVG, PDF) scale to any size. Use them whenever the supplier accepts them.','PNG files have transparent backgrounds. Do not enlarge them.'],
   '<table style="margin-top:4px"><tr><th style="width:290px">For</th><th style="width:150px">Format</th><th>File in this package</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td><td class="n" style="font-size:16px">{c}</td></tr>' for a,b,c in [('Printers, sign makers','PDF','01_Logo / PDF / ..._primary_black.pdf'),('Embroiderers','PDF or SVG','01_Logo / SVG / ..._small_black.svg'),('Website','SVG','01_Logo / SVG / ..._primary_color.svg'),('Word, slides','PNG 2048','01_Logo / PNG / ..._primary_color_2048.png'),('Dark backgrounds','Any','files ending in _reversed'),('Browser tab, app icon','SVG, PNG, ICO','01_Logo / App_Icons'),('Social profile picture','PNG','05_Templates / Social / profile-sage.png'),('Developers','CSS, JSON','02_Colour'),('Text','TTF','03_Fonts, with licence')])+'</table>')
pg('Before it goes out',['Ten checks for anything that carries the logo.'],
   '<table style="margin-top:4px">'+''.join(f'<tr><td style="width:56px">{i+1}</td><td>{t}</td></tr>' for i,t in enumerate(['The logo comes from the supplied files and has not been altered.','It has a full square of clear space on every side.','It is the small version if it is under 180 px or 40 mm wide.','It sits on Warm White, Ink, Sage or plain white.','All text is Inter Tight, or Arial where that is impossible.','Every text colour passes the contrast table.','The name is written Gleamup, one word.','Times, prices and claims are true and current.','At least a quarter of the layout is empty.','Something has been taken away since the first version.']))+'</table>')
# ---- contents
def tocpage():
    cols=[];cur=None
    for lv,t,n in toc:
        if lv==1: cur=[(t,n)]; cols.append(cur)
        else: cur.append((t,n))
    h='';
    for c in cols: h+=f'<div style="break-inside:avoid;margin-bottom:34px"><a href="#p{c[0][1]}"><h2 style="margin-bottom:6px">{c[0][0]}</h2></a>'+''.join(f'<a href="#p{n}" style="display:flex;justify-content:space-between;font-size:18px;line-height:1.75;border-bottom:1px solid {ST}"><span>{t}</span><span>{n}</span></a>' for t,n in c[1:])+'</div>'
    return f'<div class="L"><h1>Contents</h1></div><div class="R" style="columns:3;column-gap:36px;height:750px;column-fill:balance">{h}</div>'
pages[1]=pages[1].replace('@@TOC@@',tocpage())
open(TMP+'/manual.html','w').write(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Gleamup brand guidelines</title><style>{CSS}</style>{"".join(pages)}</html>')
json.dump(toc,open(TMP+'/toc.json','w')); print(len(pages),'pages')
