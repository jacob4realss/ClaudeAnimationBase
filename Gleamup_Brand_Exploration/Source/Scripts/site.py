"""index.html: offline, no dependencies. Logos are the delivered SVGs, inlined for switching."""
import json,base64,io; from comp import *; from content import *
from fontTools import subset
f=TTFont(f'{FONTS}/InterTight.ttf'); o=subset.Options(); o.flavor='woff2'; o.layout_features=['kern','liga','tnum']; s=subset.Subsetter(o); s.populate(unicodes=list(range(32,127))+[0x2019,0x2190,0x2192]); s.subset(f); f.flavor='woff2'; b=io.BytesIO(); f.save(b); FONT=base64.b64encode(b.getvalue()).decode()
D={}
for k in DIRS:
    n=N[k]; art={}
    for v in n['variants']:
        art[v]={cw:'<svg viewBox="0 0 %g %g" aria-hidden="true">%s</svg>'%(raw(k,v,cw)[1],raw(k,v,cw)[2],raw(k,v,cw)[0]) for cw in('color','reversed','black','white')}
        if v!='small': art[v]['pdf']=1
    D[k]=dict(no=DIRS[k][:2],name=NAMES[k],dir=DIRS[k],slug=SL[k],line=n['line'],idea=n['idea'],type=n['type'],use=n['use'],colors=n['colors'],apps=n['apps'],art=art,ground=GROUND[k][k in('authority','after')],dark=k in('authority','after'))
