"""Responsive system: every variant of every concept as layers [(name, path, role)] ; roles ink / accent."""
from logos import *
import uharfbuzz as hb, io
@lru_cache(None)
def _hb(name,ax):
    f=_f(name,ax); b=io.BytesIO(); f.save(b); return f,hb.Font(hb.Face(b.getvalue()))
def _f(name,ax): return font(name,**dict(ax))
def text(s,name,size=1000,track=0,**ax):
    """properly shaped + kerned outlines. track in 1/1000 em"""
    f,h=_hb(name,tuple(sorted(ax.items()))); upm=f['head'].unitsPerEm; k=size/upm
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(h,b,{'kern':True,'liga':False})
    gs=f.getGlyphSet(); o=f.getGlyphOrder(); x=0; r=Path()
    for i,q in zip(b.glyph_infos,b.glyph_positions):
        p=Path(); gs[o[i.codepoint]].draw(CubicPen(gs,p,k)); p.simplify(fix_winding=True)
        T(p,x+q.x_offset*k,-q.y_offset*k).draw(r.getPen()); x+=q.x_advance*k+track*size/1000
    return r
def fitw(p,x0,x1,y):
    b=p.bounds; s=(x1-x0)/(b[2]-b[0]); return T(p,x0-b[0]*s,y,s)
def lay(o,dx=0,dy=0,s=1): return [(c,T(q,dx+x*s,dy,s),'ink') for q,x,c in o]
def bnd(l): return U(*[p for _,p,_ in l]).bounds if l else None
def tr(l,dx=0,dy=0,s=1): return [(n,T(p,dx,dy,s),r) for n,p,r in l]
def em(slit=60,**k): a,b=emblem(slit=slit,**k); return [('lid',a,'accent'),('U',b,'ink')]
def rm(x1=380,**k): a,b=room(); return [('wall',a,'ink'),('door',b,'ink')]
def room_small():
    x0,x1,yf=280,430,560
    return [('wall',T(poly((0,0),(x0,0),(x0,yf),(640,1000),(0,1000)),0,-1000),'ink'),('door',T(poly((x1,0),(1000,0),(1000,960),(x1,yf)),0,-1000),'ink')]
def build():
    C={}
    # ---- 01
    w=precision(); L=lay(w); b=bnd(L); xl=w[1][1]+w[1][0].bounds[0]; xp=w[-1][1]+w[-1][0].bounds[0]
    desc=text('CLEANING SERVICES','InterTight',150,110,wght=520); db=desc.bounds
    ws=[(q,x+i*10,c) for i,(q,x,c) in enumerate(precision(slit=64,wght=580,gap=96))]
    C['precision']=dict(primary=L,symbol=[('G',precision_G()[0],'ink')],symbol_small=[('G',precision_G(slit=84,sq=350)[0],'ink')],
        small=lay(ws),descriptor=L+[('descriptor',T(desc,xl-db[0],98+150*.72),'ink')])
    # ---- 02
    w=fresh(); L=lay(w); g0=w[0][1]+w[0][0].bounds[2]; p0=w[-1][1]
    desc=text('CLEANING SERVICES','BricolageGrotesque',160,20,opsz=96,wdth=100,wght=700)
    x0,x1=g0+430,p0-430; q=fitw(desc,x0,x1,0); qb=q.bounds
    C['fresh']=dict(primary=L,symbol=[('g',F(620,212,72).g(270)[0],'ink')],symbol_small=[('g',F(620,196,112).g(290)[0],'ink')],
        small=lay(fresh(C=92,gap=40,x0=500,s0=166,s1=250)),descriptor=L+[('descriptor',T(q,0,226-qb[3]),'ink')])
    # ---- 03
    def lock(E,wo,ratio,gap):
        W=lay(wo); H=686; b=bnd(W); H=b[3]-b[1]; s=H*ratio/1000; X=1000*s+gap
        return tr(E,0,H*(ratio-1)/2,s)+tr(W,X-b[0],0),X,b,s
    wo=authority_word(); hor,X,b,s=lock(em(),wo,1.62,H3:=300)
    W=lay(wo); H=b[3]-b[1]
    desc=text('CLEANING SERVICES','Archivo',200,80,wght=600,wdth=118)
    E2=tr(em(),0,0,(b[2]-b[0])/1000*.40); eb=bnd(E2)
    st=tr(E2,(b[2]-b[0]-(eb[2]-eb[0]))/2,0)+tr(W,-b[0],H*.62+H)
    top=-H; dd=fitw(desc,0,b[2]-b[0],0); dh=-dd.bounds[1]; tot=H*1.62; 
    wd=tr(em(),0,0,(H+dh+H*.36)/1000); Hx=H+dh+H*.36
    des=wd+tr(W,Hx+300-b[0],-(dh+H*.36))+[('descriptor',T(dd,Hx+300,0),'ink')]
    sw=[(q,x+i*16,c) for i,(q,x,c) in enumerate(authority_word(wght=700))]
    C['authority']=dict(primary=hor,stacked=st,symbol=em(),symbol_small=em(slit=104,opening=170,t=270),wordmark=tr(W,-b[0]),
        small=lock(em(slit=100,opening=165,t=272),sw,1.62,300)[0],descriptor=des)
    # ---- 04
    w=after(); L=lay(w); b=bnd(L); H=930; xl=w[1][1]; xp=w[-1][1]+w[-1][0].bounds[0]
    desc=text('CLEANING SERVICES','Newsreader',138,200,opsz=14,wght=500); db=desc.bounds
    ss=H/1000
    ws=after(h=900,ws=100,foot=130,fh=92,wght=560,tr=26)
    s2=(b[2]-b[0])*.30/1000
    C['after']=dict(primary=L,horizontal=tr(rm(),0,0,ss)+tr(L,ss*1000+250-b[0]),stacked=tr(rm(),(b[2]-b[0]-s2*1000)/2,-930-300,s2)+tr(L,-b[0]),
        symbol=rm(),symbol_small=room_small(),small=lay(ws),descriptor=L+[('descriptor',T(desc,xl-db[0],206),'ink')])
    return C
PAL={ # ink, accent for each colourway
 'precision':dict(color=('#151716','#151716'),reversed=('#F6F5F0','#F6F5F0')),
 'fresh':dict(color=('#321633','#321633'),reversed=('#FFB9D5','#FFB9D5')),
 'authority':dict(color=('#003F47','#003F47'),reversed=('#FFFFFF','#D2EB54')),
 'after':dict(color=('#281D19','#281D19'),reversed=('#F3EEE5','#F3EEE5'))}
for v in PAL.values(): v['black']=('#000000',)*2; v['white']=('#FFFFFF',)*2
GROUND={'precision':('#F6F5F0','#151716'),'fresh':('#FFB9D5','#321633'),'authority':('#FFFFFF','#003F47'),'after':('#F3EEE5','#281D19')}
DIRS={'precision':'01_Precision','fresh':'02_Fresh_Club','authority':'03_Authority','after':'04_After_Hours'}
NAMES={'precision':'Precision','fresh':'Fresh Club','authority':'Authority','after':'After Hours'}
