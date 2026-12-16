// Tangkap label.html (Playwright). Guna: node design/shoot.js jobs.json
// jobs: [{out, opt, bg, name, dim, t, dur, safe}]  ATAU {seq:{opt,name,dim,bgPattern,n,fps,dur,outPattern}}
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const base = 'file://' + path.resolve(__dirname, process.env.LABEL || 'label.html');
  for (const j of jobs) {
    const qs = new URLSearchParams({ opt: j.opt, bg: j.bg === 'none' ? 'none' : 'file://' + path.resolve(j.bg), name: j.name, dim: j.dim,
      t: String(j.t ?? 9), dur: String(j.dur ?? 99), safe: j.safe ? '1' : '0', mask: j.mask ? '1' : '0' });
    await page.goto(base + '?' + qs.toString());
    await page.evaluate(() => document.fonts.ready);
    if (j.bg !== 'none') await page.waitForFunction(() => document.getElementById('bg').complete);
    await page.screenshot({ path: j.out, type: j.out.endsWith('.jpg') ? 'jpeg' : 'png', omitBackground: j.bg === 'none', clip: j.clip, quality: j.out.endsWith('.jpg') ? 92 : undefined });
  }
  await browser.close();
})();
