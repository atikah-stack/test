// Renders mockups: each spec {id, bg, html}; bg = absolute frame path or null (transparent layer). Fonts preloaded; {{icon:name}} -> Lucide SVG.
const { chromium } = require('playwright'); const fs=require('fs');
const specs=JSON.parse(fs.readFileSync(process.argv[2])); const outDir=process.argv[3]; const ICON=process.env.ICONS;
const icon=(n,c='#fff',w=1.75)=>fs.readFileSync(`${ICON}/${n}.svg`,'utf8').replace(/<svg[^>]*>/,`<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round">`).replace(/<!--[^>]*-->/g,'');
const css=`@font-face{font-family:Montserrat;font-weight:100 900;src:url(file://${__dirname}/assets/fonts/Montserrat-VF.ttf)}
@font-face{font-family:Poppins;font-weight:600;src:url(file://${__dirname}/assets/fonts/Poppins-SemiBold.ttf)}
@font-face{font-family:Poppins;font-weight:700;src:url(file://${__dirname}/assets/fonts/Poppins-Bold.ttf)}
@font-face{font-family:Poppins;font-weight:800;src:url(file://${__dirname}/assets/fonts/Poppins-ExtraBold.ttf)}
:root{--gold:#F2DB6F}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:transparent;color:#fff;font-family:Poppins,sans-serif}
.bg{position:absolute;inset:0;width:1080px;height:1920px}
.a{position:absolute} .c{left:0;width:1080px;text-align:center}
.sh{text-shadow:0 2px 4px rgba(0,0,0,.6),0 4px 18px rgba(0,0,0,.45)}
.y{color:var(--gold)} svg.ic{filter:drop-shadow(0 2px 4px rgba(0,0,0,.5))}`;
(async()=>{const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(const s of specs){
  const html=s.html.replace(/\{\{icon:([\w-]+)(?::([^:}]+))?(?::([\d.]+))?\}\}/g,(m,n,c,w)=>icon(n,c||'#fff',w||1.75));
  fs.writeFileSync(`${__dirname}/_m.html`,`<!doctype html><html><head><meta charset="utf-8"><style>${css}${s.css||''}</style></head><body>${s.bg?`<img class="bg" src="file://${s.bg}">`:''}${html}</body></html>`); await pg.goto(`file://${__dirname}/_m.html`);
  await pg.evaluate(async()=>{for(const f of ['600 40px Poppins','700 40px Poppins','800 40px Poppins','800 40px Montserrat','900 40px Montserrat','700 40px Montserrat']) await document.fonts.load(f); await document.fonts.ready; for(const i of document.images) await i.decode();});
  await pg.screenshot({path:`${outDir}/${s.id}.png`,omitBackground:!s.bg});
} await b.close(); console.log('rendered',specs.length);})();
