// Bina index.html daripada senarai babak: node bina.mjs
// Semua potongan jatuh pada kelipan 0.5 saat (120 BPM) supaya senang dipadankan dengan muzik.
import { writeFileSync } from "node:fs";

// Kamera gambar: [cx, cy, zum] dalam koordinat gambar 1500x2000. zum 1 = penuh skrin 9:16.
// masuk: potong | larut | sapu (whip) | cahaya
const S = [
  { v: "v-hook", d: 4.5 },
  { p: 9546, d: 3.5, a: [400, 800, 1.6], b: [900, 1107, 1.12], masuk: "larut" },
  { p: 9550, d: 2.5, a: [760, 1000, 1], b: [735, 1110, 1.14], masuk: "sapu", ease: "sine.out" },
  { p: 9562, d: 4, a: [800, 1400, 2], b: [855, 1000, 1], masuk: "larut", ease: "power2.inOut" },
  { p: 9574, d: 2.5, a: [790, 800, 1.25], b: [738, 1000, 1], masuk: "potong", ease: "sine.inOut" },
  { v: "v-dome", d: 4.5, masuk: "larut" },
  { p: 9706, d: 2.5, a: [680, 1000, 1], b: [680, 1080, 1.1], masuk: "larut" },
  { p: 9708, d: 2.5, a: [680, 1100, 1.14], b: [670, 1000, 1], masuk: "potong" },
  { v: "v-duduk", d: 3, masuk: "larut" },
  { v: "v-senja", d: 3.5, masuk: "larut" },
  { p: 9723, d: 2.5, a: [625, 1000, 1], b: [690, 1070, 1.1], masuk: "larut" },
  { p: 9727, d: 2.5, a: [775, 1050, 1.06], b: [775, 1000, 1], masuk: "potong" },
  { p: 9770, d: 3, a: [760, 770, 1.3], b: [762, 1000, 1], masuk: "cahaya", ease: "sine.inOut" },
  { p: 9772, d: 2.5, a: [565, 1000, 1.02], b: [930, 1000, 1.02], masuk: "sapu", ease: "sine.inOut" },
  { p: 9784, d: 3.5, a: [1120, 580, 1.7], b: [780, 1166, 1.2], masuk: "potong", ease: "power2.inOut" },
  { p: 9803, d: 3, a: [840, 1400, 1.75], b: [700, 1000, 1], masuk: "potong", ease: "power2.inOut" },
  { v: "v-gajus1", d: 2, masuk: "sapu" },
  { v: "v-gajus2", d: 2, masuk: "potong" },
  { v: "v-gajus3", d: 2, masuk: "potong" },
  { p: 9730, d: 4, a: [625, 1130, 1.22], b: [615, 1000, 1], masuk: "larut", ease: "sine.inOut" },
  { v: "v-tutup", d: 5.5, masuk: "larut" },
];
let t = 0;
for (const s of S) { s.t = t; t += s.d; s.id = s.v ?? "p" + s.p; }
const TOTAL = t;
const at = (id) => S.find((s) => s.id === id).t;

// Teks: baris tajuk, baris kecil di bawah, mula, tempoh
const T = [
  { id: "t-tiba", l: ["Selamat Datang", "ke Krabi"], s: "Lapangan Terbang Krabi", t: at("p9546") + 0.5, d: 2.9 },
  { id: "t-makan", l: ["Jamuan Seafood"], s: "Paknam Krabi", t: at("p9562") + 1.6, d: 2.3 },
  { id: "t-indah", l: ["Pemandangan", "Indah"], s: "Senja di Dome, Krabi", t: at("v-dome") + 0.5, d: 3.6 },
  { id: "t-teroka", l: ["Meneroka Krabi"], s: "Keesokan harinya", t: at("p9770") + 0.4, d: 2.5 },
  { id: "t-aonang", l: [], s: "Ao Nang", t: at("p9772") + 0.4, d: 2.0 },
  { id: "t-pekan", l: [], s: "Pekan Krabi", t: at("p9803") + 1.2, d: 1.8 },
  { id: "t-gajus", l: ["Proses Kacang Gajus"], kls: "satu", s: "Dikupas dengan tangan", t: at("v-gajus1") + 0.4, d: 3.4 },
  { id: "t-kenangan", l: ["Kenangan", "Tak Terlupakan"], s: "", t: at("p9730") + 0.7, d: 3.0 },
];

const r = (n) => +n.toFixed(3);
const xf = ([cx, cy, s]) => ({
  x: r(Math.min(0, Math.max(1080 - 1440 * s, 540 - cx * 0.96 * s))),
  y: r(Math.min(0, Math.max(1920 - 1920 * s, 960 - cy * 0.96 * s))),
  scale: s,
});

