"""Second exploration: four blue / white / gold identities. env: Q (output) P S PY GLEAMUP_FONTS"""
import os,sys,json,cairosvg,pymupdf
os.environ['P']=os.environ['Q']            # comp.py places artwork from this root
import system; from system import *
from comp import tx,svg,logo,size; import scenes; from scenes import R,Ci,P_,tee,van,lines
Q=os.environ['Q']; S=os.environ['S']; W_='#FFFFFF'
# ------------------------------------------------------------------ geometry
def ann(a,b): return D(circ(500,500,a),circ(500,500,b))
def wedge(a0,a1,r=1500): return poly((500,500),*[(500+r*math.cos(math.radians(a0+(a1-a0)*i/12)),500+r*math.sin(math.radians(a0+(a1-a0)*i/12))) for i in range(13)])
def drop(cx,cy,r,h):
    p=Path(); n=p.getPen(); n.moveTo((cx,cy-h)); n.curveTo((cx+r*.2,cy-h*.64),(cx+r,cy-r*.8),(cx+r,cy)); n.curveTo((cx+r,cy+r*K),(cx+r*K,cy+r),(cx,cy+r)); n.curveTo((cx-r*K,cy+r),(cx-r,cy+r*K),(cx-r,cy)); n.curveTo((cx-r,cy-r*.8),(cx-r*.2,cy-h*.64),(cx,cy-h)); n.closePath(); return p
def sweep(inn=270,bw=150,a=-46,over=60,slit=40,x0=545): return D(ann(500,inn),wedge(a,0),rect(480,400,800,100+bw/2+slit)),rect(x0,500-bw/2,500+over-(x0-500),bw)
def facade(w=290,g=55,th=230,sl=44,m=.62,y0=690):
    a=[];b=[]
    for i in range(3):
        x=i*(w+g); f=lambda X,o:y0-m*X+o; q=lambda t,u:poly((x,f(x,t)),(x+w,f(x+w,t)),(x+w,f(x+w,u)),(x,f(x,u))); r=rect(x,0,w,1000)
        a.append(D(r,q(-sl,th+sl))); b.append(I(r,q(0,th)))
    return U(*a),U(*b)
def light(r1=245,g=36,hs=(84,84,84),fr=(.78,.50,.24)):
    C0=circ(500,500,500); y=500; cs=circ(500,y,r1+g); top=D(I(C0,rect(0,0,1000,y)),cs); sun=I(circ(500,y,r1),rect(0,0,1000,y)); bl=[top];go=[sun]; y+=g
    for h,f in zip(hs,fr): s=I(C0,rect(0,y,1000,h)); m=r1*f; bl.append(D(s,rect(500-m-g,y-1,2*m+2*g,h+2))); go.append(I(s,rect(500-m,y,2*m,h))); y+=h+g
    bl.append(I(C0,rect(0,y,1000,1000))); return U(*bl),U(*go)
def dropG(cut=.74,cx=.845,r=70,h=158,top=.085):
    g=glyph(font('DMSerifDisplay'),'G')[0]; b=g.bounds; w,H=b[2]-b[0],b[3]-b[1]; g=T(g,-b[0],0)
    return D(g,rect(w*cut,b[1]-10,w,H*.42)),drop(w*cx,b[1]+H*top+h,r,h)
def letters(f,ax,gaps,s='leamup'):
    x=0;o=[]
    for i,c in enumerate(s): g=glyph(font(f,**ax),c)[0]; b=g.bounds; o.append(T(g,x-b[0])); x+=b[2]-b[0]+(gaps+[0])[i]
    return U(*o)
def lock(sym,H,w,gap,dy=0): s=H/1000; q=[(n,T(p,0,dy-H,s),r) for n,p,r in sym]; return q+[('letters',T(w,bnd(q)[2]+gap-w.bounds[0]),'word')]
two=lambda t,a='ink',b='accent':[('blue',t[0],a),('gold',t[1],b)]
def stack(sym,w,H,gap,asc): 
    b=w.bounds; W=b[2]-b[0]; s=H/1000; q=bnd(sym); return [(n,T(p,(W-(q[2]-q[0])*s)/2-q[0]*s,-asc-gap-H,s),r) for n,p,r in sym]+[('letters',T(w,-b[0]),'word')]
