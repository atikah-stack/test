// Tangkap setiap [data-k] dalam kumpulan sebagai PNG lutsinar (DPR 2) + kedudukan susun atur -> work/spr02a/<k>.png, layout.json
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  fs.mkdirSync('work/spr02a', { recursive: true }); const LAY = {};
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2200, height: 900 }, deviceScaleFactor: 2 });
  for (const g of ['op', 'ada', 'pl', 'en', 'br']) {
    await p.goto('file://' + path.resolve(__dirname, 'sprites_02a.html') + '?g=' + g); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    const ks = await p.evaluate(() => [...document.querySelectorAll('[data-k]')].map(e => e.dataset.k));
    for (const k of ks) {
      const r = await p.evaluate(k => { document.querySelectorAll('[data-k]').forEach(e => e.style.visibility = e.dataset.k === k ? 'visible' : 'hidden');
        const e = document.querySelector(`[data-k="${k}"]`).getBoundingClientRect(); return { x: e.x, y: e.y, w: e.width, h: e.height }; }, k);
      const m = 40; const clip = { x: r.x - m, y: r.y - m, width: r.w + 2 * m, height: r.h + 2 * m };
      await p.screenshot({ path: `work/spr02a/${k}.png`, omitBackground: true, clip }); LAY[k] = { g, x: clip.x, y: clip.y };
    }
  }
  fs.writeFileSync('work/spr02a/layout.json', JSON.stringify(LAY, null, 1)); await b.close();
})();
