"""Guideline pages as HTML -> vector PDF through Chromium."""
import base64; from comp import *; from content import *; import diagrams as Dg
FF="@font-face{font-family:IT;src:url(file://%s/fonts/InterTight.ttf);font-weight:100 900}"%os.environ['S']
CSS=FF+"""@page{size:1600px 900px;margin:0}*{box-sizing:border-box;margin:0}body{font:400 21px/1.5 IT;color:#151716}
.p{width:1600px;height:900px;position:relative;overflow:hidden;page-break-after:always;break-after:page;background:#fff}
.h{position:absolute;left:64px;top:48px;right:64px;display:flex;justify-content:space-between;font-size:17px}
.a{position:absolute}.p svg{display:block}h1{font:500 58px/1.08 IT;letter-spacing:-.025em;text-wrap:balance}.s{font-size:17px;color:#6d6d69;line-height:1.45}.t{font-size:21px;line-height:1.5}"""
sz=lambda s,w=None,h=None:re.sub(r'<svg ',f'<svg {"width=%s%s%s"%(chr(34),w,chr(34)) if w else ""} {"height=%s%s%s"%(chr(34),h,chr(34)) if h else ""} ',re.sub(r'(<svg[^>]*?) width="[^"]*" height="[^"]*"',r'\1',s,count=1),count=1)
def pg(k,title,body,bg='#fff',fg='#151716'): return f'<div class="p" style="background:{bg};color:{fg}"><div class="h"><span>{DIRS[k][:2]} &nbsp; {NAMES[k]}</span><span>{title}</span></div>{body}</div>'
def art(k,v,cw,w=None,h=None):
    W,H=size(k,v,cw,w,h); return f'<svg width="{W:.1f}" height="{H:.1f}">'+logo(k,v,cw,0,0,w=W)+'</svg>'
MID='<div class="a" style="inset:0;display:grid;place-items:center">%s</div>'
def fitbox(k,v,cw,w,h):
    W,H=size(k,v,cw,w=w); return art(k,v,cw,w=w) if H<=h else art(k,v,cw,h=h)