V={}
fg=letters('Figtree',dict(wght=650),[76,48,54,82,84]); fs=letters('Figtree',dict(wght=700),[92,62,68,92,94])
V['sweep']=dict(primary=lock(two(sweep()),735,fg,88),symbol=two(sweep()),small=lock(two(sweep(slit=66,bw=170,x0=560,over=50)),735,fs,104),symbol_small=two(sweep(inn=255,slit=80,bw=180,x0=570,over=40,a=-50)))
wd=text('Gleamup','InstrumentSans',1000,-6,wght=600,wdth=100); ws=text('Gleamup','InstrumentSans',1000,14,wght=680,wdth=100)
V['facade']=dict(primary=lock(two(facade()),860,wd,210,80),stacked=stack(two(facade()),wd,1150,300,720),symbol=two(facade()),small=lock(two(facade(w=270,g=85,sl=72,th=220)),900,ws,200,100),symbol_small=two(facade(w=262,g=100,sl=88,th=220)))
gl=dropG(); gs=dropG(r=84,h=172,top=.06,cut=.68,cx=.85); tl=text('leamup','DMSerifDisplay',1000,6); ts=text('leamup','DMSerifDisplay',1000,24)
wl=lambda g,t,q:[('G',g[0],'ink'),('drop',g[1],'accent'),('letters',T(t,bnd(two(g))[2]+q-t.bounds[0]),'word')]
V['drop']=dict(primary=wl(gl,tl,42),symbol=two(gl),small=wl(gs,ts,62),symbol_small=two(gs))
fr_=dict(wght=470,opsz=60,SOFT=0,WONK=0); lw=text('Gleamup','Fraunces',1000,6,**fr_); ls=text('Gleamup','Fraunces',1000,20,**{**fr_,'wght':580,'opsz':20})
V['light']=dict(primary=lock(two(light()),1050,lw,240,176),stacked=stack(two(light()),lw,1250,300,740),symbol=two(light()),small=lock(two(light(r1=235,g=70,hs=(170,),fr=(.62,))),1100,ls,230,200),symbol_small=two(light(r1=225,g=84,hs=(170,),fr=(.60,))))
K4=list(V); DIRS.clear(); DIRS.update(sweep='05_Sweep',facade='06_Facade',drop='07_Clear_Drop',light='08_First_Light')
import comp; comp.SL.update({k:v[3:].lower() for k,v in DIRS.items()}); SL=comp.SL
NM=dict(sweep='Sweep',facade='Facade',drop='Clear Drop',light='First Light')
# colours: symbol blue, accent, letters
OPT={k:dict(w1=w,n=n+5,bg2=g,floor=f,van=v) for n,(k,w,g,f,v) in enumerate([('sweep',900,'#DCE5F1','#C3D0E2','#14305C'),('facade',980,'#D6E4FB','#BCD1F4',W_),('drop',900,'#CFE0F5','#B4CDEA','#0C2350'),('light',980,'#EDE4CF','#DDD0B2',W_)])}
HV=lambda k:'horizontal' if 'horizontal' in V[k] else 'primary'
PA={'sweep':dict(color=('#0B2347','#C4962F','#0B2347'),reversed=(W_,'#D9AE4C',W_)),
 'facade':dict(color=('#1D56CF','#E0A62A','#0C1F45'),reversed=(W_,'#F0BC45',W_)),
 'drop':dict(color=('#0F2F6B','#2F86E0','#0F2F6B'),reversed=('#DDBB6C',W_,'#DDBB6C')),
 'light':dict(color=('#17335C','#CC9A34','#17335C'),reversed=(W_,'#DDB04B',W_))}
