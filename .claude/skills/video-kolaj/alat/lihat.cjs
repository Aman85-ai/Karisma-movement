// Ambil bingkai terus dari index.html. Guna: node alat/lihat.cjs <folder keluar> <saat,saat,...>
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [o,s]=process.argv.slice(2);fs.mkdirSync(o,{recursive:true});const b=await chromium.launch();
const g=fs.readFileSync(require('child_process').execSync('npm root -g').toString().trim()+'/hyperframes/dist/vendor/npm/gsap@3.15.0/dist/gsap.min.js','utf8');
const p=await b.newPage({viewport:{width:1080,height:1920}});await p.route('**/gsap.min.js',r=>r.fulfill({contentType:'text/javascript',body:g}));
await p.goto('file://'+path.resolve('video/index.html'));await p.evaluate(()=>document.fonts.ready);
for(const t of s.split(',')){await p.evaluate(t=>{window.__timelines.utama.time(t);document.querySelectorAll('.clip').forEach(e=>{const a=+e.dataset.start,d=+e.dataset.duration;e.style.visibility=t>=a&&t<a+d?'visible':'hidden'})},+t);
await p.screenshot({path:`${o}/${(+t).toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:85})}await b.close()})()
