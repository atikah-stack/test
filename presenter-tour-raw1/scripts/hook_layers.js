// Fit & render hook lines as transparent 1080x1920 PNG layers. node hook_layers.js outdir TOP MAXW GAP
const {chromium}=require('playwright'),fs=require('fs');
const [out,TOP,MAXW,LH]=[process.argv[2],+process.argv[3],+process.argv[4],+process.argv[5]];
const sh='0 2px 2px rgba(0,0,0,.55),0 0 8px rgba(0,0,0,.42),0 0 26px rgba(0,0,0,.34),0 8px 44px rgba(0,0,0,.26)';
const page=(fs1,which)=>`<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:M;font-weight:100 900;src:url(assets/fonts/Montserrat-VF.ttf)}
html,body{margin:0;width:1080px;height:1920px;background:transparent}
div{position:absolute;left:0;width:1080px;text-align:center;font-family:M;font-weight:900;white-space:nowrap;line-height:1;letter-spacing:-0.005em;text-shadow:${sh}}
#a{top:${TOP}px;font-size:${fs1}px;color:#fff;${which=='b'?'visibility:hidden':''}}
#b{top:${TOP+Math.round(fs1*LH)}px;font-size:${Math.round(fs1*1.15)}px;color:#FFC83D;text-shadow:0 0 3px rgba(0,0,0,.45),${sh};${which=='a'?'visibility:hidden':''}}
span{display:inline-block}</style></head><body><div id="a"><span>RUMAH ENGLISH STYLE</span></div><div id="b"><span>DI PASIR PUTEH?!</span></div></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});fs.mkdirSync(out,{recursive:true});
 let fs1=40,best=null;
 for(;fs1<=110;fs1++){fs.writeFileSync(__dirname+'/_hook.html',page(fs1,'all'));await p.goto('file://'+__dirname+'/_hook.html');await p.evaluate(async()=>{await document.fonts.load('900 60px M');await document.fonts.ready});
  const r=await p.evaluate(()=>[...document.querySelectorAll('span')].map(s=>{const q=s.getBoundingClientRect();return [q.left,q.right,q.top,q.bottom]}));
  if(r.some(q=>q[1]-q[0]>MAXW))break; best={fs1,fs2:Math.round(fs1*1.15),boxes:r};}
 fs1=best.fs1;
 for(const w of ['all','a','b']){fs.writeFileSync(__dirname+'/_hook.html',page(fs1,w));await p.goto('file://'+__dirname+'/_hook.html');await p.evaluate(async()=>{await document.fonts.load('900 60px M');await document.fonts.ready});
  await p.screenshot({path:`${out}/hook_${w}.png`,omitBackground:true});}
 // ink bounds (glyph) for QC
 best.ink=await p.evaluate(()=>{const c=document.createElement('canvas');return null});
 fs.writeFileSync(out+'/hook_fit.json',JSON.stringify(best));console.log(JSON.stringify(best));await b.close()})();