for v in PA.values(): v['black']=('#000000',)*3; v['white']=(W_,)*3
GR=dict(sweep=(W_,'#0B2347','#C4962F'),facade=(W_,'#1D56CF','#0C1F45'),drop=('#E9F1FB','#0C2350','#2F86E0'),light=('#FBFAF5','#17335C','#CC9A34'))
fm=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
def compose(k,L,cw):
    b=bnd(L); by={}
    for _,p,r in L: by.setdefault(PA[k][cw][('ink','accent','word').index(r)],[]).append(p)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fm(b[2]-b[0])} {fm(b[3]-b[1])}" role="img"><title>Gleamup</title>'+''.join(f'<path fill="{c}" d="{d(T(U(*q),-b[0],-b[1]))}"/>' for c,q in by.items())+'</svg>',b[2]-b[0],b[3]-b[1]
def export():
    jobs=[]
    for k in K4:
        B=f'{Q}/{DIRS[k]}'; [os.makedirs(f'{B}/{t}',exist_ok=True) for t in('SVG','PNG','PDF')]
        for v,L in V[k].items():
            for cw in('color','reversed','black','white'):
                s,w,h=compose(k,L,cw); n=f'gleamup_{SL[k]}_{v}_{cw}'; open(f'{B}/SVG/{n}.svg','w').write(s); jobs+=[[z,f'{B}/SVG/{n}.svg',f'{B}/PNG/{n}_{z}.png'] for z in((512,) if 'symbol_small' in v else (1024,3000))]
                if 'small' not in v and cw!='white': cairosvg.svg2pdf(bytestring=s.encode(),write_to=f'{B}/PDF/{n}.pdf',output_width=w*.2,output_height=h*.2)
        L=V[k]['symbol']; b=bnd(L); s=540/max(b[2]-b[0],b[3]-b[1]); c=PA[k]['reversed']
        n=f'gleamup_{SL[k]}_avatar'; open(f'{B}/SVG/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><title>Gleamup</title><rect width="1000" height="1000" fill="{GR[k][1]}"/>'+''.join(f'<path fill="{c[r=="accent"]}" d="{d(T(p,500-(b[0]+b[2])/2*s,500-(b[1]+b[3])/2*s,s))}"/>' for _,p,r in L)+'</svg>'); jobs.append([1024,f'{B}/SVG/{n}.svg',f'{B}/PNG/{n}_1024.png'])
    json.dump(jobs,open(S+'/x/bgjobs.json','w')); print(len(jobs),'png jobs')
# ------------------------------------------------------------------ pages 1600 x 900
IDEA=dict(sweep=('One pass of the squeegee.','The G is a single circular stroke. The gold bar is the blade that made it.'),
 facade=('Light on clean glass.','Three tall office windows. A band of gold light crosses them without a mark in its way.'),
 drop=('One drop of clean water.','A classic serif G, with its upper tip replaced by a falling drop.'),
 light=('Ready before anyone arrives.','The sun comes up behind a doorway, and the polished floor carries its reflection.'))
def wrap(s,x,y,sz,f,mx,lead=1.45,**a):
    o='';l=''
    for w in s.split():
        if text(l+' '+w,'InterTight',sz,0,wght=a.get('wght',450)).bounds[2]>mx and l: o+=tx(l,x,y,sz,f,**a); y+=sz*lead; l=w
        else: l=(l+' '+w).strip()
    return o+tx(l,x,y,sz,f,**a)
dark=lambda k:PA[k]['color'][2]
def p1(k):
    w=OPT[k]['w1']
    return svg(1600,900,logo(k,'primary','color',800,450,w=w,ax=.5,ay=.5),GR[k][0])
def p2(k):
    a,b,c=GR[k]; D_=dark(k); o=R(0,0,1600,900,a)+R(800,0,800,900,b)
    o+=logo(k,'symbol','color',64,64,h=250)+tx(NM[k],64,420,40,D_,wght=560)+tx(IDEA[k][0],64,474,26,D_)+wrap(IDEA[k][1],64,512,20,D_,640)
    o+=logo(k,HV(k),'reversed',1200,300,w=520,ax=.5,ay=.5)
    o+=R(800,600,400,300,W_)+R(1200,600,400,300,'#000000')+logo(k,HV(k),'black',1000,750,w=250,ax=.5,ay=.5)+logo(k,HV(k),'white',1400,750,w=250,ax=.5,ay=.5)
    x=64
    for w in (180,120,80): o+=logo(k,'small','color',x,800,w=w,ay=.5); x+=w+44
    for h in (48,32,20): o+=logo(k,'symbol_small','color',x,800,h=h,ay=.5); x+=h+32
    return svg(1600,900,o)
