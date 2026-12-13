const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const ev=JSON.parse(process.argv[2]);
await p.goto('file://'+path.resolve('/tmp/claude-0/s/472480194831/scratchpad/eng2/ov.html')+'#'+encodeURIComponent(JSON.stringify(ev)));
await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));await document.fonts.ready});
await p.evaluate(()=>fitHooks());
const r=await p.evaluate(()=>{let w={x0:1e9,x1:-1e9,y0:1e9,y1:-1e9,n:0};
  for(let k=0;k<=150;k++){const t=k/30;render(t);document.querySelectorAll('.hook3 .l>span').forEach(sp=>{if(+sp.style.opacity<0.02&&getComputedStyle(sp.closest('.hook3')).opacity<0.02)return;
    const R=sp.getBoundingClientRect();const bl=parseFloat((sp.style.filter.match(/blur\(([\d.]+)px/)||[0,0])[1])*2;
    if(+sp.style.opacity<0.02)return; w.x0=Math.min(w.x0,R.left-bl);w.x1=Math.max(w.x1,R.right+bl);w.y0=Math.min(w.y0,R.top-bl);w.y1=Math.max(w.y1,R.bottom+bl);w.n++})}
  return w});
console.log(JSON.stringify(r));await b.close()})();
