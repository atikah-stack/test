const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/es_title.html');await p.evaluate(async()=>{await document.fonts.load('600 80px Montserrat');await document.fonts.ready});
await p.screenshot({path:process.argv[2]+'/es_text.png',omitBackground:true});
await p.evaluate(()=>document.querySelector('.t').style.display='none');await p.screenshot({path:process.argv[2]+'/es_rule.png',omitBackground:true});await b.close()})();
