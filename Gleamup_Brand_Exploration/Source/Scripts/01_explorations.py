"""Phase A: 20+ rough black-and-white studies, internal exploration sheets."""
import sys; from gl import *
OUT=sys.argv[1]
# ---- font tests
it=[]
for n,ax,t in [('InterTight',{'wght':500},'Gleamup'),('InstrumentSans',{'wght':500,'wdth':100},'Gleamup'),('Geist',{'wght':500},'Gleamup'),('HankenGrotesk',{'wght':500},'Gleamup'),('SchibstedGrotesk',{'wght':500},'Gleamup'),('RethinkSans',{'wght':500},'Gleamup'),
 ('Archivo',{'wght':700,'wdth':125},'GLEAMUP'),('Archivo',{'wght':700,'wdth':112},'Gleamup'),('PublicSans',{'wght':700},'GLEAMUP'),
 ('InstrumentSerif',{},'Gleamup'),('BodoniModa',{'opsz':11,'wght':450},'Gleamup'),('CormorantGaramond',{'wght':500},'Gleamup'),('Newsreader',{'opsz':72,'wght':380},'Gleamup'),('Fraunces',{'opsz':144,'wght':350,'SOFT':0,'WONK':0},'Gleamup'),('LibreCaslonDisplay',{},'Gleamup'),('Gloock',{},'Gleamup'),('Playfair',{'opsz':60,'wght':400,'wdth':100},'Gleamup'),('DMSerifDisplay',{},'Gleamup')]:
    it.append((n+str(ax),wpath(word(font(n,**ax),t))))
sheet(it,3,OUT+'/fonts.svg',(640,230),pad=40)
# ---- A precision
A=[]
g=30
A.append(('A1 half + square',U(I(circ(0,0,500),rect(-500,-500,500-g,1000)),rect(g,g*0,500,500))))
A.append(('A2 one cut disc',D(circ(0,0,500),U(rect(-190,-170,800,80),D(circ(0,0,270),circ(0,0,190),rect(-90+90,-500,600,1000)),rect(-20,190,150,80)))))
A.append(('A3 three-quarter + cut',D(circ(0,0,500),rect(0,-600,600,600),rect(-g,-600,2*g,1200))))
A.append(('A4 one cut square',D(rect(-500,-500,1000,1000),rect(-230,-260,800,80),rect(-230,-260,80,520),rect(-230,180,460,80))))
A.append(('A5 cleared plane',D(rect(-500,-500,1000,1000),poly((0,-500),(500,-500),(500,0)),)))
it6=font('InterTight',wght=500); w=word(it6,'Gleamup')
G=w[0][1]; b=G.bounds
A.append(('A6 swept line',D(wpath(w),rect(-100,-300,5000,26))))
C=D(circ(0,0,360),circ(0,0,270),poly((0,0),(600,-330),(600,0)),rect(0,-40,600,500)); Cn=U(rect(40,0,320,88),rect(272,0,88,360))
C=U(C,I(D(circ(0,0,360),circ(0,0,270)),rect(-400,0,600,400)))
A.append(('A7 detached corner G',U(D(C,rect(200,-40,300,600)),rect(230,0,130,88) ,rect(272,0,88,360))))
w2=[x for x in w]; s=U(*[T(q,x,-88 if c in 'up' else 0) for c,q,x in w]); A.append(('A8 up raised one stroke',s))
sheet(A,4,OUT+'/A.svg',(480,420))
# ---- C authority emblem
S=[]; t=300
def lid(gap,r=420,top=0):
    N=1000; body=rr(0,0,N,N,(0,0,r,r)); inner=rr(t,-10,N-2*t,N-t+10,(0,0,max(r-t,0),max(r-t,0)))
    u=D(body,inner); return u
u=lid(0)
def GU(N=1000,t=290,gap=56,r=430,h=560):
    u=D(rr(0,0,N,N,(0,0,r,r)),rr(t,-10,N-2*t,N-t+10,(0,0,r-t,r-t)))
    s=gap*math.sqrt(2)
    top=poly((0,0),(N,0),(N-t*0,t),(t,t)); u=D(u,poly((-10,-10),(N+10,-10),(N+10,t+0),(t,t),(-10,-10)),rect(N-t,0,t,N-h))
    cut=poly((-50,-50-s/2+0),(N,N-s/2),(N,N+s/2),(-50,-50+s/2)); cut=I(cut,rect(-60,-60,t+60+40,t+60+40))
    return D(top,cut),D(u,cut)
