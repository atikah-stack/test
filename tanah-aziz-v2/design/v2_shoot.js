// Tangkap sprite V2 -> PNG lutsinar (DPR 2). Guna: node design/v2_shoot.js jobs.json   jobs: [{out, q:{id|sub}}]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2400, height: 1400 }, deviceScaleFactor: 2 });
  const base = 'file://' + path.resolve(__dirname, 'v2_sprites.html');
  for (const j of jobs) {
    await p.goto(base + '?' + new URLSearchParams(j.q).toString()); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => { const e = document.getElementById('s').getBoundingClientRect(); return { x: e.x, y: e.y, w: e.width, h: e.height }; });
    const m = 36; await p.screenshot({ path: j.out, omitBackground: true, clip: { x: r.x - m, y: r.y - m, width: r.w + 2 * m, height: r.h + 2 * m } });
  }
  await b.close();
})();
