from comp import *
def quad(mono):
    o=[];N=2048
    spec=[('precision',1500,'color'),('fresh',1450,'color'),('authority',1560,'reversed'),('after',1420,'reversed')]
    bg={'precision':'#F6F5F0','fresh':'#FFB9D5','authority':'#003F47','after':'#281D19'}
    fg={'precision':'#151716','fresh':'#321633','authority':'#FFFFFF','after':'#F3EEE5'}
    for i,(k,w,cw) in enumerate(spec):
        X,Y=i%2*N,i//2*N; c='#000000' if mono else fg[k]; cw='black' if mono else cw
        if not mono: o.append(f'<rect x="{X}" y="{Y}" width="{N}" height="{N}" fill="{bg[k]}"/>')
        o.append(tx(DIRS[k][:2],X+128,Y+160,34,c)+tx(NAMES[k],X+208,Y+160,34,c))
        # optical centre: on the letter body, not on the box that includes descenders
        h=size(k,'primary',w=w)[1]; o.append(logo(k,'primary',cw,X+N/2,Y+N/2-6,w=w,ax=.5,ay={'precision':.43,'fresh':.47,'authority':.5,'after':.52}[k]))
        if k!='precision' or 1: o.append(logo(k,'symbol',cw,X+N-128,Y+N-128,h=132,ax=1,ay=1))
    return svg(4096,4096,''.join(o),'#FFFFFF')
open(TMP+'/four.svg','w').write(quad(0)); open(TMP+'/mono.svg','w').write(quad(1))
