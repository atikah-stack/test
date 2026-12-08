const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const plan=JSON.parse(fs.readFileSync(__dirname+'/plan.json')); const shots=JSON.parse(fs.readFileSync(__dirname+'/shots.json'));
  const [,,outDir,mode,...ts]=process.argv;
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  await pg.addInitScript(g=>{window.GFX=g}, plan.graphics);
  await pg.goto('file://'+__dirname+'/overlay.html'); await pg.evaluate(()=>document.fonts.ready); await pg.waitForTimeout(300);
  const list = mode==='shots' ? shots.map(s=>[s.i,s.out]) : ts.map((t,i)=>[i,Number(t)]);
  for(const [i,t] of list){ await pg.evaluate(t=>window.render(t),t); await pg.screenshot({path:`${outDir}/o_${String(i).padStart(2,'0')}.png`,omitBackground:true}); }
  await b.close();
})();
