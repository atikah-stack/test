const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [,, out, fps, dur, ...only] = process.argv;
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + __dirname + '/overlay.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const blank = out + '/blank.png';
  await p.evaluate(() => window.render(-1));
  await p.screenshot({ path: blank, omitBackground: true });
  const times = only.length ? only.map(Number) : null;
  const n = times ? times.length : Math.round(Number(dur) * Number(fps));
  for (let i = 0; i < n; i++) {
    const t = times ? times[i] : i / Number(fps);
    const f = `${out}/f_${String(i).padStart(5, '0')}.png`;
    const vis = await p.evaluate(t => window.render(t), t);
    if (vis) await p.screenshot({ path: f, omitBackground: true });
    else fs.copyFileSync(blank, f);
    if (i % 300 === 0) console.log(i, '/', n);
  }
  await b.close();
})();
