"""Flat vector application scenes, 1600 x 1000. Simulations only; logo geometry is the delivered SVG."""
from comp import *
def P_(dd,f,ex=''): return f'<path d="{dd}" fill="{f}" {ex}/>'
def R(x,y,w,h,f,r=0,ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {ex}/>'
def L_(dd,c,w=3): return f'<path d="{dd}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def Ci(x,y,r,f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>'
def tee(c,line,rib,s=1,dx=0,dy=0,polo=None):
    b=P_('M690 128C728 176 872 176 910 128L1062 176C1118 196 1150 236 1172 296L1262 540L1112 596L1064 470L1070 944C1070 952 1064 956 1056 956H544C536 956 530 952 530 944L536 470L488 596L338 540L428 296C450 236 482 196 538 176Z',c)
    b+=L_('M1064 470L1048 330M536 470L552 330',line)+L_('M1244 508L1104 560M356 508L496 560',line)
    b+=L_('M548 930H1052',line) if not polo else L_('M534 880H1066',line)
    if polo: b+=P_('M676 116C720 150 760 156 800 158C840 156 880 150 924 116L960 158L868 262L800 176L732 262L640 158Z',polo)+R(784,176,32,214,polo)+Ci(800,250,6,line)+Ci(800,310,6,line)+Ci(800,366,6,line)
    else: b+=P_('M690 128C728 176 872 176 910 128L884 120C850 152 750 152 716 120Z',rib)
    return f'<g transform="translate({dx} {dy}) scale({s})">{b}</g>'
def van(c,glass,trim,line,floor):
    b=R(0,778,1600,222,floor)
    b+=P_('M150 330Q150 262 218 262H1060C1140 262 1196 296 1234 360L1312 492L1420 528C1462 542 1478 574 1478 616V728Q1478 762 1444 762H184Q150 762 150 728Z',c)
    b+=P_('M1078 322H1118C1156 322 1180 338 1200 372L1268 492H1078Z',glass)+L_('M1050 290V742M1050 520H1290M700 742H1050M1050 742',line)+L_('M1090 540H1130',line,6)
    b+=R(150,700,1328,62,trim,16)+P_('M1402 556H1452C1466 572 1472 590 1474 612H1420Z','#F4F1E8')+R(150,430,18,96,'#C2402A',4)
    for x in (400,1230): b+=P_(f'M{x-128} 762A128 128 0 0 1 {x+128} 762Z',trim)+Ci(x,770,100,'#1b1c1d')+Ci(x,770,56,'#c9cbca')+Ci(x,770,20,'#1b1c1d')
    return b
def lines(x,y,ws,c,h=7,g=22): return ''.join(R(x,y+i*g,w,h,c) for i,w in enumerate(ws))
M={}
# ------------------------------------------------ 01
b=R(0,0,1600,1000,'#E9E7DF')+R(0,900,1600,100,'#CFCCC2')+R(250,90,1100,810,'#151716')
for x,w in ((268,520),(806,526)): b+=R(x,108,w,792,'#B9C6B5')
b+=R(790,108,14,792,'#151716')+R(744,440,12,190,'#151716',6)+R(840,440,12,190,'#151716',6)
b+=logo('precision','primary','white',1069,430,w=360,ax=.5)+logo('precision','symbol','white',528,430,h=96,ax=.5)
M['precision','glass_signage']=svg(1600,1000,b)
b=R(0,0,1600,1000,'#A8B9A3')+R(190,250,580,350,'#F6F5F0')+logo('precision','primary','color',480,418,w=300,ax=.5,ay=.45)
b+=R(830,400,580,350,'#151716')+logo('precision','symbol','reversed',876,446,h=72)+tx('Name Surname',876,664,20,'#F6F5F0',wght=560)+tx('Role',876,692,20,'#A8B9A3')
M['precision','business_card']=svg(1600,1000,b)
th='<defs><pattern id="th" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(28)"><rect width="5" height="5" fill="#F6F5F0"/><rect width="5" height="1.3" fill="#c9c7bd"/></pattern></defs>'
t,W,H=raw('precision','primary','white'); h=600*H/W
b=th+R(0,0,1600,1000,'#DAD9D1')+tee('#1c1e1d','#3a3d3b','#111',.98,-300,30,polo='#151716')+logo('precision','primary','reversed',535,330,w=118)
b+=Ci(1275,500,278,'#1c1e1d')+f'<svg x="1055" y="{500-440*H/W*.45:.1f}" width="440" height="{440*H/W:.1f}" viewBox="0 0 {W:g} {H:g}"><g>'+re.sub(r'fill="#fff(fff)?"','fill="url(#th2)"',t,flags=re.I)+'</g></svg>'
b+=f'<defs><pattern id="th2" width="34" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(28)"><rect width="34" height="34" fill="#F6F5F0"/><rect width="34" height="8" fill="#cbc9bf"/></pattern></defs>'
M['precision','uniform_embroidery']=svg(1600,1000,b)
# ------------------------------------------------ 02
M['fresh','staff_tshirt']=svg(1600,1000,R(0,0,1600,1000,'#FF642E')+tee('#FFB9D5','#E893B4','#321633')+logo('fresh','primary','color',800,520,w=440,ax=.5,ay=.5))
M['fresh','company_van']=svg(1600,1000,R(0,0,1600,1000,'#FFB9D5')+van('#FF642E','#321633','#321633','#D84A1A','#321633')+logo('fresh','primary','color',610,474,w=740,ax=.5,ay=.5))
b=R(0,0,1600,1000,'#321633')+R(590,50,420,900,'#120812',56)+R(606,66,388,868,'#FFFFFF',42)
b+=f'<clipPath id="av"><circle cx="672" cy="190" r="42"/></clipPath><g clip-path="url(#av)">'+logo('fresh','avatar','pink',630,148,w=84)+'</g>'
b+=tx('gleamup',636,118,20,'#120812',wght=650)+''.join(R(748+i*78,176,52,9,'#120812',4)+R(748+i*78,194,52,6,'#cfc8cf',3) for i in range(3))+lines(630,254,(210,150),'#cfc8cf')+R(630,306,340,38,'#321633',10)+tx('Book',800,331,16,'#FFB9D5',anchor=.5,wght=600)
cs=[('#FFB9D5','color'),('#321633','reversed'),('#FF642E','color'),('#FF642E',0),('#FFB9D5','g'),('#321633',0),('#321633','g2'),('#FF642E','color'),('#FFB9D5',0)]
S3=129.3
for i,(c,q) in enumerate(cs+cs[:3]):
    x,y=606+i%3*S3,366+i//3*S3; b+=R(f'{x:.1f}',f'{y:.1f}',S3-1.5,S3-1.5,c); cx,cy=x+S3/2,y+S3/2
    if q in('color','reversed'): b+=logo('fresh','primary',q,cx,cy,w=92,ax=.5,ay=.5)
    elif q: b+=logo('fresh','symbol','color' if q=='g' else 'reversed',cx,cy,h=84,ax=.5,ay=.5)
    else: b+=R(f'{cx-13:.1f}',f'{cy-40:.1f}',26,80,'#321633' if c!='#321633' else '#FF642E',13)
b+=R(120,250,380,500,'#FF642E')+logo('fresh','symbol','color',310,500,h=360,ax=.5,ay=.5)+R(1100,250,380,500,'#FFB9D5')+logo('fresh','primary','color',1290,500,w=290,ax=.5,ay=.5)
b+=f'<rect x="590" y="50" width="420" height="900" rx="56" fill="none" stroke="#5a3a5c" stroke-width="3"/>'
M['fresh','instagram_profile']=svg(1600,1000,b)
# ------------------------------------------------ 03
M['authority','commercial_van']=svg(1600,1000,R(0,0,1600,1000,'#DDE5E4')+van('#003F47','#0b1f22','#D2EB54','#0a5a64','#B4C1C0')+logo('authority','primary','reversed',590,470,w=760,ax=.5,ay=.5))
b=R(0,0,1600,1000,'#C9D6D6')+R(0,900,1600,100,'#8FA1A1')+R(90,150,1420,750,'#EDF1F0')+R(90,150,1420,240,'#003F47')+logo('authority','primary','reversed',800,270,w=780,ax=.5,ay=.5)
for i in range(6): b+=R(130+i*226,430,206,470 if i in(2,3) else 400,'#17474d' if i in(2,3) else '#6f9296')
b+=R(772,600,8,130,'#D2EB54',4)+R(812,600,8,130,'#D2EB54',4)
M['authority','building_sign']=svg(1600,1000,b)
b=R(0,0,1600,1000,'#D2EB54')+R(470,60,660,934,'#FFFFFF')+logo('authority','primary','black',530,120,w=270)+tx('INVOICE',1070,146,20,'#000','Archivo',60,1,wght=600,wdth=118)
b+=lines(530,250,(150,190,120),'#c4c4c4')+lines(900,250,(170,130,150),'#c4c4c4')+R(530,380,540,2,'#000')
for i in range(6): b+=R(530,412+i*48,220+(i*37)%90,8,'#9a9a9a')+R(990,412+i*48,80,8,'#9a9a9a')+R(530,440+i*48,540,1,'#dddddd')
b+=R(530,712,540,2,'#000')+R(890,740,180,14,'#000')+logo('authority','symbol_small','black',530,900,h=34)+lines(590,906,(170,110),'#c4c4c4',6,18)
M['authority','invoice']=svg(1600,1000,b)
# ------------------------------------------------ 04
e=lambda k,v,x,y,w:logo(k,v,'white',x+1.6,y+1.6,w=w,ax=.5,ay=.5)+logo(k,v,'black',x-1.2,y-1.2,w=w,ax=.5,ay=.5,extra='opacity=".28"')+logo(k,v,'color',x,y,w=w,ax=.5,ay=.5).replace('#281d19','#EEE8DD').replace('#281D19','#EEE8DD')
b=R(0,0,1600,1000,'#281D19')+P_('M0 0H420V420L980 1000H0Z','#32251f')+R(170,300,560,340,'#F3EEE5')+e('after','primary',450,470,300)
b+=R(850,370,560,340,'#F3EEE5')+logo('after','symbol','color',900,420,h=64)+tx('Name Surname',900,630,21,'#281D19','Newsreader',opsz=14,wght=480)+tx('Role',900,660,21,'#777B59','Newsreader',opsz=14,wght=420)
M['after','business_card']=svg(1600,1000,b)
b=R(0,0,1600,1000,'#CFC6B7')+P_('M560 0H700V560L1330 1000H960L560 560Z','#E6DFD2')+R(1130,0,470,1000,'#281D19')+R(1100,0,30,1000,'#1c1411')+R(1180,470,14,150,'#C8C2B7',7)
b+=R(80,330,400,280,'#3a2e28')+''.join(Ci(x,y,5,'#8d8172') for x in(102,458) for y in(352,588))+logo('after','primary','reversed',280,474,w=250,ax=.5,ay=.5)
M['after','door_plaque']=svg(1600,1000,b)
def bottle(x,s): 
    return f'<g transform="translate({x} 0)">'+R(-46,120,92,104,'#1a1310',8)+P_('M-52 224H52V262C52 300 150 312 150 392V860Q150 890 120 890H-120Q-150 890 -150 860V392C-150 312 -52 300 -52 262Z','#4a2f20')+R(-150,470,300,300,'#F3EEE5')+'</g>'
b=R(0,0,1600,1000,'#777B59')+R(0,890,1600,110,'#62664a')+bottle(620,1)+bottle(1000,1)
b+=logo('after','primary','color',620,606,w=196,ax=.5,ay=.5)+tx('SURFACE',620,730,13,'#281D19','Newsreader',160,.5,opsz=14,wght=480)+logo('after','symbol','color',1000,596,h=104,ax=.5,ay=.5)+tx('GLASS',1000,730,13,'#281D19','Newsreader',160,.5,opsz=14,wght=480)
M['after','product_label']=svg(1600,1000,b)
for (k,n),s in M.items(): open(f'{ROOT}/{DIRS[k]}/Mockups/gleamup_{SL[k]}_{n}.svg','w').write(s)
