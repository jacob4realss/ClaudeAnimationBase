"""Final master artwork. Each logo is a list of (path, role); roles: ink, accent."""
from gl import *
from functools import lru_cache
# ============================================================ 01 PRECISION
def _half(R,ox=0,cut=0,cy=0):
    """left half-disc, flat side at x=ox; exact two-quarter cubic"""
    p=Path(); n=p.getPen(); n.moveTo((ox,cy-R)); n.curveTo((ox-R*K,cy-R),(ox-R,cy-R*K),(ox-R,cy)); n.curveTo((ox-R,cy+R*K),(ox-R*K,cy+R),(ox,cy+R)); n.closePath(); return p
P1=dict(H=727,ov=9,slit=36)
def precision_G(H=727,ov=9,slit=36,sq=None):
    """half-disc (cap height + overshoot) | slit | square (half the cap height). Origin: left edge, baseline."""
    R=H/2+ov; s=sq or H/2
    return U(_half(R,R,cy=-H/2),rect(R+slit,-s,s,s)),R+slit+s
def _u_drawn(sv,X,w,ov=11):
    """spurless u, redrawn: one continuous bowl, stems from the font, bottom 14% lighter than the stems"""
    def cup(l,r,yt,yb,y0,k=.60):
        m=(l+r)/2; p=Path(); n=p.getPen(); n.moveTo((l,yt)); n.lineTo((l,y0)); n.curveTo((l,y0+(yb-y0)*k),(m-(m-l)*k,yb),(m,yb))
        n.curveTo((m+(r-m)*k,yb),(r,y0+(yb-y0)*k),(r,y0)); n.lineTo((r,yt)); n.closePath(); return p
    return D(cup(0,w,-X,ov,-205),cup(sv,w-sv,-X-40,ov-sv*.84,-212))
@lru_cache(None)
def precision(slit=36,wght=510,gap=82):
    f=font('InterTight',wght=wght); G,x=precision_G(slit=slit); out=[(G,0,'G')]; x+=gap
    side={'l':0,'e':0}
    #      hand-set optical distances between extreme outlines
    dist={'le':60,'ea':44,'am':74,'mu':80,'up':80}
    word_='leamup'
    for i,c in enumerate(word_):
        q,_=glyph(f,c); b=q.bounds
        if c=='l': q=rect(b[0],-727,b[2]-b[0],727); b=q.bounds; sv=b[2]-b[0]
        if c=='u': q=_u_drawn(sv,-b[1],(b[2]-b[0])*.99); b=q.bounds
        out.append((q,x-b[0],c)); x+=b[2]-b[0]+dist.get(word_[i:i+2],0)
    return out
# ============================================================ 02 FRESH CLUB
KK=.61
class F:
    """One letter-machine: x-height X, stem S. The slit C never scales - only the letters inflate."""
    def __init__(s,X,S,C): s.X,s.S,s.C=X,S,C; s.W=2*S+C; s.q=S*.27
    def sv(s,x,y0,y1): return rr(x,y0,s.C,y1-y0,s.C/2)
    def sh(s,x0,x1,y): return rr(x0,y,x1-x0,s.C,s.C/2)
    def l(s,H): return rr(0,-H,s.S,H,s.q),s.S
    def u(s): 
        R=s.W/2; return D(rr(0,-s.X,s.W,s.X,(s.q,s.q,s.q,R),KK),s.sv(s.S,-s.X-200,-s.S*.92)),s.W
    def m(s):
        w=3*s.S+2*s.C; b=rr(0,-s.X,w,s.X,(s.q,s.W/2,s.q,s.q),KK); t=-s.X+s.S*.92
        return D(b,s.sv(s.S,t,200),s.sv(2*s.S+s.C,t,200)),w
    def p(s,DS):
        R=s.W/2; b=U(rr(0,-s.X,s.W,s.X,(s.q,R,R,0),KK),rr(0,-s.X/2,s.S,s.X/2+DS,(0,0,s.q,s.q)))
        return D(b,s.sv(s.S,-s.X+s.S*.96,-s.S*.96)),s.W
    def g(s,DS):
        """bowl / constant slit / tail: the slit runs in from the left under the bowl"""
        R=s.W/2; q=s.q; C=s.C; xs=s.S+C*.5
        bowl=rr(0,-s.X,s.W,s.X,(R,q,0,R),KK); neck=rect(xs,-R,s.W-xs,R+C+2); th=DS-C
        tail=rr(s.S*.10,C,s.W-s.S*.10,th,(min(q,th*.4),0,min(R*.8,th*.98),min(q,th*.5)),KK)
        b=U(bowl,neck,tail)
        return D(b,rr(xs-C,0,C*1.5,C,(0,C/2,C/2,0)),s.sv(s.S,-s.X+s.S*.96,-s.S*.96)),s.W
    def _e(s):
        """bowl, short counter slit, long aperture slit"""
        a=(s.X-2*s.C)*.345; bar=(s.X-2*s.C)*.255; y1=-s.X+a; y2=y1+s.C+bar; R=s.W/2; i=s.S*.80
        b=rr(0,-s.X,s.W,s.X,R,KK)
        return b,s.sh(i,s.W-i,y1),s.sh(i,s.W+200,y2),y1,y2,i
    def e(s):
        b,c1,c2,*_=s._e(); return D(b,c1,c2),s.W
    def a(s):
        """the e turned upside down, with a stem"""
        b,c1,c2,y1,y2,i=s._e(); rot=lambda q:T(q,s.W,-s.X,1,1,180); R=s.W/2
        body=rr(0,-s.X,s.W,s.X,(R,R,s.q,R),KK); return D(body,rot(c1),rot(c2)),s.W