a,u=GU(); S.append(('C1 G = lid + U',[(a,'#000'),(u,'#000')])); S.append(('C1b two tone',[(a,'#999'),(u,'#000')]))
half=lambda x0,x1:I(D(circ(0,0,500),circ(0,0,210)),rect(x0,-600,x1-x0,1200))
S.append(('C2 ring lifted',U(T(half(-600,0),-20,0),T(half(0,600),20,-290))))
br=U(rr(0,0,300,1000,(0,0,0,300)),rr(0,700,700,300,(0,0,0,300)))
S.append(('C3 interlocking brackets',U(D(rr(0,0,1000,1000,(0,0,0,420)),rect(300,-1,800,701),rect(740,600,400,500)),T(D(rr(0,0,1000,1000,(0,0,0,420)),rect(300,-1,800,701),rect(740,600,400,500)),1000,700+0,1,1,180))))
m=[]
for r in range(4):
    for c in range(4):
        if (r,c) in((0,0),(0,1),(0,2),(0,3),(1,0),(2,0),(3,0),(3,1),(3,2),(3,3),(2,3),(2,2)): m.append(rect(c*250+14,r*250+14,222,222))
S.append(('C4 modular coverage G',U(*m)))
S.append(('C5 rising planes',U(*[poly((i*330,1000),(i*330+290,1000),(i*330+290,600-i*300),(i*330,890-i*300)) for i in range(3)])))
q=lambda x,y,c:rr(x,y,480,480,c)
S.append(('C6 quarter modules',U(q(0,0,(480,0,0,0)),q(0,520,(0,0,0,480)),q(520,520,(0,0,480,0)),rr(520,0,480,240,(0,0,0,0)))))
pl=D(rr(0,0,1000,1000,(0,0,430,430)),rect(300,-1,400,300),rr(300,299,400,401,(0,0,130,130)))
S.append(('C7 U holds block',U(pl,rect(360,-60,280,380) if 0 else rect(356,0,288,300),rr(356,356,288,288,(0,0,80,80)))))
sheet(S,4,OUT+'/C.svg',(480,420))
# ---- D after hours
f=font('Newsreader',opsz=72,wght=380); w=word(f,'Gleamup'); N=[]
ang=lambda x,y0,y1,wd,sl:poly((x,y0),(x+wd,y0),(x+wd+sl*(y1-y0),y1),(x+sl*(y1-y0),y1))
G=glyph(f,'G')[0]; b=G.bounds
N.append(('D1 light across the G',D(G,ang(b[2]-60,b[1]-50,60,34,-.62))))
N.append(('D2 door ajar',U(rect(0,0,120,1000),poly((0,1040),(120,1040),(700,1400),(330,1400)))))
N.append(('D2b dark room',D(rect(-420,-200,1000,1500),U(rect(0,0,110,820),poly((0,820),(110,820),(420,1300),(60,1300))))))
N.append(('D3 l casts light',U(wpath(w),poly((w[1][2]+20,40),(w[1][2]+230,40),(w[1][2]+640,190),(w[1][2]+250,190)))))
N.append(('D4 arch aperture G',D(rr(0,0,760,1000,(380,380,0,0)),rr(130,130,500,740,(250,250,0,0)),rect(380,420,500,60)) ))
N[-1]=('D4 arch aperture G',U(D(rr(0,0,760,1000,(380,380,0,0)),rr(130,130,500,740,(250,250,0,0)),rect(380,330,500,200)),rect(400,530,360,60)))
N.append(('D5 broken hairlines',D(wpath(w),rect(-50,-335,4000,20))))
N.append(('D6 wordmark light shaft',D(wpath(w),ang(1500,-900,300,60,-.62))))
sheet(N,4,OUT+'/D.svg',(480,420))
