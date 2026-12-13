const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.addInitScript(()=>{window.GFX=[{kind:'hook',out:[0,3.3]}]}); await pg.goto('file://'+__dirname+'/overlay_h.html');
await pg.evaluate(async()=>{for(const s of ['700 40px Montserrat','800 40px Montserrat']) await document.fonts.load(s); await document.fonts.ready; fitHook(); render(1.6);});
await pg.screenshot({path:process.argv[2],omitBackground:true}); await b.close();})();
