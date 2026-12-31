// parallel PNG export: node png.mjs jobs.json
import {fork} from 'child_process'; import fs from 'fs'; import os from 'os'; import {createRequire} from 'module'; import {fileURLToPath} from 'url';
const [f,i,n]=process.argv.slice(2); const J=JSON.parse(fs.readFileSync(f));
if(i===undefined){ const N=Math.min(4,os.cpus().length); await Promise.all([...Array(N).keys()].map(k=>new Promise((r,x)=>fork(fileURLToPath(import.meta.url),[f,k,N]).on('exit',c=>c?x(c):r())))); }
else { const {Resvg}=createRequire(process.env.S+'/npm/x.js')('@resvg/resvg-js'); J.filter((_,k)=>k%n==i).forEach(([w,a,b])=>fs.writeFileSync(b,new Resvg(fs.readFileSync(a,'utf8'),{fitTo:{mode:'width',value:w}}).render().asPng())); }
