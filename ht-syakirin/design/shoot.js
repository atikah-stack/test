// node design/shoot.js jobs.json -> setiap job {id, name, params} -> work/gfx/<name>.png (DPR 2) + ink.json
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2])); fs.mkdirSync('work/gfx', { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2400, height: 1000 }, deviceScaleFactor: 2 }); const out = {};
  for (const j of jobs) {
    const qs = new URLSearchParams({ id: j.id, ...(j.params || {}) }).toString();
    await p.goto('file://' + path.resolve(__dirname, 'gfx.html') + '?' + qs); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => { const e = document.getElementById('s').firstElementChild.getBoundingClientRect(); return { x: e.x, y: e.y, w: e.width, h: e.height }; });
    const m = 40; await p.screenshot({ path: `work/gfx/${j.name}.png`, omitBackground: true, clip: { x: r.x - m, y: r.y - m, width: r.w + 2 * m, height: r.h + 2 * m } }); out[j.name] = r;
  }
  fs.writeFileSync('work/gfx/boxes.json', JSON.stringify(out)); await b.close();
})();
