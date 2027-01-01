/* Atlas kertas: kanvas 2D yang dicondongkan dengan CSS 3D. Semua lukisan ialah fungsi masa t sahaja. */
(function () {
  const W = 1700, H = 2580, CX = 850, CY = 1640;            // titik fokus kamera dalam kanvas
  const TH = 35 * Math.PI / 180, PERS = 1800, FX = 540, FY = 850; // titik fokus pada skrin
  const DUNIA = 2000 * Math.PI, R = Math.PI / 180;
  const P = (lo, la) => [lo * R * 1000, -Math.log(Math.tan(Math.PI / 4 + la * R / 2)) * 1000];
  const jepit = (v) => Math.max(0, Math.min(1, v));
  const s3 = (u) => { u = jepit(u); return u * u * (3 - 2 * u); };
  const s5 = (u) => { u = jepit(u); return u * u * u * (u * (6 * u - 15) + 10); };
  // Tahap perincian: garisan dipermudah (Douglas-Peucker) ikut zum, dan garisan tepi dipotong pendek supaya bahagian luar skrin dilangkau.
  const ZUM = [.3, .7, 1.4, 99], HAL = [1.5, .7, .32, .12], KASAR = [7, 3.6, 1.8, .9]; // had ralat (unit peta) bagi setiap tahap
  function dp(p, e) {
    const n = p.length; if (n < 4) return p; const k = new Uint8Array(n), st = [[0, n >> 1], [n >> 1, n - 1]]; k[0] = k[n >> 1] = k[n - 1] = 1;
    while (st.length) { const [a, b] = st.pop(); let m = 0, j = -1; const ax = p[a][0], ay = p[a][1], dx = p[b][0] - ax, dy = p[b][1] - ay, l = Math.hypot(dx, dy) || 1e-9;
      for (let i = a + 1; i < b; i++) { const d = Math.abs((p[i][0] - ax) * dy - (p[i][1] - ay) * dx) / l; if (d > m) { m = d; j = i; } } if (m > e) { k[j] = 1; st.push([a, j], [j, b]); } }
    return p.filter((_, i) => k[i]);
  }
  const kotak = (p) => { let a = 1e9, b = 1e9, x = -1e9, y = -1e9; for (const q of p) { if (q[0] < a) a = q[0]; if (q[0] > x) x = q[0]; if (q[1] < b) b = q[1]; if (q[1] > y) y = q[1]; } return [a, b, x, y]; };
  const jalur = (p, pc, tutup) => { p.forEach((q, i) => i ? pc.lineTo(q[0], q[1]) : pc.moveTo(q[0], q[1])); if (tutup) pc.closePath(); };
  function siap(a) {
    const ring = a.map((q) => ({ b: q.b, r: q.d.split("M").filter(Boolean).map((s) => { const z = s.endsWith("Z"), p = s.replace("Z", "").split("L").map((v) => v.split(" ").map(Number)); if (z) p.push(p[0]); return { z, p }; }) }));
    const potong = (e, kecil) => { const o = []; for (const q of ring) { if (Math.max(q.b[2] - q.b[0], q.b[3] - q.b[1]) < kecil) continue; for (const { p } of q.r) { const s = dp(p, e); for (let i = 0; i < s.length - 1; i += 24) { const c = s.slice(i, i + 25), pc = new Path2D(); jalur(c, pc); o.push({ b: kotak(c), p: pc }); } } } return o; };
    return ZUM.map((_, l) => ({ isi: ring.filter((q) => Math.max(q.b[2] - q.b[0], q.b[3] - q.b[1]) > HAL[l] * 1.5).map((q) => { const pc = new Path2D(); q.r.forEach(({ p, z }) => jalur(dp(p, HAL[l]), pc, z)); return { b: q.b, p: pc }; }), tepi: potong(HAL[l], HAL[l] * 1.5), kasar: potong(KASAR[l], KASAR[l] * .6) }));
  }
  let D, c, g, corak, cfg;

  function kamera(t) {
    const K = cfg.kamera; let i = 0; while (i < K.length - 1 && t >= K[i + 1].t) i++;
    const a = K[i], n = K[i + 1]; const A = P(a.lon, a.lat);
    const hanyut = (k, s) => k * (1 + 0.009 * s);            // zum masuk perlahan semasa berhenti
    const tiba = a.t + (a.d || 0);
    if (i > 0 && t < tiba) {
      const q = K[i - 1], B = P(q.lon, q.lat), u = s5((t - a.t) / a.d);
      const k0 = hanyut(q.k, a.t - (q.t + (q.d || 0))), jarak = Math.hypot(A[0] - B[0], A[1] - B[1]);
      const lk = Math.log(k0) * (1 - u) + Math.log(a.k) * u - Math.min(1.35, Math.log(1 + jarak * Math.min(k0, a.k) / 900)) * Math.sin(Math.PI * u);
      return { x: B[0] + (A[0] - B[0]) * u, y: B[1] + (A[1] - B[1]) * u, k: Math.max(0.19, Math.exp(lk)) };
    }
    return { x: A[0], y: A[1], k: hanyut(a.k, t - tiba) };
  }
  // titik peta -> skrin (sama dengan transform CSS)
  function skrin(cam, lo, la) {
    const p = P(lo, la), x = (p[0] - cam.x) * cam.k, y = (p[1] - cam.y) * cam.k;
    const s = PERS / (PERS - y * Math.sin(TH)); return [FX + x * s, FY + y * Math.cos(TH) * s, s];
  }
  function laluan(pts, had) { // pts: titik dunia; had 0..1
    let L = 0; const d = [0]; for (let i = 1; i < pts.length; i++) { L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); d.push(L); }
    const m = L * had, o = [pts[0]]; for (let i = 1; i < pts.length; i++) { if (d[i] <= m) o.push(pts[i]); else { const f = (m - d[i - 1]) / (d[i] - d[i - 1] || 1); o.push([pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f]); break; } }
    return o;
  }
  const lengkung = (a, b, naik) => { const A = P(...a), B = P(...b), o = []; for (let i = 0; i <= 40; i++) { const u = i / 40, v = naik * 4 * u * (1 - u); o.push([A[0] + (B[0] - A[0]) * u - (B[1] - A[1]) * v, A[1] + (B[1] - A[1]) * u + (B[0] - A[0]) * v]); } return o; };
  const licin = (q) => { const p = q.map((v) => P(...v)), o = []; for (let i = 0; i < p.length - 1; i++) { const a = p[Math.max(0, i - 1)], b = p[i], d = p[i + 1], e = p[Math.min(p.length - 1, i + 2)]; for (let j = 0; j < 12; j++) { const t = j / 12, f = (m) => .5 * (2 * b[m] + (d[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * d[m] - e[m]) * t * t + (3 * b[m] - a[m] - 3 * d[m] + e[m]) * t * t * t); o.push([f(0), f(1)]); } } o.push(p[p.length - 1]); return o; };

  function lukis(t) {
    const cam = kamera(t), k = cam.k;
    const x0 = cam.x - CX / k, x1 = cam.x + (W - CX) / k, y0 = cam.y - CY / k, y1 = cam.y + (H - CY) / k;
    const set = (dx, dy, w) => g.setTransform(k, 0, 0, k, CX - cam.x * k + (w || 0) * DUNIA * k + dx, CY - cam.y * k + dy);
    const salinan = []; for (let w = -1; w <= 1; w++) if (x1 > -DUNIA / 2 + w * DUNIA && x0 < DUNIA / 2 + w * DUNIA) salinan.push(w);
    const nampak = (b, w, m) => b[2] + w * DUNIA > x0 - m && b[0] + w * DUNIA < x1 + m && b[3] > y0 - m && b[1] < y1 + m;
    const L = ZUM.findIndex((z) => k < z);
    const isi = (a, warna, dx, dy) => { const arr = a[L].isi; g.fillStyle = warna; for (const w of salinan) { set(dx, dy, w); for (const q of arr) if (nampak(q.b, w, 60 / k)) g.fill(q.p); } };
    const garis = (a, warna, px, dx, dy) => { const arr = px > 20 ? a[L].kasar : a[L].tepi; g.strokeStyle = warna; g.lineWidth = px / k; for (const w of salinan) { set(dx || 0, dy || 0, w); for (const q of arr) if (nampak(q.b, w, 80 / k)) g.stroke(q.p); } };
    g.lineJoin = g.lineCap = "round";
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.fillStyle = "#5fa5a6"; g.fillRect(0, 0, W, H);
    // garisan latitud/longitud
    g.strokeStyle = "rgba(255,255,255,.17)"; g.lineWidth = 2; g.beginPath(); const jarak = k > 1.1 ? 5 : k > .45 ? 10 : 20;
    for (let lo = -540; lo <= 540; lo += jarak) { const x = CX + (lo * R * 1000 - cam.x) * k; if (x > 0 && x < W) { g.moveTo(x, 0); g.lineTo(x, H); } }
    for (let la = -80; la <= 80; la += jarak) { const y = CY + (P(0, la)[1] - cam.y) * k; if (y > 0 && y < H) { g.moveTo(0, y); g.lineTo(W, y); } } g.stroke();
    // lapisan kertas laut cetek
    const z = Math.min(1.25, .55 + k * .35);
    for (const [px, w, bayang] of [[92, "#6db1b0", "#54999c"], [58, "#7fbdba", "#5ca5a6"], [28, "#96cbc5", "#6db0af"]]) { garis(D.darat, bayang, px * z, 3, 6); garis(D.darat, w, px * z); }
    // daratan
    isi(D.darat, "rgba(22,52,60,.22)", 5, 15); isi(D.darat, "rgba(22,52,60,.30)", 2, 7); isi(D.darat, "#cdbb95", 0, 3);
    isi(D.darat, "#f0e4c9"); garis(D.darat, "#fbf4e2", 2);
    garis(D.sempadan, "rgba(140,112,78,.55)", 2.2);
    g.setLineDash([9 / k, 8 / k]); g.strokeStyle = "rgba(140,112,78,.7)"; g.lineWidth = 2.4 / k; set(0, 0, 0); g.stroke(D.putus); g.setLineDash([]);
    // negara dalam berita: timbul, merah bata
    for (const n of cfg.negara) {
      const u = s3((t - n.m) / .55) * (1 - s3((t - n.h) / .4)); if (u <= 0) continue;
      const a = D.neg[n.id], h = Math.round(u * (n.t || 20));
      g.globalAlpha = u; isi(a, "rgba(40,24,18,.20)", h * .9, h * 1.5); isi(a, "rgba(40,24,18,.28)", h * .4, h * .8);
      for (let i = 0; i < h; i += 2) isi(a, "#7e2f21", 0, -i);
      isi(a, n.w || "#b5482f", 0, -h); garis(a, "#f3d9c0", 2.4, 0, -h); g.globalAlpha = 1;
    }
    // cakera tanda (kawasan, bukan sempadan)
    for (const n of cfg.cakera) {
      const u = s3((t - n.m) / .5) * (1 - s3((t - n.h) / .35)); if (u <= 0) continue;
      const p = P(...n.di), x = CX + (p[0] - cam.x) * k, y = CY + (p[1] - cam.y) * k, r = n.r * k * (.7 + .3 * u);
      g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = u;
      if (n.isi) { g.fillStyle = "rgba(40,24,18,.25)"; g.beginPath(); g.arc(x + 8, y + 18, r, 0, 7); g.fill(); g.fillStyle = "#7e2f21"; g.beginPath(); g.arc(x, y + 6, r, 0, 7); g.fill(); g.fillStyle = "#b5482f"; g.beginPath(); g.arc(x, y - 6, r, 0, 7); g.fill(); g.strokeStyle = "#f3d9c0"; g.lineWidth = 5; g.stroke(); }
      else { g.setLineDash([26, 18]); g.lineDashOffset = -t * 14; g.lineWidth = 9; g.strokeStyle = n.w || "#fbf4e2"; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.setLineDash([]); }
      g.globalAlpha = 1;
    }
    // garisan sambungan
    for (const n of cfg.garis) {
      if (t < n.m || t > n.h + .35) continue; const u = s3((t - n.m) / n.d), q = laluan(n.pts, u); g.globalAlpha = 1 - s3((t - n.h) / .35);
      for (const [dx, dy, w, px] of [[4, 10, "rgba(40,24,18,.28)", n.px], [0, 0, n.w, n.px]]) {
        set(dx, dy, 0); g.strokeStyle = w; g.lineWidth = px / k; if (n.putus) g.setLineDash([24 / k, 20 / k]); g.beginPath(); q.forEach((v, i) => i ? g.lineTo(...v) : g.moveTo(...v)); g.stroke(); g.setLineDash([]);
        if (n.anak && u > .08) { const b = q[q.length - 1], a = q[Math.max(0, q.length - 4)], an = Math.atan2(b[1] - a[1], b[0] - a[0]), s = px * 2.1 / k; g.fillStyle = w; g.beginPath(); g.moveTo(b[0] + Math.cos(an) * s * 1.3, b[1] + Math.sin(an) * s * 1.3); g.lineTo(b[0] + Math.cos(an + 2.3) * s, b[1] + Math.sin(an + 2.3) * s); g.lineTo(b[0] + Math.cos(an - 2.3) * s, b[1] + Math.sin(an - 2.3) * s); g.fill(); }
      } g.globalAlpha = 1;
    }
    // titik (periuk api): muncul satu demi satu, kemudian dialihkan
    for (const n of cfg.titik) n.pts.forEach((q, i) => {
      const m = n.m + n.d * i / n.pts.length, x0 = n.x + n.dx * i / n.pts.length; if (t < m) return;
      const u = s3((t - m) / .2), v = s3((t - x0) / .35); if (v >= 1) return;
      const p = P(...q), x = CX + (p[0] - cam.x) * k, y = CY + (p[1] - cam.y) * k - v * 60, r = 13 * u;
      g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1 - v; g.fillStyle = "rgba(20,50,58,.3)"; g.beginPath(); g.arc(x + 4, y + 9 + v * 30, r, 0, 7); g.fill();
      g.fillStyle = "#16324f"; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.strokeStyle = "#fbf4e2"; g.lineWidth = 3; g.stroke(); g.globalAlpha = 1;
    });
    // tekstur kertas + lipatan atlas
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "soft-light"; g.globalAlpha = .9;
    corak.setTransform(new DOMMatrix([1, 0, 0, 1, (-cam.x * k) % 512, (-cam.y * k) % 512])); g.fillStyle = corak; g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = "source-over"; g.globalAlpha = 1;
    for (let lo = -360; lo <= 360; lo += 60) { const x = CX + (lo * R * 1000 - cam.x) * k; if (x < -40 || x > W + 40) continue; const q = g.createLinearGradient(x - 34, 0, x + 34, 0); q.addColorStop(0, "rgba(40,30,20,0)"); q.addColorStop(.49, "rgba(40,30,20,.11)"); q.addColorStop(.51, "rgba(255,255,255,.17)"); q.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = q; g.fillRect(x - 34, 0, 68, H); }
    // ikon dan label tegak pada titik peta
    for (const e of cfg.pin) {
      if (t < e.m - .05 || t > e.h + .5) { e.el.style.opacity = 0; continue; }
      let lo = e.di[0], la = e.di[1]; if (e.ke) { const u = s3((t - e.g[0]) / e.g[1]); lo += (e.ke[0] - lo) * u; la += (e.ke[1] - la) * u; }
      const s = skrin(cam, lo, la); e.el.style.opacity = 1; e.el.style.transform = `translate(${s[0].toFixed(1)}px,${s[1].toFixed(1)}px)`;
    }
  }
  window.Atlas = {
    mula(konfig) {
      cfg = konfig; const q = window.PETA; D = { darat: siap(q.darat), sempadan: siap(q.sempadan), putus: new Path2D(q.putus), neg: {} };
      for (const n in q.neg) D.neg[n] = siap(q.neg[n]);
      cfg.garis.forEach((n) => { n.pts = n.lengkung ? lengkung(n.lengkung[0], n.lengkung[1], n.lengkung[2]) : licin(n.titik); });
      cfg.pin = [...document.querySelectorAll("[data-di]")].map((el) => ({ el, di: JSON.parse(el.dataset.di), ke: el.dataset.ke && JSON.parse(el.dataset.ke), g: el.dataset.g && JSON.parse(el.dataset.g), m: +el.dataset.m, h: +el.dataset.h }));
      c = document.getElementById("atlas"); c.width = W; c.height = H; g = c.getContext("2d");
      const im = document.getElementById("kertas"); corak = g.createPattern(im, "repeat");
      Object.assign(c.style, { left: FX - CX + "px", top: FY - CY + "px", transformOrigin: `${CX}px ${CY}px`, transform: `perspective(${PERS}px) rotateX(${TH}rad)` });
    }, lukis };
})();
