"""Third exploration: four logo styles. Run with env Q set to the output folder."""
import bluegold as B; from bluegold import *; from styles_art import *
V=B.V; V.clear(); two=B.two
hw=lambda g,w=800:letters('Archivo',dict(wght=w,wdth=112),g)
V['blade']=dict(primary=lock(two(hidden()),740,hw([58,34,36,58,58],780),62),symbol=two(hidden()))
hs=hidden(by=(170,710),bx=(285,430),hy=(375,500),gold=58,trim=860)
V['blade'].update(small=lock(two(hs),740,hw([76,50,52,76,76],780),80),symbol_small=two(hs))
V['tracks']=dict(primary=two(tracks()),symbol=two(tracks(word='G')),small=two(tracks(lines=1,t=124,sp=84)),symbol_small=two(tracks(lines=2,t=74,g=46,word='G')))
pw=text('Gleamup','Playfair',1000,10,wght=560,opsz=40); pws=text('Gleamup','Playfair',1000,26,wght=700,opsz=14)
sg=lambda sm:[(n,T(p,985,985),r) for n,p,r in two(seal(sm))]
rs=lambda:[(n,T(p,500,500,1/1.4),r) for n,p,r in two(seal(True))]
V['seal']=dict(primary=sg(False),horizontal=lock(rs(),1150,pw,240,270),symbol=rs(),small=lock(rs(),1200,pws,230,290),symbol_small=rs())
nw=text('Gleamup','Newsreader',1000,-4,opsz=72,wght=520); ns=text('Gleamup','Newsreader',1000,18,opsz=20,wght=640)
V['heron']=dict(primary=lock(two(heron()),1060,nw,200,120),stacked=stack(two(heron()),nw,1350,280,740),symbol=two(heron()),small=lock(two(heron(44,27,1)),1100,ns,190,140),symbol_small=two(heron(54,32,1)))
B.K4[:]=list(V); DIRS.clear(); DIRS.update(blade='09_Hidden_Blade',tracks='10_Tracks',seal='11_House_Seal',heron='12_Heron'); SL.update({k:v[3:].lower() for k,v in DIRS.items()})
NM.update(blade='Hidden Blade',tracks='Tracks',seal='House Seal',heron='Heron')
PA.update(blade=dict(color=('#1450D2','#F0B429','#1450D2'),reversed=(W_,'#F0B429',W_)),
 tracks=dict(color=('#1B4FC4','#D09A2C','#1B4FC4'),reversed=(W_,'#EDB949',W_)),
 seal=dict(color=('#0D2A57','#B98A2F','#0D2A57'),reversed=(W_,'#DDB765',W_)),
 heron=dict(color=('#0B2B52','#D9A02E','#0B2B52'),reversed=(W_,'#EDB949',W_)))
for v in PA.values(): v['black']=('#000000',)*3; v['white']=(W_,)*3
GR.update(blade=(W_,'#1450D2','#F0B429'),tracks=(W_,'#1B3FA0','#D09A2C'),seal=('#FBF9F3','#0D2A57','#B98A2F'),heron=('#E8F0F8','#0B2B52','#D9A02E'))
OPT.update(blade=dict(w1=940,n=9,bg2='#DCE7FC',floor='#BFD2F8',van='#1450D2',polo='#0C2A6E'),tracks=dict(w1=1000,n=10,bg2='#DBE4F7',floor='#C0CFEF',van=W_),
 seal=dict(w1=640,n=11,bg2='#EFE8D6',floor='#DDD2B6',van='#0D2A57',w4=330),heron=dict(w1=980,n=12,bg2='#D5E3F1',floor='#B9CEE3',van=W_))
IDEA.update(blade=('Style: hidden object','Look at the white space inside the G and you find a squeegee with a gold blade. The same trick as the arrow in the FedEx logo.'),
 tracks=('Style: multi-line modernism','Every letter is built from three parallel lines, like the tracks left by a floor machine. In the spirit of the lettering for the 1968 Mexico Olympics.'),
 seal=('Style: heritage seal','A G and a U linked together inside a scalloped gold seal, in the tradition of grand hotel crests and monograms.'),
 heron=('Style: animal emblem','A heron cleaning its own feathers. Its curved neck, beak and wing also draw the letter G.'))
B.PDF='Gleamup_Four_Styles_Presentation.pdf'
if __name__=='__main__': export(); boards()
