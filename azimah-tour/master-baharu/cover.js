// separate cover: standard hook graphic (same font/size/colours/shadow), positioned so it sits inside the 1:1, 4:5, 3:4 and 9:16 safe areas
const { chromium } = require('playwright');
(async()=>{const [,,top,out]=process.argv; const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.addInitScript(()=>{window.GFX=[{kind:'hook',out:[0,3]}]}); await pg.goto('file://'+__dirname+'/overlay3.html');
await pg.evaluate(async()=>{for(const s of ['700 40px Montserrat','800 40px Montserrat']) await document.fonts.load(s); await document.fonts.ready; fitHook();});
await pg.evaluate(t=>{render(1.6); document.getElementById('shade').style.opacity=0; document.getElementById('hook').style.top=t+'px';},top);
await pg.screenshot({path:out,omitBackground:true}); await b.close();})();
