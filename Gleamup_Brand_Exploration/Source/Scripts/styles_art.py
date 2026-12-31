"""Master artwork for the four style studies: hidden space, multi-line, seal, animal."""
from system import *
from pathops import LineCap,LineJoin
def P(*c):
    p=Path(); n=p.getPen()
    for s in c: {2:n.lineTo,6:lambda q:None}.get(0,None) if 0 else None; (n.moveTo if s[0]=='M' else n.lineTo if s[0]=='L' else n.curveTo)(*[s[i:i+2] for i in range(1,len(s),2)])
    return p
def closed(*c): p=P(*c); p.close(); return p
def st(p,w,cap=LineCap.BUTT_CAP,j=LineJoin.MITER_JOIN):
    q=Path(p); q.stroke(w,cap,j,8); q.convertConicsToQuads() if hasattr(q,'convertConicsToQuads') else None; q.simplify(fix_winding=True); return q
def arc(cx,cy,r,a0,a1):
    n=max(1,math.ceil(abs(a1-a0)/45)); s=math.radians((a1-a0)/n); k=4/3*math.tan(s/4); o=[]; a=math.radians(a0); o.append(('M',cx+r*math.cos(a),cy+r*math.sin(a)))
    for i in range(n):
        b=a+s; o.append(('C',cx+r*(math.cos(a)-k*math.sin(a)),cy+r*(math.sin(a)+k*math.cos(a)),cx+r*(math.cos(b)+k*math.sin(b)),cy+r*(math.sin(b)-k*math.cos(b)),cx+r*math.cos(b),cy+r*math.sin(b))); a=b
    return o
# ---- swan
def swan(slit=26,eye=19,feathers=2):
    b=closed(('M',985,395),('C',990,730,790,960,500,960),('C',225,960,40,765,40,490),('C',40,225,205,45,425,45),('C',560,45,655,125,662,243),('L',566,300),('C',548,232,500,192,430,192),('C',290,192,196,312,196,470),('C',196,560,262,606,360,592),('C',600,556,830,560,985,395))
    b=D(b,circ(545,150,eye))
    if feathers: b=D(b,st(P(('M',1100,500),('C',900,720,650,720,420,712)),slit))
    if feathers>1: b=D(b,st(P(('M',1100,650),('C',850,840,680,835,520,822)),slit))
    k=slit*1.0; bk=closed(('M',662+4,243+k),('C',705,300,735,350,742,425),('C',690,390,620,360,572,300+k))
    return b,bk
# ---- multi-line letters: skeleton baseline = 0
def tracks(t=34,g=34,lines=3,R_=300,r=200,m=158,sp=78,word='Gleamup'):
    S=lines*t+(lines-1)*g; h=S/2; x=0; A=Path(); B=Path(); A=[];B=[]
    def put(sk,l,ri):
        nonlocal x
        dx=x-l; U1=U(*[T(st(P(*c),S),dx) for c in sk]); 
        if lines==3: A.append(D(U1,U(*[T(st(P(*c),S-2*t),dx) for c in sk]))); B.append(U(*[T(st(P(*c),t),dx) for c in sk]))
        if lines==1: A.append(U1)
        if lines==2: A.append(D(U1,U(*[T(st(P(*c),g),dx) for c in sk])))
        x=dx+ri+sp
    X=2*r; V=lambda x0,y0,y1:[('M',x0,y0),('L',x0,y1)]
    for c in word:
        if c=='G': put([arc(R_,-R_,R_,-42,-360)+[('L',R_-60,-R_)]],-h,2*R_+h)
        if c=='l': put([V(0,h,-2*R_-h)],-h,h)
        if c=='e': put([arc(r,-r,r,40,360)[::1] and list(arc(r,-r,r,48,360))+[('L',0,-r)]],-h,X+h)
        if c=='a': put([arc(r,-r,r,0,360)+[('L',X,-r)],V(X,h,-X-h)],-h,X+h)
        if c=='m': put([V(0,h,-X-h),[('M',0,0),('L',0,-X+m)]+arc(m,-X+m,m,-180,0)[1:]+[('L',2*m,h)],[('M',2*m,h),('L',2*m,-X+m)]+arc(3*m,-X+m,m,-180,0)[1:]+[('L',4*m,h)]],-h,4*m+h)
        if c=='u': put([[('M',0,-X-h),('L',0,-r)]+arc(r,-r,r,180,0)[1:]+[('L',X,-X-h)]],-h,X+h)
        if c=='p': put([arc(r,-r,r,180,540)+[('L',0,-r)],V(0,-X-h,200+h)],-h,X+h)
    return U(*A),(U(*B) if B else Path())
