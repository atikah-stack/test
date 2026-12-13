const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.addInitScript(()=>{window.GFX=[{kind:'hook',out:[0,4]}]}); await pg.goto('file://'+__dirname+'/overlay_h.html');
const r=await pg.evaluate(async()=>{for(const s of ['850 40px Montserrat','900 40px Montserrat']) await document.fonts.load(s); await document.fonts.ready; fitHook(); render(2.0);
 return ['h1','h2'].map(id=>{const e=document.getElementById(id),rg=document.createRange();rg.selectNodeContents(e);const q=rg.getBoundingClientRect();return [id,e.style.fontSize,Math.round(q.left),Math.round(q.right),Math.round(q.top),Math.round(q.bottom)]})});
console.log(JSON.stringify(r)); await pg.screenshot({path:process.argv[2]||'cov/hook.png',omitBackground:true}); await b.close();})();
