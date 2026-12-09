const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const plan=JSON.parse(fs.readFileSync(__dirname+'/plan_new.json')); const need=JSON.parse(fs.readFileSync(__dirname+'/ovs/need.json'));
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  await pg.addInitScript(g=>{window.GFX=g}, plan.graphics);
  await pg.goto('file://'+__dirname+'/overlay.html'); await pg.evaluate(()=>document.fonts.ready); await pg.evaluate(()=>window.fitHook&&fitHook()); await pg.waitForTimeout(300);
  for(const n of need){ const v=await pg.evaluate(t=>window.render(t),n/25);
    if(v) await pg.screenshot({path:`${__dirname}/ovs/o_${String(n).padStart(5,'0')}.png`,omitBackground:true}); }
  await b.close();
})();
