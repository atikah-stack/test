const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});await p.goto('file://'+__dirname+'/ov3.html');
await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));await document.fonts.ready});
const st=await p.evaluate(()=>[...document.fonts].map(f=>f.family+f.weight+f.status));if(st.some(s=>!s.endsWith('loaded'))){console.error('font',st);process.exit(2)}
let n=0;for(let k=120;k<1200;k++){const t=(k+0.5)/30;const vis=await p.evaluate(t=>render(t),t);if(!vis)continue;
 await p.screenshot({path:`${out}/o_${String(k).padStart(4,'0')}.png`,omitBackground:true});n++}
const L={};for(const t of [5.6,6.6,9.0,14.0,29.9,32.6,35.6])L[t]=await p.evaluate(t=>boxes(t),t);console.log(n,JSON.stringify(L));await b.close()})();
