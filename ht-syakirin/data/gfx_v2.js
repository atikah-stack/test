const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const jobs = JSON.parse(fs.readFileSync(process.argv[2])); fs.mkdirSync('work/gfx2', { recursive: true });
 const f = n => 'file://' + path.resolve('assets/fonts/' + n + '-normal.woff2');
 const css = `@font-face{font-family:A;src:url(${f('anton-latin-400')})}@font-face{font-family:P;font-weight:700;src:url(${f('poppins-latin-700')})}@font-face{font-family:P;font-weight:600;src:url(${f('poppins-latin-600')})}
 body{margin:0;background:transparent}#e{position:absolute;left:60px;top:60px;white-space:nowrap;line-height:1.2}
 .h{font-family:A;text-shadow:0 2px 4px rgba(0,0,0,.45),0 6px 18px rgba(0,0,0,.32)}.l{text-shadow:0 1px 2px rgba(0,0,0,.75),0 2px 6px rgba(0,0,0,.6),0 0 22px rgba(0,0,0,.6)}`;
 fs.writeFileSync('work/gfx2/t.html', '<meta charset=utf-8><style>' + css + '</style><div id=e></div>');
 const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 700 }, deviceScaleFactor: 2 }); await p.goto('file://' + path.resolve('work/gfx2/t.html'));
 for (const j of jobs) { await p.evaluate(async h => { document.getElementById('e').innerHTML = h; await document.fonts.ready; }, j.html); await p.evaluate(() => document.fonts.ready);
  const r = await p.evaluate(() => { const q = document.getElementById('e').getBoundingClientRect(); return { x: q.x, y: q.y, width: q.width, height: q.height } });
  await p.screenshot({ path: `work/gfx2/${j.name}.png`, omitBackground: true, clip: { x: r.x - 40, y: r.y - 40, width: r.width + 80, height: r.height + 80 } }); }
 await b.close(); })();
