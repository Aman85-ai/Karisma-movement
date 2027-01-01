// node cover/buat.cjs -> hasil/cover-tiktok.png (latar diambil terus daripada atlas video)
const {chromium}=require('playwright'),p=require('path'),R=p.join(__dirname,'..');
(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});
await g.goto('file://'+R+'/index.html');await g.waitForTimeout(400);
await g.evaluate(()=>{window.__timelines.main.seek(3.4,false);document.querySelectorAll('.clip').forEach(e=>e.style.visibility='hidden');
// turunkan peta ke ruang tengah cover
document.getElementById('peta').style.transform=document.getElementById('pins').style.transform='translateY(190px) scale(1.06)'});
await g.screenshot({path:__dirname+'/latar.png'});await g.goto('file://'+__dirname+'/index.html');await g.evaluate(()=>document.fonts.ready);await g.waitForTimeout(200);
await g.screenshot({path:R+'/hasil/cover-tiktok.png'});await b.close()})();
