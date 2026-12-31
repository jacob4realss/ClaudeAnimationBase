"""Construction and clear-space drawings, generated from the same parameters as the artwork."""
from comp import *
from logos import *
C_='#D6336C'
def ln(x1,y1,x2,y2,w): return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{C_}" stroke-width="{w}" fill="none"/>'
def cons(k):
    o=[]
    def art(p,f='#1a1a1a'): return f'<path d="{d(p)}" fill="{f}" fill-opacity=".9"/>'
    t=lambda s,x,y,sz,an=0: tx(s,x,y,sz,C_,anchor=an,wght=520)
    if k=='precision':
        R=372.5;o=[art(precision_G()[0]),f'<circle cx="{R}" cy="-363.5" r="{R}" fill="none" stroke="{C_}" stroke-width="3"/>',ln(-90,0,860,0,2),ln(-90,-363.5,860,-363.5,2),ln(-90,-727,860,-727,2),t('cap height',780,-742,24),t('1/2',780,-378,24),t('baseline',780,-14,24),ln(R,-800,R,60,2),ln(R+36,-800,R+36,60,2),t('slit 36',R+50,-790,24)]; vb=(-110,-840,1060,930)
    elif k=='fresh':
        w=fresh(); o=[art(flat(w))]; W=flat(w).bounds[2]
        x0=w[0][1];o+=[ln(-60,-470+ -0,W+60,-470-300*(W+60)/ (w[-1][1]+130),3),ln(-60,0,W+60,0,2),ln(-60,226,W+60,226,2),ln(-60,-770,W+60,-770,2)]
        for (q,x,c),i in zip(w,range(7)):
            S_=172+90*i/6
            if c in 'gmup':
                o.append(f'<rect x="{x+S_:.1f}" y="{-330 if c!="g" else -260}" width="64" height="64" fill="{C_}"/>')
        o+=[t('slit 64, constant',900,310,70),t('l and p share one top line',900,-800,70),t('equal descenders',-40,310,70)]; vb=(-100,-880,W+220,1210)
    elif k=='authority':
        a,b=emblem(); o=[art(a,'#555'),art(b)]+[ln(-60,y,1060,y,2) for y in (-1000,-718,-578,-282,0)]+[ln(x,-1060,x,60,2) for x in (0,282,718,1000)]+[ln(-60,-1060+0,420,-580,3)]+[t('lid 282',1075,-850,30),t('opening 140',1075,-638,30),t('band 282',1075,-130,30),t('45 degrees',-60,-1080,30)]; vb=(-100,-1130,1440,1230)
    else:
        a,b=room(); L=[q for q in after() if q[2]=='l'][0][0]; o=[art(a),art(b),art(T(L,1230,0,1.0))]; s=440/620
        o+=[ln(380,-440,1100,-440+720*s,3),ln(300,-1060,300,60,2),ln(380,-1060,380,60,2),ln(1304-60,-91-60*91/128,1304+190,-91+190*91/128,3),t('35.4 degrees',640,-330,30) if 0 else '',t('35.4 degrees',1450,-60,30),t('the same light',1330,-900,30)]; vb=(-60,-1100,1760,1220)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join("%.0f"%v for v in vb)}">{"".join(o)}</svg>'
def clear(k):
    _,W,H=raw(k,'primary','black'); m={'precision':363,'fresh':187,'authority':1.62*686*.282,'after':470}[k]
    g=lambda x,y,w,h:f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{C_}" fill-opacity=".14"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-m:.0f} {-m:.0f} {W+2*m:.0f} {H+2*m:.0f}">'+g(-m,-m,W+2*m,m)+g(-m,H,W+2*m,m)+g(-m,0,m,H)+g(W,0,m,H)+logo(k,'primary','black',0,0,w=W)+'</svg>'
