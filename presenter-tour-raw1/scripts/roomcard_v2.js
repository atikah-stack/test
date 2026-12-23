// Render room overlay layers (name / dims) as transparent 1080x1920 PNGs. usage: node roomcard.js sched.json outdir TOPY
const {chromium}=require('playwright'),fs=require('fs');
const [schedf,out,topy]=process.argv.slice(2); const sched=JSON.parse(fs.readFileSync(schedf)).sched; const D=__dirname;
const css=`@font-face{font-family:Montserrat;font-weight:100 900;src:url(assets/fonts/Montserrat-VF.ttf)}
@font-face{font-family:Poppins;font-weight:600;src:url(assets/fonts/Poppins-SemiBold.ttf)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
.n,.d{position:absolute;left:0;width:1080px;text-align:center;white-space:nowrap}
.n{font-family:Poppins;font-weight:600;font-size:69px;line-height:1;letter-spacing:.02em;color:#fff;text-shadow:0 2.3px 4.6px rgba(0,0,0,.6),0 0 18.4px rgba(0,0,0,.42),0 9.2px 46px rgba(0,0,0,.32)}
.d{font-family:Montserrat;font-weight:800;font-size:55.2px;line-height:1;letter-spacing:.05em;color:#FFC83D;text-shadow:0 2.3px 4.6px rgba(0,0,0,.65),0 0 16.1px rgba(0,0,0,.45),0 9.2px 39.1px rgba(0,0,0,.3)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});fs.mkdirSync(out,{recursive:true});
 for(const r of sched){for(const layer of ['n','d']){
  const y=layer=='n'?+topy:+topy+92; const txt=layer=='n'?r.name:r.dim;
  fs.writeFileSync(D+'/_card.html',`<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="${layer}" style="top:${y}px">${txt}</div></body></html>`);
  await p.goto('file://'+D+'/_card.html'); await p.evaluate(async()=>{await document.fonts.load('600 69px Poppins');await document.fonts.load('800 55.2px Montserrat');await document.fonts.ready});
  await p.screenshot({path:`${out}/r${String(r.no).padStart(2,'0')}_${layer}.png`,omitBackground:true});}}
 await b.close();console.log('cards',sched.length)})();
