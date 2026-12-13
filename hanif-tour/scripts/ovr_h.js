const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{const plan=JSON.parse(fs.readFileSync(__dirname+'/'+(process.env.PLAN||'plan_h.json'))); const [,,outDir,n0,n1,...ts]=process.argv;
const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.addInitScript(g=>{window.GFX=g}, plan.graphics); await pg.goto('file://'+__dirname+'/overlay_h.html');
await pg.evaluate(async()=>{for(const s of ['600 40px Poppins','700 40px Poppins','800 40px Poppins','700 40px Montserrat','800 40px Montserrat','900 40px Montserrat']) await document.fonts.load(s); await document.fonts.ready; const im=document.getElementById('v3dI'); if(im) await im.decode(); fitHook();});
if(+n0===0) console.log(await pg.evaluate(()=>['600 40px Poppins','700 40px Poppins','800 40px Poppins','800 40px Montserrat'].map(s=>s+':'+document.fonts.check(s)).join(' ')));
const list=ts.length? ts.map(Number): Array.from({length:+n1-+n0},(_,i)=>+n0+i); const vis=[];
for(const n of list){ if(await pg.evaluate(t=>render(t),n/plan.fps)){await pg.screenshot({path:`${outDir}/o_${String(n).padStart(5,'0')}.png`,omitBackground:true}); vis.push(n);} }
fs.writeFileSync(`${outDir}/vis_${n0}.json`,JSON.stringify(vis)); await b.close();})();
