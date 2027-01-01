// node cover/buat.cjs : hasilkan hasil/cover-tiktok.png (1080x1920)
const { chromium } = require('playwright'), p = require('path');
(async () => { const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await g.goto('file://' + p.join(__dirname, 'index.html')); await g.evaluate(() => document.fonts.ready); await g.waitForTimeout(300);
  await g.screenshot({ path: p.join(__dirname, '../hasil/cover-tiktok.png') }); await b.close(); })();