def bottle(k,x,y,s):
    return f'<g transform="translate({x} {y}) scale({s})">'+R(-46,150,92,86,b_:=dark(k))+P_('M-52 244H52V276C52 312 140 322 140 396V850H-140V396C-140 322 -52 312 -52 276Z',W_)+R(-140,440,280,330,GR[k][1])+logo(k,'symbol','reversed',0,570,h=130,ax=.5,ay=.5)+logo(k,'small','reversed',0,712,w=170,ax=.5,ay=.5)+'</g>'
def p3(k):
    a,b,c=GR[k]; D_=dark(k); g2=OPT[k]['bg2']
    fl=OPT[k]['floor']
    if OPT[k]['van']!=W_: bc,tg,vg=OPT[k]['van'],'#0A1526','reversed'
    else: bc,tg,vg=W_,D_,'color'
    v=van(bc,'#A9C4E6' if vg=='reversed' else '#0C1F45',tg,'#8da0bb' if vg=='reversed' else '#c9d3e2',fl)+logo(k,HV(k),vg,590,475,w=720,ax=.5,ay=.5)
    o=R(0,0,1600,900,g2)+f'<svg x="0" y="0" width="960" height="900" viewBox="70 -150 1490 1397">{R(0,-200,1700,1000,g2)}{R(0,778,1700,600,fl)}{v}</svg>'
    pc=OPT[k].get('polo') or (b if k!='facade' else '#0C1F45')
    o+=f'<svg x="968" y="0" width="632" height="446" viewBox="300 60 1000 706" preserveAspectRatio="xMidYMid slice">{R(300,0,1000,900,W_)}{tee(pc,"#ffffff33",pc,polo="#08162F")}{logo(k,"small","reversed",942,330,w=182,ax=.5,ay=.5)}</svg>'
    o+=R(968,454,632,446,a if a!=W_ else '#F1F4F8')+R(1010,484,300,182,W_)+logo(k,HV(k),'color',1160,575,w=180,ax=.5,ay=.5)+R(1010,686,300,182,b)+logo(k,'symbol','reversed',1034,710,h=44)+tx('Name Surname',1034,824,12,W_,wght=600)+tx('Role',1034,842,12,W_)+tx('000 000 0000',1178,824,12,W_)+tx('name@website',1178,842,12,W_)
    o+=bottle(k,1476,440,.47)+R(960,0,8,900,W_)+R(960,446,640,8,W_)
    return svg(1600,900,o)
def four():
    o=''
    for i,k in enumerate(K4): x,y=i%2*800,i//2*450; cw=('color','reversed','reversed','color')[i]; o+=R(x,y,800,450,GR[k][cw=='reversed'])+logo(k,'primary',cw,x+400,y+225,w=OPT[k].get('w4',470),ax=.5,ay=.5)+tx('%02d  %s'%(OPT[k]['n'],NM[k]),x+32,y+418,16,W_ if cw=='reversed' else dark(k))
    return svg(1600,900,o)
def boards():
    pg=[('four',four())]+[(f'{k}_{n}',f(k)) for k in K4 for n,f in((1,p1),(2,p2),(3,p3))]; D_=pymupdf.open()
    for n,s in pg: open(f'{S}/x/bg_{n}.svg','w').write(s); D_.insert_pdf(pymupdf.open(stream=cairosvg.svg2pdf(bytestring=s.encode()),filetype='pdf'))
    D_.set_metadata({'title':'Gleamup blue and gold exploration','author':'Gleamup'}); D_.save(Q+'/'+PDF,garbage=4,deflate=True)
PDF='Gleamup_Blue_Gold_Presentation.pdf'
if __name__=='__main__': export(); boards()
