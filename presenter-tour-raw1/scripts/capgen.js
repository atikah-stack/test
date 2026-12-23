// Render caption PNGs (transparent 1080x1920). Bottom of block anchored at y=1452. Poppins Bold 46px, white, [keywords] #FFC83D.
const {chromium}=require('playwright'),fs=require('fs');
const [capf,out]=process.argv.slice(2); const caps=JSON.parse(fs.readFileSync(capf)); fs.mkdirSync(out,{recursive:true});
const css=`@font-face{font-family:P;font-weight:700;src:url(assets/fonts/Poppins-Bold.ttf)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
.c{position:absolute;left:90px;width:900px;bottom:${1920-1452}px;text-align:center;font-family:P;font-weight:700;font-size:46px;line-height:1.24;color:#fff;text-wrap:balance;
text-shadow:0 2px 4px rgba(0,0,0,.6),0 0 14px rgba(0,0,0,.42),0 8px 34px rgba(0,0,0,.3)}
.y{color:#FFC83D}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});const meta=[];
for(let i=0;i<caps.length;i++){const t=caps[i][2].replace(/\[([^\]]+)\]/g,'<span class="y">$1</span>');
 fs.writeFileSync(__dirname+'/_cap.html',`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="c">${t}</div></body></html>`);
 await p.goto('file://'+__dirname+'/_cap.html');await p.evaluate(async()=>{await document.fonts.load('700 46px P');await document.fonts.ready});
 const r=await p.evaluate(()=>{const e=document.querySelector('.c');const q=e.getBoundingClientRect();return {top:q.top,bottom:q.bottom,lines:Math.round(q.height/(46*1.24))}});
 meta.push(r); await p.screenshot({path:`${out}/cap_${String(i).padStart(2,'0')}.png`,omitBackground:true});}
fs.writeFileSync(out+'/meta.json',JSON.stringify(meta));console.log(meta.map(m=>m.lines).join(','));await b.close()})();
