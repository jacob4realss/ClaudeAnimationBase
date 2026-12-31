from comp import *
o=[];G='#8a8a86';W=2560;y0=150
o.append(tx('Gleamup',80,76,24,wght=560)+tx('Small-size test. Every sample is rendered at the pixel width printed beneath it; view at 100%.',200,76,24,G))
for k in DIRS:
    o.append(f'<rect x="80" y="{y0}" width="{W-160}" height="1" fill="#d8d8d4"/>'+tx(DIRS[k][:2]+'  '+NAMES[k],80,y0+40,20))
    x=80; b=y0+110+128
    for n in (16,24,32,48,64,128):
        v='symbol_small' if n<=48 else 'symbol'; q=dict(h=n) if size(k,v,h=n)[0]<=n else dict(w=n)
        o.append(logo(k,v,'black',x,b,ay=1,**q)+tx(str(n),x,b+30,14,G)); x+=max(n,24)+26
    # avatars, circular crop
    x=80
    for i,nm in enumerate([f for f in ('sage','pink','petrol','espresso') if os.path.exists(f'{ROOT}/{DIRS[k]}/SVG/gleamup_{SL[k]}_avatar_{f}.svg')]):
        for n in (48,96,150):
            o.append(f'<clipPath id="c{k}{n}"><circle cx="{x+n/2}" cy="{b+90+n/2}" r="{n/2}"/></clipPath><g clip-path="url(#c{k}{n})">'+logo(k,'avatar',nm,x,b+90,w=n)+'</g>'+tx(str(n),x,b+90+n+26,14,G)); x+=n+26
    q=dict(h=512) if size(k,'symbol',h=512)[0]<=520 else dict(w=512)
    o.append(logo(k,'symbol','black',620,y0+60,**q)+tx('512',620,y0+600,14,G))
    x=1240
    for n in (80,120,180,300):
        v='small' if n<=180 else 'primary'; h=size(k,v,w=n)[1]; o.append(logo(k,v,'black',x,y0+60,w=n)+tx(str(n),x,y0+60+h+26,14,G)); x+=n+50
    # name bars: white on black / brand ground / 600
    o.append(logo(k,'primary','black',1240,y0+190,w=600)+tx('600',1240,y0+190+size(k,'primary',w=600)[1]+26,14,G))
    c=GROUND[k][1]; h=size(k,'small',w=120)[1]
    for i,(bg,cw,v) in enumerate([('#000000','white','small'),(GROUND[k][1],'reversed','small'),('#ffffff','black','small')]):
        o.append(f'<rect x="{1930+i*185}" y="{y0+200}" width="{170}" height="110" fill="{bg}"'+(' stroke="#ccc"' if i==2 else '')+'/>'+logo(k,v,cw,1930+i*185+85,y0+255,w=120,ax=.5,ay=.5))
    o.append(tx('120 on black, on brand ground, as 1-colour print',1930,y0+338,14,G))
    h=size(k,'primary',w=1200)[1]; o.append(logo(k,'primary','black',1240,y0+420,w=1200)+tx('1200',1240,y0+420+h+26,14,G)); y0+=int(max(660,385+h+80))
open(TMP+'/small.svg','w').write(svg(W,y0+40,''.join(o),'#ffffff')); print(W,y0+40)
