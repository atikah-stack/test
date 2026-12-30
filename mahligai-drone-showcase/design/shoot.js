// Tangkap sprite -> PNG lutsinar (DPR 2). Guna: node design/shoot.js id1 id2 ...  -> work/spr/<id>.png
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  fs.mkdirSync('work/spr', { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2000, height: 900 }, deviceScaleFactor: 2 });
  for (const id of process.argv.slice(2)) {
    await p.goto('file://' + path.resolve(__dirname, 'sprites.html') + '?id=' + id); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(() => { const e = document.getElementById('s').getBoundingClientRect(); return { x: e.x, y: e.y, w: e.width, h: e.height }; });
    const m = 40; await p.screenshot({ path: `work/spr/${id}.png`, omitBackground: true, clip: { x: r.x - m, y: r.y - m, width: r.w + 2 * m, height: r.h + 2 * m } });
  }
  await b.close();
})();
