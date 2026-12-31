// node cover.cjs -> renders/cover-tiktok.png (1080x1920)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/cover.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:__dirname+'/renders/cover-tiktok.png'});await b.close()})();
