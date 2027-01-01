// node alat/peta.cjs : data/countries-50m.json -> assets/js/peta.js (laluan SVG, unjuran Mercator, 1 rad = 1000 unit)
const fs=require('fs'),p=require('path'),A=p.join(__dirname,'..');
const T=require(A+'/data/js/topojson-client.min.js');
const w=JSON.parse(fs.readFileSync(A+'/data/countries-50m.json')),G=w.objects.countries.geometries;
const id=n=>G.find(g=>+g.id===n), R=Math.PI/180;
const P=([a,b])=>[a*R*1000,-Math.log(Math.tan(Math.PI/4+Math.max(-84,Math.min(84.5,b))*R/2))*1000];
// Crimea: sempadan diiktiraf PBB (sebahagian Ukraine)
const ru=id(643),ua=id(804);let pindah=0;
ru.arcs=ru.arcs.filter(poly=>{const r=T.feature(w,{type:'Polygon',arcs:poly}).geometry.coordinates[0];
  const x=r.map(c=>c[0]),y=r.map(c=>c[1]);if(Math.min(...x)>32&&Math.max(...x)<37&&Math.min(...y)>44&&Math.max(...y)<46.6){
    if(ua.type==='Polygon'){ua.type='MultiPolygon';ua.arcs=[ua.arcs]}ua.arcs.push(poly);pindah++;return false}return true});
const lurus=r=>{let g=0;return r.map((c,i)=>{if(i){const d=c[0]-r[i-1][0];if(d>180)g-=360;else if(d<-180)g+=360}return[c[0]+g,c[1]]})};
const dd=(r,tutup)=>{let s='',l='';for(const c of lurus(r)){const[x,y]=P(c);const q=x.toFixed(1)+' '+y.toFixed(1);if(q!==l)s+=(s?'L':'M')+q;l=q}return s+(tutup?'Z':'')};
const bb=r=>{const q=lurus(r).map(P),x=q.map(c=>c[0]),y=q.map(c=>c[1]);return[Math.min(...x),Math.min(...y),Math.max(...x),Math.max(...y)].map(v=>+v.toFixed(1))};
const poli=g=>g.type==='Polygon'?[g.coordinates]:g.coordinates;
const jadi=g=>poli(g).filter(q=>q[0].length>3).map(q=>({b:bb(q[0]),d:q.map(r=>dd(r,1)).join('')}));
const lain=G.filter(g=>+g.id!==10);               // tanpa Antartika
const darat=jadi(T.merge(w,lain));
const neg={};for(const n of[826,124,682,804,643,192,364,458])neg[n]=jadi(T.merge(w,[id(n)]));
const K=c=>c[0]>72.5&&c[0]<81&&c[1]>32&&c[1]<37.2; // kawasan Kashmir: garisan putus-putus
const biasa=[],putus=[];
for(const l of T.mesh(w,w.objects.countries,(a,b)=>a!==b).coordinates){let s=[l[0]],k=K(l[0]);
  for(const c of l.slice(1)){s.push(c);if(K(c)!==k){(k?putus:biasa).push(s);s=[c];k=!k}}if(s.length>1)(k?putus:biasa).push(s)}
fs.writeFileSync(A+'/assets/js/peta.js','window.PETA='+JSON.stringify({darat,neg,sempadan:biasa.map(l=>({b:bb(l),d:dd(l)})),putus:putus.map(l=>dd(l)).join('')}));
console.log('crimea dipindah',pindah,'darat',darat.length,'sempadan',biasa.length,'putus',putus.length,fs.statSync(A+'/assets/js/peta.js').size);