@lru_cache(None)
def fresh(x0=470,x1=770,s0=172,s1=262,C=64,gap=26,DS=226,ltop=770):
    seq='gleamup'; o=[]; x=0
    for i,c in enumerate(seq):
        t=i/6; f=F(x0+(x1-x0)*t,s0+(s1-s0)*t,C)
        q,w={'g':lambda:f.g(DS),'l':lambda:f.l(ltop),'e':f.e,'a':f.a,'m':f.m,'u':f.u,'p':lambda:f.p(DS)}[c]()
        o.append((q,x,c)); x+=w+gap
    return o
def fresh_g(): return F(620,212,72).g(270)[0]
# ============================================================ 03 AUTHORITY
def emblem(N=1000,t=282,slit=60,opening=140,r=440,k=.59):
    """G = lid + U. Lid and U meet at one 45-degree cut. Origin top-left -> baseline at y=0."""
    c=slit*math.sqrt(2)/2; ri=r-t+20
    lid=poly((c,0),(N,0),(N,t),(t+c,t))
    y2=t+opening
    p=Path(); n=p.getPen()
    n.moveTo((0,c)); n.lineTo((t,t+c)); n.lineTo((t,N-t-ri))
    n.curveTo((t,N-t-ri*(1-k)),(t+ri*(1-k),N-t),(t+ri,N-t)); n.lineTo((N-t-ri,N-t))
    n.curveTo((N-t-ri*(1-k),N-t),(N-t,N-t-ri*(1-k)),(N-t,N-t-ri)); n.lineTo((N-t,y2)); n.lineTo((N,y2)); n.lineTo((N,N-r))
    n.curveTo((N,N-r*(1-k)),(N-r*(1-k),N),(N-r,N)); n.lineTo((r,N)); n.curveTo((r*(1-k),N),(0,N-r*(1-k)),(0,N-r)); n.closePath()
    return T(lid,0,-N),T(p,0,-N)
@lru_cache(None)
def authority_word(wght=720,wdth=122):
    f=font('Archivo',wght=wght,wdth=wdth); H=-glyph(f,'L')[0].bounds[1]; sv=I(glyph(f,'L')[0],rect(-50,-H,900,H*.5)).bounds; sv=sv[2]-sv[0]; sh=sv*.86
    k=.59
    R=H*.44; ri=R-sv*.90; gw=H*1.10; mid=-H*.545
    # G: the emblem's own architecture - flat lid, open right side, square-shouldered arm
    G=D(rr(0,-H,gw,H,(R,0,R,R),k),rr(sv,-H+sh,gw-2*sv,H-2*sh,(ri,0,ri,ri),k),rect(sv+ri,-H+sh,gw,H-sh+mid))
    G=U(G,rect(gw*.50,mid,gw*.5-sv*.5,sh*.93))
    uw=H*1.07; u=D(rr(0,-H,uw,H,(0,0,R,R),k),rr(sv,-H-50,uw-2*sv,H+50-sh,(0,0,R-sv*.92,R-sv*.92),k))
    gl={'G':G,'U':u}
    dist={'GL':84,'LE':64,'EA':24,'AM':38,'MU':84,'UP':84}
    x=0; out=[]; s='GLEAMUP'
    for n,c in enumerate(s):
        q=gl.get(c) or glyph(f,c)[0]; b=q.bounds; out.append((q,x-b[0],c)); x+=b[2]-b[0]+dist.get(s[n:n+2],0)
    return out
# ============================================================ 04 AFTER HOURS
def room(N=1000,H=None):
    """a dark square; light falls through a door left ajar, reaches the floor and opens."""
    H=H or N; x0,x1,yf=300,380,560
    a=poly((0,0),(x0,0),(x0,yf),(700,N),(0,N)); b=poly((x1,0),(N,0),(N,N),(x1,yf))
    return T(a,0,-N),T(b,0,-N)
@lru_cache(None)
def after(h=930,ws=74,foot=128,fh=91,wght=400,tr=10):
    f=font('Newsreader',opsz=72,wght=wght); s='Gleamup'
    L=poly((0,-h),(ws,-h),(ws,-fh),(ws+foot,0),(0,0))
    dist={'Gl':42,'le':-34,'ea':18,'am':6,'mu':10,'up':8}
    x=0; o=[]
    for i,c in enumerate(s):
        q=L if c=='l' else glyph(f,c)[0]; b=q.bounds; o.append((q,x-b[0],c)); x+=b[2]-b[0]+dist.get(s[i:i+2],0)+tr
    return o
def flat(o): return U(*[T(q,x) for q,x,_ in o])
