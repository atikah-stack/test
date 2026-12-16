// Tangkap design/f1b_overlay.html -> PNG lutsinar. Guna: node design/shoot.js jobs.json   jobs: [{out, q:{mode,t,...}}]
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch(); const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const base = 'file://' + path.resolve(__dirname, process.env.PAGE || 'f1b_overlay.html');
  for (const j of jobs) {
    await page.goto(base + '?' + new URLSearchParams(j.q).toString()); await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: j.out, omitBackground: true });
  }
  await browser.close();
})();
