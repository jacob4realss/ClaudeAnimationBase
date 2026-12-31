"""Shared flat-vector scene parts: garment, van, simple shapes."""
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
