const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const plan=JSON.parse(fs.readFileSync(__dirname+'/plan_m2.json'));
  const [,,outDir,n0,n1]=process.argv;
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  await pg.addInitScript(g=>{window.GFX=g}, plan.graphics);
  await pg.goto('file://'+__dirname+'/overlay2.html'); await pg.evaluate(async()=>{for(const s of ['600 40px Poppins','700 40px Poppins','800 40px Poppins','700 40px Montserrat','800 40px Montserrat']) await document.fonts.load(s); await document.fonts.ready;}); await pg.evaluate(()=>window.fitHook&&fitHook()); await pg.waitForTimeout(300); if(+n0===0){const f=await pg.evaluate(()=>['600 40px Poppins','700 40px Poppins','800 40px Poppins','800 40px Montserrat','700 40px Montserrat'].map(s=>s+': '+document.fonts.check(s)+' '+[...document.fonts].filter(x=>x.status==='loaded').length));console.log(f.join(' | '));}
  const vis=[];
  for(let n=+n0;n<+n1;n++){ const v=await pg.evaluate(t=>window.render(t),n/25);
    if(v){ await pg.screenshot({path:`${outDir}/o_${String(n).padStart(5,'0')}.png`,omitBackground:true}); vis.push(n);} }
  fs.writeFileSync(`${outDir}/vis_${n0}.json`,JSON.stringify(vis)); await b.close();
})();
