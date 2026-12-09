const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:900}});
await p.goto('file:///home/user/test/azimah-tour/analisis_master_baharu.html');await p.waitForTimeout(800);
const w=await p.evaluate(()=>document.documentElement.scrollWidth); console.log('scrollWidth',w);
await p.screenshot({path:'t/rep1.png'}); await p.evaluate(()=>window.scrollTo(0,document.querySelectorAll('h2')[10].offsetTop)); await p.screenshot({path:'t/rep2.png'}); await b.close();})();