const html = [], js = [];
S.forEach((s, i) => {
  const next = S[i + 1];
  const tail = next && next.masuk !== "potong" ? 0.6 : 0;
  const dur = r(s.d + tail), w = `#w-${s.id}`;
  if (s.v) {
    html.push(`      <div class="layer" id="w-${s.id}" style="z-index:${i + 1}"><video id="${s.id}" class="clip layer" src="assets/${s.v}.mp4" data-start="${s.t}" data-duration="${dur}" data-track-index="${i % 2}" muted playsinline></video></div>`);
  } else {
    html.push(`      <div class="clip layer" id="${s.id}" style="z-index:${i + 1}" data-start="${s.t}" data-duration="${dur}" data-track-index="${i % 2}" data-track-kind="graphics" data-layout-allow-overflow><div class="layer" id="w-${s.id}"><img class="foto" id="f-${s.id}" src="assets/${s.id}.jpg" alt="" /></div></div>`);
    js.push(`tl.fromTo("#f-${s.id}", ${JSON.stringify(xf(s.a))}, { ...${JSON.stringify(xf(s.b))}, duration: ${dur}, ease: "${s.ease ?? "none"}" }, ${s.t});`);
  }
  if (s.masuk === "larut") js.push(`larut("${w}", ${s.t}, ${i === S.length - 1 ? 0.6 : 0.5});`);
  if (s.masuk === "cahaya") js.push(`cahaya("${w}", ${s.t});`);
  if (s.masuk === "sapu") js.push(`sapu("#w-${S[i - 1].id}", "${w}", ${s.t});`);
});
for (const x of T) {
  html.push(`      <div class="clip teks" id="${x.id}" data-start="${r(x.t)}" data-duration="${x.d}" data-track-index="3" data-track-kind="graphics"><div class="skrim"></div><div class="blok ${x.kls ?? ""}">${
    x.l.map((l) => `<div class="topeng"><div class="baris">${l}</div></div>`).join("")}${
    x.s ? `<div class="topeng"><div class="kecil${x.l.length ? "" : " lokasi"}">${x.s}</div></div>` : ""}</div></div>`);
  js.push(`teks("#${x.id}", ${r(x.t)}, ${x.d});`);
}
const bendera = `<span class="bendera"><i></i><i></i><i></i><i></i><i></i></span>`;
const E = at("v-tutup");

