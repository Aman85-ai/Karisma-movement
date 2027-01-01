// Jalankan dari folder projek: node cover/buat.cjs
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'index.html')); await p.evaluate(() => document.fonts.ready);
  console.log(await p.evaluate(() => document.fonts.check('700 40px O'))); await p.screenshot({ path: path.join(__dirname, '../hasil/cover.png') }); await b.close(); })();
