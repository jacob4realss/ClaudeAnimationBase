"""Composition helpers. Artwork is always the delivered SVG, placed - never redrawn."""
import os,re,functools; from system import *
ROOT=os.environ['P']; TMP=os.environ['S']+'/x'
SL={k:v[3:].lower() for k,v in DIRS.items()}
@functools.lru_cache(None)
def raw(k,v,cw):
    t=open(f'{ROOT}/{DIRS[k]}/SVG/gleamup_{SL[k]}_{v}_{cw}.svg').read(); vb=[float(x) for x in re.search(r'viewBox="([^"]+)"',t)[1].split()]
    return re.sub(r'<title>.*?</title>|^<svg[^>]*>|</svg>$','',t),vb[2],vb[3]
def size(k,v,cw='black',w=None,h=None):
    _,W,H=raw(k,v,cw); return (w,w*H/W) if w else (h*W/H,h)
def logo(k,v,cw,x,y,w=None,h=None,ax=0,ay=0,extra=''):
    """ax, ay: anchor 0 / .5 / 1"""
    t,W,H=raw(k,v,cw); w,h=size(k,v,cw,w,h)
    return f'<svg x="{x-ax*w:.2f}" y="{y-ay*h:.2f}" width="{w:.2f}" height="{h:.2f}" viewBox="0 0 {W:g} {H:g}" {extra}>{t}</svg>'
def tx(s,x,y,sz,fill='#151716',f='InterTight',track=0,anchor=0,op=None,**ax):
    if f=='InterTight' and 'wght' not in ax: ax['wght']=450
    p=text(s,f,sz,track,**ax); b=p.bounds
    return f'<path fill="{fill}"{f" opacity=%s"%chr(34)+str(op)+chr(34) if op else ""} d="{d(T(p,x-anchor*b[2],y))}"/>'
def svg(w,h,body,bg=None): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+(f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else '')+body+'</svg>'
