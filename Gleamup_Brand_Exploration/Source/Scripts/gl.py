"""Vector toolkit. y-down coordinates, baseline y=0. All geometry stays as real cubic/line outlines."""
import os, math, functools, pathops
from pathops import Path, PathVerb as V
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.basePen import BasePen
FONTS=os.environ.get('GLEAMUP_FONTS', os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts'))
K=0.5522847498
class CubicPen(BasePen):
    """BasePen decomposes TrueType quadratics; promote each to a cubic."""
    def __init__(s,gs,out,sc): super().__init__(gs); s.o=out.getPen(); s.sc=sc
    def t(s,p): return (p[0]*s.sc,-p[1]*s.sc)
    def _moveTo(s,p): s.o.moveTo(s.t(p))
    def _lineTo(s,p): s.o.lineTo(s.t(p))
    def _curveToOne(s,a,b,c): s.o.curveTo(s.t(a),s.t(b),s.t(c))
    def _closePath(s): s.o.closePath()
@functools.lru_cache(None)
def font(name,**ax): return _font(name,tuple(sorted(ax.items())))
@functools.lru_cache(None)
def _font(name,ax):
    f=TTFont(f'{FONTS}/{name}.ttf')
    return instantiateVariableFont(f,dict(ax)) if ax and 'fvar' in f else f
def glyph(f,ch,upm=1000):
    gs=f.getGlyphSet(); n=f.getBestCmap()[ord(ch)]; s=upm/f['head'].unitsPerEm
    p=Path(); gs[n].draw(CubicPen(gs,p,s)); p.simplify(fix_winding=True); return p,gs[n].width*s
def U(*ps):
    r=Path()
    for p in ps: r=pathops.op(r,p,pathops.PathOp.UNION)
    return r
def D(a,*bs):
    for b in bs: a=pathops.op(a,b,pathops.PathOp.DIFFERENCE)
    return a
def I(a,b): return pathops.op(a,b,pathops.PathOp.INTERSECTION)
def T(p,dx=0,dy=0,sx=1,sy=None,rot=0,shx=0):
    sy=sx if sy is None else sy; c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    a,b,cc,d=c*sx,s*sx,-s*sy+c*shx,c*sy
    f=lambda q:(a*q[0]+cc*q[1]+dx,b*q[0]+d*q[1]+dy)
    r=Path(); g={V.MOVE:r.moveTo,V.LINE:r.lineTo,V.QUAD:r.quadTo,V.CUBIC:r.cubicTo,V.CLOSE:r.close}
    for v,pts in p: g[v](*[c for q in pts for c in f(q)])
    return r
def poly(*pts):
    p=Path(); n=p.getPen(); n.moveTo(pts[0]); [n.lineTo(q) for q in pts[1:]]; n.closePath(); return p
def rect(x,y,w,h): return poly((x,y),(x+w,y),(x+w,y+h),(x,y+h))
def rr(x,y,w,h,r,k=K):
    """rounded rect; r = scalar or (tl,tr,br,bl); k is the handle length (higher = squarer)"""
    if not isinstance(r,(tuple,list)): r=(r,)*4
    m=[min(q,w/2 if False else w,h) for q in r]; tl,tr,br,bl=m; c=1-k
    p=Path(); n=p.getPen(); n.moveTo((x+tl,y)); L=lambda q,a:None if abs(q[0]-a[0])+abs(q[1]-a[1])<1e-6 else n.lineTo(q); L((x+w-tr,y),(x+tl,y))
    if tr: n.curveTo((x+w-tr*c,y),(x+w,y+tr*c),(x+w,y+tr))
    L((x+w,y+h-br),(x+w,y+tr))
    if br: n.curveTo((x+w,y+h-br*c),(x+w-br*c,y+h),(x+w-br,y+h))
    L((x+bl,y+h),(x+w-br,y+h))
    if bl: n.curveTo((x+bl*c,y+h),(x,y+h-bl*c),(x,y+h-bl))
    L((x,y+tl),(x,y+h-bl))
    if tl: n.curveTo((x,y+tl*c),(x+tl*c,y),(x+tl,y))
    n.closePath(); return p
def circ(cx,cy,r,ry=None): 
    ry=ry or r; return T(rr(-1,-1,2,2,1),cx,cy,r,ry)
def bb(p): return p.bounds
def d(p,nd=2):
    f=lambda v:('%.*f'%(nd,v)).rstrip('0').rstrip('.') if '.' in '%.*f'%(nd,v) else '%.*f'%(nd,v)
    o=[]
    for v,pts in p:
        q=' '.join(f(a)+' '+f(b) for a,b in pts)
        if v==V.CONIC: raise ValueError('conic')
        o.append({V.MOVE:'M',V.LINE:'L',V.QUAD:'Q',V.CUBIC:'C',V.CLOSE:'Z'}[v]+q)
    return ''.join(o)
def word(f,txt,track=0,kern=None,upm=1000):
    """returns list of (char, path at 0, x) using hand kerning pairs"""
    x=0; out=[]
    for i,c in enumerate(txt):
        g,w=glyph(f,c,upm); out.append([c,g,x]); x+=w+track+((kern or {}).get(txt[i:i+2],0))
    return out
def wpath(ws): return U(*[T(g,x) for _,g,x in ws])
def sheet(items,cols,file,cell=(700,420),labels=True,bg='#fff',fg='#000',pad=70):
    """items: (label, path | [(path,fill)...])"""
    W,H=cell; rows=-(-len(items)//cols); o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*cols}" height="{H*rows}"><rect width="100%" height="100%" fill="{bg}"/>']
    for i,(l,p) in enumerate(items):
        ls=p if isinstance(p,list) else [(p,fg)]
        b=U(*[q for q,_ in ls]).bounds; s=min((W-2*pad)/(b[2]-b[0]),(H-2*pad)/(b[3]-b[1]))
        cx,cy=(i%cols+.5)*W,(i//cols+.5)*H
        o.append(f'<g transform="translate({cx-s*(b[0]+b[2])/2:.2f} {cy-s*(b[1]+b[3])/2:.2f}) scale({s:.5f})">'+''.join(f'<path fill="{c}" fill-rule="evenodd" d="{d(q)}"/>' for q,c in ls)+'</g>')
        if labels: o.append(f'<text x="{i%cols*W+16}" y="{i//cols*H+26}" font-family="sans-serif" font-size="17" fill="#888">{l}</text>')
    open(file,'w').write(''.join(o)+'</svg>')
