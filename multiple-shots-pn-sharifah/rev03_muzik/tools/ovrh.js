const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});await p.goto('file://'+__dirname+'/hook3.html');
await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));await document.fonts.ready});
const st=await p.evaluate(()=>[...document.fonts].map(f=>f.status));if(st.some(s=>s!='loaded')){console.error('font');process.exit(2)}
await p.evaluate(()=>fit());
for(let k=0;k<120;k++){await p.evaluate(t=>render(t),k/30);await p.screenshot({path:`${out}/o_${String(k).padStart(3,'0')}.png`,omitBackground:true});}
await p.evaluate(()=>render(2.0));console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.lt')].map(e=>{const r=e.getBoundingClientRect();return [e.id,getComputedStyle(e).fontSize,Math.round(r.left),Math.round(r.right),Math.round(r.top),Math.round(r.bottom)]}))));await b.close()})();
