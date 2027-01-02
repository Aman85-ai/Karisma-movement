// Peta rata Asia Barat -> SVG. Guna: node alat/peta.cjs <folder node_modules> (world-atlas, topojson-client, d3-geo)
const m=process.argv[2],fs=require('fs'),t=require(m+'/topojson-client');
(async()=>{const d=await import('file://'+m+'/d3-geo/dist/d3-geo.mjs');
const w=JSON.parse(fs.readFileSync(m+'/world-atlas/countries-50m.json')),f=t.feature(w,w.objects.countries).features;
const W=1080,H=1000,box={type:'MultiPoint',coordinates:[[33,23.5],[62,40]]};
const p=d.geoMercator().fitExtent([[40,70],[W-40,H-60]],box).clipExtent([[-20,-20],[W+20,H+20]]),g=d.geoPath(p);
const warna={364:'#c9402f',376:'#2f4a63'};let s='';
for(const c of f){const q=g(c);if(q)s+=`<path d="${q.replace(/(\d+\.\d)\d+/g,'$1')}" fill="${warna[+c.id]||'#efe3c6'}" stroke="#7a684a" stroke-width="2.2" stroke-linejoin="round"/>`}
fs.writeFileSync('video/assets/peta.svg',`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}"><rect width="100%" height="100%" fill="#b9c8c4"/>${s}</svg>`);
const k={iran:[53.5,32.8],telaviv:[34.78,32.08],dubai:[55.27,25.2],baghdad:[44.36,33.31],mashhad:[59.6,36.3],tehran:[51.4,35.7]};
const o={};for(const a in k)o[a]=p(k[a]).map(Math.round);fs.writeFileSync('alat/peta.json',JSON.stringify(o));console.log(o)})()
