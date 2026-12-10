// usage: node render.js events.json outdir duration [fps]
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{
  const [ev,out,dur,fps0]=process.argv.slice(2); const fps=+(fps0||30);
  fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  const url='file://'+path.resolve(__dirname,'ov.html')+'#'+encodeURIComponent(fs.readFileSync(ev,'utf8'));
  await p.goto(url); await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load())); await document.fonts.ready;});
  const fc=await p.evaluate(()=>['500 40px PoppinsX','600 40px PoppinsX','700 40px PoppinsX','800 40px MontX','700 40px MontX'].map(f=>f+':'+document.fonts.check(f)));
  const loaded=await p.evaluate(()=>[...document.fonts].map(f=>f.family+' '+f.weight+' '+f.status));
  console.log('fonts',JSON.stringify(loaded));
  if(loaded.some(s=>!s.endsWith(' loaded'))) {console.error('FONT NOT LOADED');process.exit(2)}
  await p.evaluate(()=>fitHooks());
  const n=Math.round(+dur*fps); const idx={};
  for(let k=0;k<n;k++){
    const bb=await p.evaluate(t=>render(t),k/fps);
    if(!bb||bb[2]<=0||bb[3]<=0) continue;
    const f=`f_${String(k).padStart(5,'0')}.png`;
    await p.screenshot({path:path.join(out,f),omitBackground:true,clip:{x:bb[0],y:bb[1],width:bb[2],height:bb[3]}});
    idx[k]=[f,bb[0],bb[1]];
  }
  fs.writeFileSync(path.join(out,'index.json'),JSON.stringify(idx));
  console.log('frames',Object.keys(idx).length,'/',n); await b.close();
})();
