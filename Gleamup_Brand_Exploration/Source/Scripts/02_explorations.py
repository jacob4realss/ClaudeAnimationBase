"""Phase A round two: lettering studies for Fresh Club, wordmark tests for the others."""
import sys; from gl import *; import fresh as F
OUT=sys.argv[1]
B=[('B1 slit pills, level',F.flat(F.wordmark())),('B2 "up" hops',F.flat(F.wordmark(up=110)))]
# B3 rising x-height
o=[];x=0
for i,(c,f) in enumerate([('g',F.g),('l',F.l),('e',F.e),('a',F.a),('m',F.m),('u',F.u),('p',F.p)]):
    q,w=f(); s=.72+.09*i; o.append(T(q,x,0,s)); x+=w*s+26
B.append(('B3 crescendo',U(*o)))
f=font('Unbounded',wght=800); B.append(('B4 ref weight',wpath(word(f,'gleamup',-40))))
f=font('BricolageGrotesque',opsz=96,wdth=100,wght=800); B.append(('B5 bricolage tight',wpath(word(f,'gleamup',-30))))
# B6 shared stem ribbon m-u-p
def rib():
    S,C,X=F.ST,F.C,F.X; st=S+C; w=4*S+3*C+0
    mm=F.m()[0]; uu=T(F.u()[0],2*st,0); pp=T(F.p()[0],3*st,0); return U(mm,uu,pp)
B.append(('B6 shared stems m-u-p',U(*[T(q,x) for (_,q,x,_) in F.wordmark()[:4]],T(rib(),F.wordmark()[4][2]))))
sheet(B,2,OUT+'/B.svg',(950,480))
# wordmark tests
E=[]; g=30
hs=lambda H,g:(I(circ(H/2,-H/2,H/2),rect(-1,-H-1,H/2+1-g/2,H+2)),rect(H/2+g/2,-H/2,H/2,H/2))
for fn,ax in [('InterTight',dict(wght=500)),('InterTight',dict(wght=600)),('InstrumentSans',dict(wght=500,wdth=100))]:
    w=word(font(fn,**ax),'leamup'); H=-w[0][1].bounds[1]; g=H*.05; a,b=hs(H,g)
    E.append((f'A9 emblem as initial {fn} {ax}',U(a,b,T(wpath(w),H+45))))
f=font('Newsreader',opsz=72,wght=380)
w=word(f,'Gleamup')
H=690
def lblade(h,ws,foot,drop): return poly((0,-h),(ws,-h-0),(ws,0),(ws+foot,drop),(foot*.42,drop),(0,0))
G=glyph(f,'G')[0]
def withl(L,adv,x0=0):
    out=[G]; x=w[1][2]+x0
    out.append(T(L,x)); rest=w[2:]; dx=x+adv-rest[0][2]
    return U(*out,*[T(q,xx+dx) for _,q,xx in rest])
E.append(('D7 l = blade, cast below',withl(lblade(940,66,330,190),110,30)))
E.append(('D8 l = blade, foot on line',withl(poly((0,-940),(66,-940),(66,-62),(190,0),(0,0)),165,30)))
E.append(('D9 G: light enters the opening',U(D(G,poly((420,-420),(420,-400),(-100,-60),(-100,-130))),*[T(q,x) for _,q,x in w[1:]])))
sq=rect(0,0,1000,1000)
E.append(('D10 dark room, light to floor',D(sq,poly((300,-1),(380,-1),(380,560),(1001,1001-0),(700,1001),(300,560)))))
E.append(('D11 tall room',D(rect(0,0,760,1000),poly((250,-1),(330,-1),(330,590),(761,850),(761,1001),(700,1001),(250,590)))))
E.append(('D12 door + cast',U(rect(0,0,300,700),poly((0,740),(300,740),(620,1000),(320,1000)))))
sheet(E,3,OUT+'/E.svg',(640,400),pad=50)
