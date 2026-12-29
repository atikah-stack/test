// usage: node shot.js jobs.json  -> each job {html, out}; prints bbox of .lt elements + font status
const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});const rep={};
for(const j of jobs){await p.goto('file://'+j.html);await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));await document.fonts.ready;});
 const fonts=await p.evaluate(()=>[...document.fonts].map(f=>f.family+' '+f.weight+' '+f.status));
 if(fonts.some(s=>!s.endsWith(' loaded'))){console.error('FONT',j.html,fonts);process.exit(2)}
 if(await p.evaluate(()=>typeof fit==='function')) await p.evaluate(()=>fit());
 rep[j.out]=await p.evaluate(()=>[...document.querySelectorAll('.lt')].map(e=>{const r=e.getBoundingClientRect();return {id:e.id||e.textContent.slice(0,24),x0:Math.round(r.left),x1:Math.round(r.right),y0:Math.round(r.top),y1:Math.round(r.bottom),fs:getComputedStyle(e).fontSize,sw:e.scrollWidth,cw:e.clientWidth}}));
 await p.screenshot({path:j.out,type:j.out.endsWith('.jpg')?'jpeg':'png',quality:j.out.endsWith('.jpg')?92:undefined});}
console.log(JSON.stringify(rep,null,1));await b.close();})();
