// usage: node resvg.mjs width in.svg out.png [in out ...] ; deterministic rasteriser used for logo PNG export
import {createRequire} from 'module'; import fs from 'fs'; const r=createRequire((process.env.S||'.')+'/npm/x.js'); const {Resvg}=r('@resvg/resvg-js');
const a=process.argv.slice(2); for(let i=0;i<a.length;i+=3) fs.writeFileSync(a[i+2],new Resvg(fs.readFileSync(a[i+1],'utf8'),{fitTo:{mode:'width',value:+a[i]},font:{loadSystemFonts:true}}).render().asPng());
