const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const plan=JSON.parse(fs.readFileSync(__dirname+'/plan_m.json'));
  const [,,outDir,n0,n1]=process.argv;
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  await pg.addInitScript(g=>{window.GFX=g}, plan.graphics);
  await pg.goto('file://'+__dirname+'/overlay.html'); await pg.evaluate(()=>document.fonts.ready); await pg.evaluate(()=>window.fitHook&&fitHook()); await pg.waitForTimeout(300);
  const vis=[];
  for(let n=+n0;n<+n1;n++){ const v=await pg.evaluate(t=>window.render(t),n/25);
    if(v){ await pg.screenshot({path:`${outDir}/o_${String(n).padStart(5,'0')}.png`,omitBackground:true}); vis.push(n);} }
  fs.writeFileSync(`${outDir}/vis_${n0}.json`,JSON.stringify(vis)); await b.close();
})();
