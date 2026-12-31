"""Writes delivery SVGs, avatars, vector PDFs and layered editable sources, plus a job list for the PNG rasteriser."""
import os,sys,json,cairosvg; from system import *
ROOT=os.environ['P']; TMP=os.environ['S']+'/x'; C=build(); jobs=[]; meta={}
def fmt(v): return ('%.2f'%v).rstrip('0').rstrip('.')
def compose(k,L,cw,title):
    b=bnd(L); w,h=b[2]-b[0],b[3]-b[1]; ps=''
    for role in ('ink','accent'):
        q=[p for _,p,r in L if r==role]
        if q: ps+=(f'<path fill="{PAL[k][cw][role=="accent"]}" d="{d(T(U(*q),-b[0],-b[1]))}"/>')
    if PAL[k][cw][0]==PAL[k][cw][1]: ps=f'<path fill="{PAL[k][cw][0]}" d="{d(T(U(*[p for _,p,_ in L]),-b[0],-b[1]))}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(w)} {fmt(h)}" role="img"><title>{title}</title>{ps}</svg>',w,h
AV={'precision':[('sage','#A8B9A3','#151716'),('ink','#151716','#F6F5F0')],'fresh':[('pink','#FFB9D5','#321633'),('tangerine','#FF642E','#321633')],'authority':[('petrol','#003F47',None),('citron','#D2EB54','#003F47')],'after':[('espresso','#281D19','#F3EEE5'),('ivory','#F3EEE5','#281D19')]}
def avatar(k,bg,fg):
    # (a full-bleed After Hours avatar was rejected: cropped to a circle it read as a clock face)
    L=C[k]['symbol']; b=bnd(L); s={'precision':520,'fresh':580,'authority':520,'after':440}[k]/(b[3]-b[1]); ox=500-(b[0]+b[2])/2*s; oy=500-(b[1]+b[3])/2*s
    if k=='precision': ox+=14
    return f'<rect width="1000" height="1000" fill="{bg}"/>'+''.join(f'<path fill="{fg or ("#D2EB54" if r=="accent" else "#FFFFFF")}" d="{d(T(p,ox,oy,s))}"/>' for _,p,r in L)
for k,V in C.items():
    base=f'{ROOT}/{DIRS[k]}'; slug=DIRS[k][3:].lower(); meta[k]={}
    for s in ('SVG','PNG','PDF','Mockups','Guidelines'): os.makedirs(f'{base}/{s}',exist_ok=True)
    for v,L in V.items():
        for cw in ('color','reversed','black','white'):
            svg,w,h=compose(k,L,cw,'Gleamup'); n=f'gleamup_{slug}_{v}_{cw}'; open(f'{base}/SVG/{n}.svg','w').write(svg); meta[k][v]=[round(w,1),round(h,1)]
            jobs+= [[W,f'{base}/SVG/{n}.svg',f'{base}/PNG/{n}_{W}.png'] for W in (512,1024,2048,4096)]
        if 'small' not in v:
            for cw in ('color','black','reversed'): cairosvg.svg2pdf(url=f'{base}/SVG/gleamup_{slug}_{v}_{cw}.svg',write_to=f'{base}/PDF/gleamup_{slug}_{v}_{cw}.pdf',output_width=w*.2,output_height=h*.2)
    for nm,bg,fg in AV[k]:
        n=f'gleamup_{slug}_avatar_{nm}'; open(f'{base}/SVG/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" role="img"><title>Gleamup</title>{avatar(k,bg,fg)}</svg>')
        jobs+= [[W,f'{base}/SVG/{n}.svg',f'{base}/PNG/{n}_{W}.png'] for W in (512,1024)]
    # layered, named, un-merged development file
    o=[];y=0
    for v,L in V.items():
        b=bnd(L); y+=-b[1]+200
        o.append(f'<g id="{v}" transform="translate(200 {fmt(y)})">'+''.join(f'<path id="{v}-{i}-{n}" fill="{PAL[k]["color"][r=="accent"]}" d="{d(p,3)}"/>' for i,(n,p,r) in enumerate(L))+
          f'<g id="{v}-guides" fill="none" stroke="#FF00AA" stroke-width="2" stroke-dasharray="12 8"><path d="M{fmt(b[0]-150)} 0H{fmt(b[2]+150)}"/><rect x="{fmt(b[0])}" y="{fmt(b[1])}" width="{fmt(b[2]-b[0])}" height="{fmt(b[3]-b[1])}"/></g></g>'); y+=b[3]
    W=max(bnd(L)[2] for L in V.values())+400
    open(f'{ROOT}/Source/Editable_Vectors/gleamup_{slug}_editable.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(y+200)}">'+''.join(o)+'</svg>')
json.dump(jobs,open(TMP+'/jobs.json','w')); json.dump(meta,open(TMP+'/meta.json','w')); print(len(jobs))