def pages(k):
    n=N[k]; dk=k in('authority','after'); bg=GROUND[k][dk]; cw='reversed' if dk else 'color'; fg=PAL[k][cw][0]; o=[]
    o.append(pg(k,'Primary logo',MID%art(k,'primary',cw,w=1060),bg,fg))
    o.append(pg(k,'Idea',f'<div class="a" style="left:64px;top:250px;width:600px"><h1>{n["line"]}</h1><p class="t" style="margin-top:32px">{n["idea"]}</p></div><div class="a" style="right:0;top:0;width:800px;height:900px;display:grid;place-items:center;background:{bg}">{art(k,"symbol",cw,h=430)}</div>'))
    o.append(pg(k,'Black and white',f'<div class="a" style="left:0;top:0;width:800px;height:900px;display:grid;place-items:center">{art(k,"primary","black",w=560)}</div><div class="a" style="left:800px;top:0;width:800px;height:900px;display:grid;place-items:center;background:#000">{art(k,"primary","white",w=560)}</div><div class="a" style="right:64px;top:48px;color:#fff;font-size:17px">Black and white</div>'))
    c=n['colors']; ws=[800,480,320]
    x=0;b=''
    for (nm,hx),w in zip(c,ws):
        r=int(hx[1:3],16),int(hx[3:5],16),int(hx[5:],16); lum=(.299*r[0]+.587*r[1]+.114*r[2]); b+=f'<div class="a" style="left:{x}px;top:110px;width:{w}px;height:430px;background:{hx};color:{"#151716" if lum>125 else "#fff"};padding:28px 64px 0 {64 if x==0 else 28}px;border-top:1px solid #e4e4e0;border-bottom:1px solid #e4e4e0"><b style="font-weight:560">{nm}</b><br>{hx}<br><span style="font-size:17px">RGB {r[0]} {r[1]} {r[2]}</span></div>';x+=w
    o.append(pg(k,'Colour and typography',b+f'<div class="a" style="left:64px;top:600px;width:660px"><p class="t">{n["use"]}</p></div><div class="a" style="left:828px;top:600px;width:700px"><p class="t">{n["type"]}</p></div>'))
    con=sz(Dg.cons(k)); con=con.replace('<svg ','<svg width="860" height="640" ',1)
    o.append(pg(k,'Construction',f'<div class="a" style="left:64px;top:130px">{con}</div><div class="a" style="left:1010px;top:130px;width:520px"><p class="t">{n["cons"]}</p></div>'))
    cl=Dg.clear(k).replace('<svg ','<svg width="860" height="560" ',1)
    o.append(pg(k,'Clear space and minimum size',f'<div class="a" style="left:64px;top:160px">{cl}</div><div class="a" style="left:1010px;top:160px;width:520px"><p class="t">{n["clear"]}</p><p class="t" style="margin-top:36px">Minimum logo: {n["minw"]}.<br>Minimum symbol: {n["mins"]}.</p><div style="margin-top:48px;display:flex;gap:44px;align-items:flex-end">{art(k,"small","black",w=100 if k=="authority" else 80)}{art(k,"symbol_small","black",h=16)}</div><p class="s" style="margin-top:20px">Shown at the pixel minimum. Below 180 px use the small version, which has wider openings.</p></div>'))
    V=n['variants']; col=4; g=''.join(f'<div style="display:grid;grid-template-rows:1fr auto;height:350px"><div style="display:grid;place-items:center">{fitbox(k,v,"black",300,190)}</div><div class="s" style="text-align:center">{LAB[v]}</div></div>' for v in V)
    o.append(pg(k,'Responsive versions',f'<div class="a" style="left:64px;right:64px;top:110px;display:grid;grid-template-columns:repeat({col},1fr)">{g}</div>'))
    for f,cap in n['apps']:
        m=open(f'{ROOT}/{DIRS[k]}/Mockups/gleamup_{SL[k]}_{f}.svg').read(); pre=f+k; m=re.sub(r'id="([^"]+)"',lambda q:f'id="{pre}{q[1]}"',m); m=re.sub(r'url\(#([^)]+)\)',lambda q:f'url(#{pre}{q[1]})',m)
        m=re.sub(r'^<svg [^>]*>','<svg width="1440" height="900" viewBox="0 0 1600 1000">',m)
        edge=re.search(r'<rect [^>]*fill="(#\w+)"',m)[1]
        o.append(f'<div class="p"><div class="a" style="inset:0;display:grid;place-items:center;background:#ecece8">{m.replace("1440","1360").replace(chr(34)+"900"+chr(34),chr(34)+"850"+chr(34),1) if 0 else ""}</div><div class="a" style="left:0;top:0">{m}</div><div class="a" style="left:1464px;top:48px;width:116px;font-size:16px;line-height:1.4">{cap}</div></div>')
    return o
H=lambda b:f'<!doctype html><meta charset="utf-8"><title>Gleamup brand presentation</title><style>{CSS}</style>{b}'
if __name__!="__main__": DIRS_={}
else: DIRS_=DIRS
allp=[]
for k in DIRS_:
    p=pages(k); allp+=p; open(f'{TMP}/g_{k}.html','w').write(H(''.join(p)))
if __name__=="__main__":
    def bimg(f): return sz(open(f'{TMP}/{f}.svg').read()).replace('<svg ','<svg width="900" height="900" ',1)
    front=[f'<div class="p"><div class="a" style="left:0;top:0">{bimg("four")}</div><div class="a" style="left:964px;top:48px;font-size:17px">Gleamup</div><div class="a" style="left:964px;bottom:64px;width:560px"><h1>Four brand identity directions</h1></div></div>',
           f'<div class="p"><div class="a" style="left:0;top:0">{bimg("mono")}</div><div class="a" style="left:964px;top:48px;font-size:17px">Gleamup</div><div class="a" style="left:964px;bottom:64px;width:560px"><h1>The same four, without colour</h1></div></div>']
    open(TMP+'/g_all.html','w').write(H(''.join(front+allp)))
