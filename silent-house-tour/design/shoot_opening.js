// Tangkap design/opening.html. Guna: node design/shoot_opening.js jobs.json   jobs: [{out, t, bg?, clip?, q?}]  (OPENING=fail.html pilihan)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const base = 'file://' + path.resolve(__dirname, process.env.OPENING || 'opening.html');
  for (const j of jobs) {
    const qs = new URLSearchParams(Object.assign({ t: String(j.t) }, j.q || {})); if (j.bg) qs.set('bg', 'file://' + path.resolve(j.bg));
    await page.goto(base + '?' + qs.toString());
    await page.evaluate(() => document.fonts.ready);
    if (j.bg) await page.waitForFunction(() => document.getElementById('bg').complete);
    await page.screenshot({ path: j.out, omitBackground: !j.bg, clip: j.clip });
  }
  await browser.close();
})();
