// Gambar Google Business 1200x900: tajuk hitam atas latar krim, gambar di bawah.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const a = {};
for (let i = 2; i < process.argv.length; i += 2) a[process.argv[i].replace(/^--/, '')] = process.argv[i + 1];
if (!a.gambar || !a.tajuk || !a.out) {
  console.error('Guna: --gambar FAIL --tajuk "..." [--bawah "..."] [--fokus 0-100] --out FAIL.jpg');
  process.exit(1);
}
const b64 = (f) => fs.readFileSync(f).toString('base64');
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const font = path.resolve(__dirname, '../../../../promo-video/fb-ringkas/assets/fonts/Anton-Regular.ttf');
const mime = /\.png$/i.test(a.gambar) ? 'image/png' : 'image/jpeg';
const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Anton;src:url(data:font/ttf;base64,${b64(font)})}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:900px;background:#ece5d8;color:#080808;font-family:Anton;text-transform:uppercase;overflow:hidden}
.t{height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.15}
.t span{white-space:nowrap}
.p{height:570px;border-top:14px solid #1a22c9;background:url(data:${mime};base64,${b64(a.gambar)}) 50% ${Number(a.fokus ?? 50)}%/cover}
</style><div class="t"><span data-max="112">${esc(a.tajuk)}</span>${a.bawah ? `<span data-max="82">${esc(a.bawah)}</span>` : ''}</div><div class="p"></div>`;
(async () => {
  const b = await chromium.launch();
  try {
    const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
    await p.setContent(html);
    await p.evaluate(async () => {
      await document.fonts.load('100px Anton');
      for (const e of document.querySelectorAll('.t span')) {
        let s = Number(e.dataset.max);
        do { e.style.fontSize = s + 'px'; s -= 2; } while (e.getBoundingClientRect().width > 1080 && s > 30);
      }
    });
    await p.screenshot({ path: a.out, type: 'jpeg', quality: 92 });
    console.log('Siap:', a.out);
  } finally { await b.close(); }
})();