writeFileSync(new URL("./index.html", import.meta.url), `<!doctype html>
<!-- Dijana oleh bina.mjs. Ubah di sana, kemudian: node bina.mjs -->
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <title>KRABI, THAILAND | TRAVEL</title>
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Marcellus"; src: url("assets/fonts/marcellus-latin-400-normal.woff2") format("woff2"); }
      @font-face { font-family: "Outfit"; font-weight: 400; src: url("assets/fonts/outfit-latin-400-normal.woff2") format("woff2"); }
      @font-face { font-family: "Outfit"; font-weight: 500; src: url("assets/fonts/outfit-latin-500-normal.woff2") format("woff2"); }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0b1218; }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; }
      .layer { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
      video.layer { object-fit: cover; }
      .foto { position: absolute; left: 0; top: 0; width: 1440px; height: 1920px; max-width: none; transform-origin: 0 0; will-change: transform; }
      .teks { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 50; color: #fff; text-align: center; text-shadow: 0 2px 26px rgba(6,14,22,.55); }
      .skrim { position: absolute; left: 0; top: 0; width: 1080px; height: 960px;
        background: linear-gradient(to bottom, rgba(8,16,24,.40) 0%, rgba(8,16,24,.34) 50%, rgba(8,16,24,0) 100%); }
      .blok { position: absolute; left: 90px; right: 90px; top: 250px; }
      .topeng { overflow: hidden; padding: 4px 30px; margin: 0 -30px; }
      .baris { font-family: "Marcellus", serif; font-size: 112px; line-height: 1.12; }
      .satu .baris { font-size: 96px; white-space: nowrap; }
      .kecil { font-family: "Outfit", sans-serif; font-weight: 500; font-size: 48px; line-height: 1.3; letter-spacing: .03em; padding-top: 10px; }
      .kecil.lokasi { font-size: 68px; }
      .judul { font-family: "Marcellus", serif; line-height: 1; }
      .judul .besar { font-size: 262px; letter-spacing: .02em; }
      .judul .sedang { font-size: 104px; letter-spacing: .16em; margin-right: -.16em; }
      .judul .bawah { font-family: "Outfit", sans-serif; font-weight: 500; font-size: 46px; letter-spacing: .3em; margin-right: -.3em; line-height: 1.3; }
      #t-akhir { color: #14222d; text-shadow: none; }
      #t-akhir .blok { top: 210px; }
      .baris-hujung { display: flex; justify-content: center; align-items: center; gap: 34px; padding-top: 26px; }
      .baris-hujung .bendera { margin-top: 0; width: 84px; height: 56px; }
      .bendera { display: inline-flex; flex-direction: column; width: 108px; height: 72px; border-radius: 6px; overflow: hidden; margin-top: 34px; }
      .bendera i { flex: 1; background: #a51931; } .bendera i:nth-child(2), .bendera i:nth-child(4) { background: #f4f5f8; } .bendera i:nth-child(3) { flex: 2; background: #2d2a4a; }
      #kilat { z-index: 40; background: #fff3dc; opacity: 0; }
      #gelap { z-index: 60; background: #05080b; opacity: 0; }
    </style>
  </head>
  <body>
    <svg width="0" height="0" style="position:absolute"><filter id="sapuan" x="-10%" y="0" width="120%" height="100%"><feGaussianBlur id="kabur" stdDeviation="0 0" edgeMode="duplicate" /></filter></svg>
    <div id="root" data-composition-id="main" data-start="0" data-duration="${TOTAL}" data-width="1080" data-height="1920">
${html.join("\n")}
      <div class="clip teks" id="t-judul" data-start="0" data-duration="4.4" data-track-index="3" data-track-kind="graphics"><div class="skrim"></div>
        <div class="blok judul"><div class="topeng"><div class="besar baris-j">KRABI</div></div><div class="topeng"><div class="sedang baris-j">THAILAND</div></div><div id="bendera-1">${bendera}</div></div></div>
      <div class="clip teks" id="t-akhir" data-start="${E + 0.6}" data-duration="${5.5 - 0.6}" data-track-index="3" data-track-kind="graphics">
        <div class="blok judul"><div class="topeng"><div class="besar baris-a">KRABI</div></div><div class="topeng"><div class="sedang baris-a">THAILAND</div></div><div class="topeng"><div class="baris-hujung baris-a">${bendera}<span class="bawah">TRAVEL</span></div></div></div></div>
      <div class="layer" id="kilat"></div>
      <div class="layer" id="gelap"></div>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      const larut = (w, t, d) => tl.fromTo(w, { opacity: 0 }, { opacity: 1, duration: d, ease: "sine.inOut" }, t);
      // Cahaya pagi: skrin menjadi cerah seketika semasa bertukar hari
      const cahaya = (w, t) => {
        tl.fromTo(w, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "none" }, t);
        tl.fromTo("#kilat", { opacity: 0 }, { opacity: 0.85, duration: 0.3, ease: "sine.in" }, t - 0.05);
        tl.to("#kilat", { opacity: 0, duration: 0.6, ease: "sine.out" }, t + 0.25);
      };
      // Sapuan kamera (whip pan) dengan kabur mendatar
      const sapu = (o, w, t) => {
        tl.set([o, w], { filter: "url(#sapuan)" }, t);
        tl.fromTo(o, { x: 0 }, { x: -1080, duration: 0.45, ease: "power3.inOut", immediateRender: false }, t);
        tl.fromTo(w, { x: 1080 }, { x: 0, duration: 0.45, ease: "power3.inOut" }, t);
        tl.fromTo("#kabur", { attr: { stdDeviation: "0 0" } }, { attr: { stdDeviation: "48 0" }, duration: 0.22, ease: "sine.in" }, t);
        tl.to("#kabur", { attr: { stdDeviation: "0 0" }, duration: 0.23, ease: "sine.out" }, t + 0.22);
        tl.set([o, w], { filter: "none" }, t + 0.46);
      };
      const teks = (id, t, d) => {
        tl.fromTo(id + " .skrim", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "sine.out" }, t);
        tl.fromTo(id + " .topeng > div", { yPercent: 115 }, { yPercent: 0, duration: 0.8, ease: "power4.out", stagger: 0.1 }, t + 0.05);
        tl.to(id + " .blok", { opacity: 0, duration: 0.35, ease: "sine.in" }, t + d - 0.38);
        tl.to(id + " .skrim", { opacity: 0, duration: 0.35, ease: "sine.in" }, t + d - 0.38);
      };
      ${js.join("\n      ")}
      // Pembukaan: tajuk naik, zum masuk perlahan ke arah laut
      tl.fromTo("#w-v-hook", { scale: 1.12 }, { scale: 1, duration: 5.1, ease: "sine.out" }, 0);
      tl.fromTo("#t-judul .baris-j", { yPercent: 60, opacity: 0.0 }, { yPercent: 0, opacity: 1, duration: 0.9, ease: "power4.out", stagger: 0.14 }, 0);
      tl.fromTo("#bendera-1", { opacity: 0 }, { opacity: 1, duration: 0.6 }, 0.7);
      tl.to("#t-judul", { opacity: 0, duration: 0.45, ease: "sine.in" }, 3.92);
      // Penutup
      tl.fromTo("#t-akhir .baris-a", { yPercent: 115 }, { yPercent: 0, duration: 1, ease: "power4.out", stagger: 0.14 }, ${E + 0.7});
      tl.to("#gelap", { opacity: 1, duration: 0.7, ease: "sine.in" }, ${TOTAL - 0.75});
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
`);
console.log("Tempoh:", TOTAL, "s;", S.map((s) => `${s.id}@${s.t}`).join(" "));
