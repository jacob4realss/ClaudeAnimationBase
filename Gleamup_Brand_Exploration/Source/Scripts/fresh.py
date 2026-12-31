"""Direction 02 lettering, drawn from scratch: every letter is one inflated pill opened by the same slit."""
from gl import *
X,ST,C,OV=620,212,78,0     # x-height, stem, slit width
W2=2*ST+C                 # two-stem letter width
R=W2/2
def slitv(x,y0,y1): return rr(x,y0,C,y1-y0,C/2)
def slith(x0,x1,y): return rr(x0,y,x1-x0,C,C/2)
KK=.60                    # superelliptic handle: fuller than a circle
def l(H=880): return rr(0,-H,ST,H,(0,0,0,0) if 0 else 60),ST
def bowl(): return rr(0,-X,W2,X,R,KK)
def u(): return D(rr(0,-X,W2,X,(60,60,60,R),KK),U(slitv(ST,-X-99,-ST+20))),W2
def n(): return T(u()[0],W2,-X,1,1,180),W2
def m():
    w=3*ST+2*C; b=rr(0,-X,w,X,(60,R,60,60),KK)
    return D(b,slitv(ST,-X+ST-20,99),slitv(2*ST+C,-X+ST-20,99)),w
def p(DS=250): return D(U(rr(0,-X,W2,X,(60,R,R,0),KK),rr(0,-X/2,ST,X/2+DS,(0,0,60,60))),slitv(ST,-X+ST-15,-ST+15)),W2
def g(DS=250):
    b=U(rr(0,-X,W2,X,(R,60,0,R),KK),rr(0,-X/2,W2,X/2+DS,(0,0,R,60),KK) if 0 else rr(W2-ST,-X/2,ST,X/2+DS-60,0))
    hook=rr(30,40+0,W2-30,DS-40+0,(60,0,200,60),KK)
    b=U(b,hook); return D(b,slitv(ST,-X+ST-15,-ST+15),rr(-60,0,60+W2-ST,40+38,(0,0,38,0)) ),W2
def e():
    a=ST-34; y1=-X+a+8; y2=y1+C+92
    return D(bowl(),slith(ST-18,W2-ST+18,y1),slith(ST-18,W2+99,y2),rect(W2-60,y2,99,C)),W2
def a():
    q=e()[0]; q=T(q,W2,-X,1,1,180); return U(q,rr(W2-ST,-X/2,ST,X/2,(0,0,60,0))),W2
SP=26
def wordmark(gap=SP,up=0,letters=None):
    L=letters or [('g',g),('l',l),('e',e),('a',a),('m',m),('u',u),('p',p)]
    x=0; o=[]
    for c,f in L:
        q,w=f(); o.append([c,q,x,-up if c in 'up' else 0]); x+=w+gap
    return o
def flat(o): return U(*[T(q,x,y) for _,q,x,y in o])