# ---- hidden space: only the shadow of each letter is drawn
def unseen(s='Gleamup',dx=62,dy=62,tr_=30,fn='Archivo',**ax):
    w=text(s,fn,1000,tr_,**(ax or dict(wght=800,wdth=112))); return D(T(w,dx,dy),w),w
# ---- seal
def ring_text(s,fn,sz,rad,mid,top=True,track=0,**ax):
    f=font(fn,**ax); gl=[(glyph(f,c)) for c in s]; k=sz/1000; ad=[w*k+track for _,w in gl]; tot=sum(ad)-track; a=-tot/2; o=[]
    for (g,w),dd in zip(gl,ad):
        th=(a+w*k/2)/rad; ang=math.degrees(th)
        if top: o.append(T(T(g,-w*k/2,-rad,k),0,0,1,rot=ang+mid))
        else: o.append(T(T(g,-w*k/2,rad+sz*.70,k),0,0,1,rot=-ang+mid))
        a+=dd
    return U(*o)
def grow(p,w): return U(p,st(p,w*2,LineCap.ROUND_CAP,LineJoin.ROUND_JOIN))
def heron(slit=26,eye=17,feathers=2,crest=True):
    b=closed(('M',1000,430),('C',1000,750,790,960,510,960),('C',240,960,60,775,60,520),('C',60,250,215,70,425,70),('C',545,70,630,130,646,225),('L',560,292),('C',538,238,496,205,436,205),('C',300,205,196,325,196,490),('C',196,585,262,630,362,616),('C',610,582,850,590,1000,430))
    if crest: b=U(b,closed(('M',470,72),('C',360,40,240,20,95,60),('C',220,66,300,100,350,130)))
    b=D(b,circ(538,150,eye))
    if feathers: b=D(b,st(P(('M',1120,520),('C',910,750,660,748,430,738)),slit))
    if feathers>1: b=D(b,st(P(('M',1120,670),('C',860,866,690,858,540,846)),slit))
    return b,closed(('M',664,250),('C',730,330,778,420,800,530),('C',735,450,660,375,578,316))
def hidden(shape='disc',by=(190,690),bx=(300,405),hy=(390,480),gold=38,neck=0,trim=875):
    s=circ(500,500,500) if shape=='disc' else rr(0,0,1000,1000,(420,120,120,420) if shape=='D' else 230)
    tool=U(rect(bx[0],by[0],bx[1]-bx[0],by[1]-by[0]),rect(bx[1]-1,hy[0],800,hy[1]-hy[0]))
    if neck: tool=U(tool,rect(bx[1]-1,hy[0]-neck,70,hy[1]-hy[0]+2*neck))
    return D(s,tool,rect(trim,0,400,hy[1])),rect(bx[0],by[0],gold,by[1]-by[0])
def seal(small=False):
    ax=dict(wght=600 if not small else 720,opsz=60 if not small else 20)
    g=glyph(font('Playfair',**ax),'G')[0]; u=glyph(font('Playfair',**ax),'U')[0]; u=T(u,168,165); gp=18 if not small else 28
    b=u.bounds; gb=g.bounds
    # one clean crossing: the U passes in front of the G's lower bowl, the G's arms stay in front of the U
    R1=rect(-100,-900,2000,740); gu=D(g,D(grow(u,gp),R1)); uu=D(u,I(grow(g,gp),R1)); bb=U(gu,uu).bounds; m=lambda p,s:T(p,-(bb[0]+bb[2])/2*s,-(bb[1]+bb[3])/2*s,s)
    if small: s=1.10; return U(D(circ(0,0,700),circ(0,0,640)),m(gu,s)),m(uu,s)
    s=1.0; n=48; sc=U(circ(0,0,985),*[circ(985*math.cos(2*math.pi*i/n),985*math.sin(2*math.pi*i/n),46) for i in range(n)])
    rg=U(D(sc,circ(0,0,968)),D(circ(0,0,648),circ(0,0,630)))
    t=U(ring_text('GLEAMUP','Playfair',235,725,0,True,34,wght=640,opsz=30),ring_text('CLEANING SERVICES','InterTight',128,763,0,False,26,wght=560))
    dots=U(*[T(circ(0,0,20),808*math.cos(math.radians(a)),808*math.sin(math.radians(a))) for a in(16,164)])
    return U(m(gu,s),t),U(m(uu,s),rg,dots)
