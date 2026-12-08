// alpha bounding box (incl. shadow) of every graphic at its fully-visible moment
const { chromium } = require('playwright'); const fs=require('fs'); const {PNG}=(()=>{try{return require('pngjs')}catch(e){return {}}})();
(async()=>{
  const plan=JSON.parse(fs.readFileSync(__dirname+'/plan.json'));
  const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
  await pg.addInitScript(g=>{window.GFX=g}, plan.graphics);
  await pg.goto('file://'+__dirname+'/overlay.html'); await pg.evaluate(()=>document.fonts.ready); await pg.evaluate(()=>window.fitHook&&fitHook()); await pg.waitForTimeout(300);
  const res=[];
  for(const [k,g] of plan.graphics.entries()){ const [a,bb]=g.out; const t=g.kind==='hook'?a+1.5:Math.min(a+1.0,(a+bb)/2);
    await pg.evaluate(t=>{window.render(t);document.getElementById('shade').style.opacity=0},t); await pg.screenshot({path:`${__dirname}/meas/m_${String(k).padStart(2,'0')}.png`,omitBackground:true});
    res.push([k,g.kind,g.t1||'hook',g.t2||'',t]); }
  fs.writeFileSync(__dirname+'/meas/list.json',JSON.stringify(res)); await b.close();
})();