J=json.dumps(D,separators=(',',':')).replace('</','<\\/')
LJ=json.dumps(LAB)
html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Gleamup, four brand identity directions</title><style>
@font-face{font-family:IT;src:url(data:font/woff2;base64,%s) format("woff2");font-weight:100 900}
*{box-sizing:border-box;margin:0}html{color-scheme:light}body{font:400 16px/1.5 IT,system-ui,sans-serif;color:#151716;background:#fff}
button,select,input{font:inherit;color:inherit}button{background:none;border:0;cursor:pointer}a{color:inherit}
:focus-visible{outline:2px solid currentColor;outline-offset:3px}
.bar{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid #dededa;display:flex;flex-wrap:wrap;gap:4px 32px;align-items:center;justify-content:space-between;padding:8px 24px}
nav{display:flex;flex-wrap:wrap}nav button,.seg button{padding:10px 12px;min-height:44px;color:#63635f}nav button[aria-pressed=true],.seg button[aria-pressed=true]{color:#151716;font-weight:600;box-shadow:inset 0 -2px #151716}nav button:hover,.seg button:hover{color:#151716}
.ctl{display:flex;flex-wrap:wrap;gap:0 24px;align-items:center}.seg{display:flex}.ctl label{display:flex;gap:10px;align-items:center;color:#63635f;min-height:44px}input[type=range]{width:130px;accent-color:#151716}
.grid{display:grid;grid-template-columns:1fr 1fr}.cell{position:relative;display:grid;place-items:center;width:100%%;min-height:calc((100vh - 62px)/2);padding:72px 24px;color:inherit}.cell .cap{position:absolute;left:24px;top:20px}.cell .w{display:block}
svg{display:block;width:100%%;height:auto}.stage{position:relative;min-height:calc(100vh - 62px);display:grid;place-items:center;padding:72px 24px}.stage .cap{position:absolute;left:24px;top:20px}
.body{max-width:1240px;margin:0 auto;padding:96px 24px}.two{display:grid;grid-template-columns:5fr 6fr;gap:64px}h1{font-size:clamp(34px,4.4vw,56px);font-weight:500;line-height:1.08;letter-spacing:-.025em;text-wrap:balance}h2{font-size:24px;font-weight:560;letter-spacing:-.01em;margin:96px 0 24px}p{max-width:62ch}.big{font-size:20px}
.vars{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:40px 24px}.v .box{height:210px;display:grid;place-items:center;transition:none}.v .box svg{max-height:130px;max-width:210px}.v .n{padding-top:12px;font-weight:560}.v .l{display:flex;flex-wrap:wrap;gap:0 16px;font-size:15px}.v .l a{padding:6px 0}
.sw{display:grid;grid-template-columns:5fr 3fr 2fr}.sw button{height:190px;padding:20px;text-align:left;display:flex;flex-direction:column;border-block:1px solid #e4e4e0}.apps img{display:block;width:100%%;height:auto}.apps figure{margin:0 0 40px}.apps figcaption{padding-top:10px;color:#63635f;font-size:15px}
.cmp{display:grid;grid-template-columns:1fr 1fr}select{padding:8px 32px 8px 0;border:0;border-bottom:1px solid currentColor;background:transparent;min-height:44px}select option{color:#151716}
@media(max-width:760px){.grid,.two{grid-template-columns:1fr}.two{gap:28px}.cell{min-height:44vh}.cmp{grid-template-columns:1fr}.bar{padding:4px 12px;position:static}.stage{min-height:66vh}.body{padding:56px 20px}.sw{grid-template-columns:1fr}.sw button{height:110px}h2{margin-top:64px}}
</style></head><body><header class="bar"><nav aria-label="Concepts" id="nav"></nav><div class="ctl"><div class="seg" id="ground" role="group" aria-label="Background"></div><div class="seg" id="ink" role="group" aria-label="Colour"></div><label>Size <input id="size" type="range" min="8" max="100" value="70"><output id="px"></output></label></div></header><main id="m"></main>
<script>const D=%s,LAB=%s,K=Object.keys(D);const st={v:'all',ground:'brand',ink:'colour',size:70,a:'precision',b:'after'};const $=s=>document.querySelector(s);
const lum=h=>{const n=parseInt(h.slice(1),16);return(.299*(n>>16)+.587*(n>>8&255)+.114*(n&255))};
function look(k){const c=D[k],bg=st.ground=='brand'?c.ground:st.ground=='light'?'#FFFFFF':'#101110',dk=lum(bg)<125;return{bg,fg:dk?'#fff':'#151716',cw:st.ink=='mono'?(dk?'white':'black'):(dk?'reversed':'color')}}
const seg=(id,opts)=>$(id).innerHTML=opts.map(([v,t])=>`<button data-k="${id.slice(1)}" data-v="${v}" aria-pressed="${st[id.slice(1)]==v}">${t}</button>`).join('');
function mark(k,cw){return `<span class="w" role="img" aria-label="Gleamup logo, ${D[k].name}">${D[k].art.primary[cw]}</span>`}
function view(){const m=$('#m');
$('#nav').innerHTML=[['all','All four'],...K.map(k=>[k,D[k].no+' '+D[k].name]),['compare','Compare']].map(([v,t])=>`<button data-k="v" data-v="${v}" aria-pressed="${st.v==v}">${t}</button>`).join('');
seg('#ground',[['brand','Brand'],['light','Light'],['dark','Dark']]);seg('#ink',[['colour','Colour'],['mono','Mono']]);
if(st.v=='all')m.innerHTML='<div class="grid">'+K.map(k=>{const l=look(k);return`<button class="cell" data-k="v" data-v="${k}" style="background:${l.bg};color:${l.fg}" aria-label="Open ${D[k].name}"><span class="cap">${D[k].no} &nbsp;${D[k].name}</span>${mark(k,l.cw)}</button>`}).join('')+'</div>';
else if(st.v=='compare')m.innerHTML='<div class="cmp">'+['a','b'].map(s=>{const k=st[s],l=look(k);return`<div class="stage" style="background:${l.bg};color:${l.fg}"><select class="cap" data-s="${s}" aria-label="Concept ${s}">${K.map(q=>`<option value="${q}" ${q==k?'selected':''}>${D[q].no} ${D[q].name}</option>`).join('')}</select>${mark(k,l.cw)}</div>`}).join('')+'</div>';
else{const k=st.v,c=D[k],l=look(k),b=`${c.dir}/`,f=(v,w)=>`gleamup_${c.slug}_${v}_${w}`;
m.innerHTML=`<section class="stage" style="background:${l.bg};color:${l.fg}"><span class="cap">${c.no} &nbsp;${c.name}</span>${mark(k,l.cw)}</section><div class="body"><div class="two"><h1>${c.line}</h1><p class="big">${c.idea}</p></div>
<h2>Versions and downloads</h2><div class="vars">${Object.keys(c.art).map(v=>`<div class="v"><div class="box" style="background:${l.bg}">${c.art[v][l.cw]}</div><div class="n">${LAB[v]}</div><div class="l"><a download href="${b}SVG/${f(v,l.cw)}.svg">SVG</a>${[1024,4096].map(p=>`<a download href="${b}PNG/${f(v,l.cw)}_${p}.png">PNG ${p}</a>`).join('')}${v.includes('small')?'':`<a download href="${b}PDF/${f(v,l.cw=='white'?'reversed':l.cw)}.pdf">PDF</a>`}</div></div>`).join('')}</div>
<p style="margin-top:24px;color:#63635f">Downloads follow the background and colour set above.</p>
<h2>Colour</h2><div class="sw">${c.colors.map(([n,h])=>`<button data-copy="${h}" style="background:${h};color:${lum(h)<125?'#fff':'#151716'}"><b style="font-weight:560">${n}</b><span>${h}</span></button>`).join('')}</div><p style="margin-top:20px">${c.use} Click a colour to copy its value.</p>
<h2>Typography</h2><p>${c.type}</p>
<h2>In use</h2><div class="apps">${c.apps.map(([n,t])=>`<figure><img loading="lazy" src="${b}Mockups/gleamup_${c.slug}_${n}.svg" alt="${t}" width="1600" height="1000"><figcaption>${t}</figcaption></figure>`).join('')}</div>
<p><a href="${b}Guidelines/Gleamup_${c.dir.slice(3)}_Guidelines.pdf">Open the ${c.name} guidelines (PDF)</a></p></div>`}
sizes();const h='#'+st.v;if(location.hash!=h)history.replaceState(null,'',h)}
function sizes(){let t='';document.querySelectorAll('.w').forEach(w=>{const P=w.parentElement.clientWidth-48,p=Math.round(Math.max(48,P*st.size/100));w.style.width=p+'px';t=p+' px'});$('#px').textContent=t}
document.addEventListener('click',e=>{const c=e.target.closest('[data-copy]');if(c){const s=c.lastElementChild,h=c.dataset.copy;const ok=()=>{s.textContent='Copied';setTimeout(()=>s.textContent=h,1000)};navigator.clipboard?navigator.clipboard.writeText(h).then(ok,()=>{}):0;return}const b=e.target.closest('[data-k]');if(!b)return;const ch=b.dataset.k=='v';st[b.dataset.k]=b.dataset.v;view();if(ch)scrollTo(0,0)});
document.addEventListener('change',e=>{if(e.target.dataset.s){st[e.target.dataset.s]=e.target.value;view()}});$('#size').addEventListener('input',e=>{st.size=+e.target.value;sizes()});addEventListener('resize',sizes);
addEventListener('hashchange',()=>{const h=location.hash.slice(1);if(h!=st.v&&(D[h]||h=='all'||h=='compare')){st.v=h;view()}});
const h=location.hash.slice(1);if(D[h]||h=='compare')st.v=h;view();</script></body></html>'''%(FONT,J,LJ)
open(ROOT+'/index.html','w').write(html); print(len(html))
