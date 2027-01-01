// node alat/lihat.cjs keluar.png 1,2,3 : lembaran bingkai pantas (tanpa render penuh)
const {chromium}=require('playwright'),p=require('path'),{execFileSync}=require('child_process');
(async()=>{const ts=process.argv[3].split(',').map(Number),b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});
g.on('pageerror',e=>console.log('RALAT',e.message));g.on('console',m=>m.type()==='error'&&console.log(m.text()));
await g.goto('file://'+p.join(__dirname,'../index.html'));await g.evaluate(()=>document.fonts.ready);await g.waitForTimeout(300);
const f=[];for(const t of ts){const ms=await g.evaluate(t=>{const a=performance.now(),tl=window.__timelines.main;tl.seek(t,false);document.querySelectorAll('.clip').forEach(e=>{const s=+e.dataset.start,d=+e.dataset.duration;e.style.visibility=t>=s&&t<s+d?'visible':'hidden'});return performance.now()-a},t);
const o=`/tmp/l${t}.jpg`;await g.screenshot({path:o,type:'jpeg',quality:88});f.push(o);process.stdout.write(t+':'+ms.toFixed(0)+'ms ')}
await b.close();const n=+(process.argv[4]||5);execFileSync('python3',['-c',`import cv2,sys,numpy as np
i=[cv2.resize(cv2.imread(x),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[3:]];n=int(sys.argv[2])
while len(i)%n:i.append(i[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(i[k:k+n]) for k in range(0,len(i),n)]))`,process.argv[2],String(n),...f]);console.log()})();
