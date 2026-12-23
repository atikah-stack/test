// usage: node bp_render.js OPT outdir [frames...]   (no frames = all 181)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [opt,out,...fr]=process.argv.slice(2), D=__dirname, A=process.env.ANIM, IC=process.env.ICONS;
const icon=n=>fs.readFileSync(`${IC}/${n}.svg`,'utf8').replace(/<svg[^>]*>/,'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">').replace(/<!--[^>]*-->/g,'');
let h=fs.readFileSync(D+'/bp.html','utf8').replace('ICON_BED',icon('bed-double')).replace('ICON_BATH',icon('bath'))
 .replace('<script>',`<script>const PLAN=${fs.readFileSync(A+'/plan.json')};const TRACK=${fs.readFileSync(A+'/track.json')};const LABFS=42;${fs.readFileSync(D+'/bp_opts.js')}`);
fs.writeFileSync(D+'/_bp.html',h);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+D+'/_bp.html'); await p.evaluate(async()=>{for(const f of ['600 40px Poppins','700 40px Poppins','800 40px Montserrat'])await document.fonts.load(f);await document.fonts.ready});
 const list=fr.length?fr.map(Number):[...Array(181).keys()]; fs.mkdirSync(out,{recursive:true});
 for(const k of list){await p.evaluate(([k,o])=>renderFrame(k,o),[k,opt]); await p.screenshot({path:`${out}/o_${String(k).padStart(3,'0')}.png`,omitBackground:true});}
 await b.close(); console.log(opt,list.length)})();
