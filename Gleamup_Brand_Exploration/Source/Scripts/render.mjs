// usage: node render.mjs <dpr> in.svg out.png [in out ...]  (parallel pages in one Chromium)
import {createRequire} from 'module'; const {chromium}=createRequire(import.meta.url)('playwright'); import path from 'path'; import fs from 'fs';
const [dpr,...a]=process.argv.slice(2); const b=await chromium.launch(); const jobs=[]; for(let i=0;i<a.length;i+=2) jobs.push([a[i],a[i+1]]);
await Promise.all([0,1,2,3].map(async()=>{ let j; while(j=jobs.shift()){ const [i,o]=j; const t=fs.readFileSync(i,'utf8'); let w,h;
 const c=await b.newContext({deviceScaleFactor:+dpr,viewport:{width:1600,height:1000}}); const p=await c.newPage();
 await p.goto('file://'+path.resolve(i)); const m=i.endsWith('.svg')&&t.match(/<svg[^>]*?width="([\d.]+)"[^>]*?height="([\d.]+)"/);
 if(m){await p.setViewportSize({width:Math.ceil(+m[1]),height:Math.ceil(+m[2])});} await p.screenshot({path:o,fullPage:!m,omitBackground:true}); await c.close(); }}));
await b.close();
