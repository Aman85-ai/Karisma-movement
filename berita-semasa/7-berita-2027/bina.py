#!/usr/bin/env python3
"""7 Berita 1 Soalan: jana peta.json, video/index.html dan masa.json daripada suara/. Jalankan semula selepas suara berubah.
Kapsyen: '/' = kapsyen baru, '|' = baris baru, '*' = merah bata, '~' = tidak dipapar (nombor ada pada kad)."""
import json, os, subprocess
KATA = json.load(open('suara/kata.json')); ANGGAR = {'04-ukraine': 7.0, '02-cuba': 6.5}
B = [  # kunci, kapsyen
 ('00-buka', '*2027 baru|bermula. / *Tujuh berita ini|dah buat / dunia *bising. / Nombor *satu|paling *panas.'),
 ('07-uk', '~Tujuh. Di *UK, sesiapa|yang lahir / mulai *2009 / tak boleh lagi|*dijual *rokok. / Sampai|*bila-bila.'),
 ('06-kanada', '~Enam. Trump umum|tarif kereta / *Kanada *naik, / daripada *25|ke *35 *peratus.'),
 ('05-laut-merah', '~Lima. Pakatan|Arab Saudi / *mendakwa|membuang / *26 *periuk *api|Houthi / dari laluan|kapal.'),
 ('04-ukraine', '~Empat. Gencatan|senjata / Tahun Baru,|*48 *jam sahaja. / Ukraine dan Rusia / *saling *menuduh|melanggarnya.'),
 ('03-kashmir', '~Tiga. Salji runtuh|menimbus / beberapa kampung|di *Kashmir. / Sekurang-kurangnya|*72 *maut. / Lebih *195 orang / dipindahkan|dengan helikopter.'),
 ('02-cuba', '~Dua. Amerika|menyerang / limbungan tentera|di *Havana. / Serangan pertama|di Cuba / sejak *1961.'),
 ('01-iran', 'Nombor *satu. / *Letupan *misteri|dilaporkan / di selatan *Iran. / Amerika dan Iran|*menafikan / ada serangan. / Trump kata|tiada serangan / dalam masa|terdekat, / tapi Iran|*misbehaving. / Iran balas: / kami sedia|*berperang. / Namun Iran juga|mahu *berunding / dengan Qatar|dan Arab Saudi.'),
 ('malaysia', 'Di *Malaysia, / Akta Jenayah|Siber *2026 / sudah|berkuat kuasa. / Sebar *deepfake|untuk menipu, / boleh didenda|sehingga / *RM500 *ribu, / penjara|*tujuh *tahun, / atau|kedua-duanya.'),
 ('soalan', 'Antara *tujuh|berita ini, / *mana *satu / akan ubah dunia|pada *2027? / Komen|*nombor *anda.')]
LEWAT = .35; t = 0; S = {}
for k, _ in B:
    f = f'suara/{k}.mp3'; ada = os.path.exists(f)
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f])) if ada else ANGGAR[k]
    S[k] = dict(a=round(t, 2), suara=round(t + LEWAT, 2), d=int(d * 100) / 100, ada=ada); t = round(t + LEWAT + d + .3, 2); S[k]['z'] = t
t = round(t + 1.0, 2); S['soalan']['z'] = t; TAMAT = t
def w(k, n, ke=0): return round([S[k]['suara'] + m for x, m in KATA[k] if x.strip('.,?:').lower() == n.lower()][ke], 2)   # masa sesuatu perkataan

# ---------- peta ----------
BATA, KUNING, NILA, HIJAU = '#d4512b', '#e3a62f', '#46617f', '#5f8a4e'
KAM = {'00-buka': (28, 32, 3.35, 850, 12, 0), '07-uk': (-3.2, 55, 38, 710, 26, -4), '06-kanada': (-94, 64, 7.5, 745, 20, 3), '05-laut-merah': (43.2, 17.2, 47, 740, 26, -5),
       '04-ukraine': (36, 50.5, 25, 690, 26, 3), '03-kashmir': (75.5, 33.9, 46, 690, 30, -3), '02-cuba': (-79.6, 27.3, 40, 640, 24, 4), '01-iran': (55.2, 28.6, 44, 690, 26, -3),
       'malaysia': (109.4, 4.2, 37, 700, 24, 0), 'soalan': (28, 32, 3.35, 850, 12, 0)}
kam = []; kun = lambda k: dict(zip(('lon', 'lat', 'z', 'cy', 'condong', 'pusing'), KAM[k]))
for i, (k, _) in enumerate(B):
    a, z, c = S[k]['a'], S[k]['z'], kun(k)
    kam += [dict(c, t=a + (1.35 if i else 0), z=c['z'])]
    if k == '01-iran':
        n = w(k, 'Namun'); kam += [dict(c, t=n - .2, z=c['z'] * 1.06), dict(c, t=n + .9, lon=51.5, lat=31.6, z=35), dict(c, t=z, lon=51.5, lat=31.6, z=36)]
    else: kam += [dict(c, t=z, z=c['z'] * 1.045)]
n_ = lambda i, c, a, z: dict(id=i, warna=c, kunci=[[a, 0], [a + .5, 1], [z + .1, 1], [z + .6, 0]])
A = lambda k, d=.85: S[k]['a'] + d
Z = lambda k: S[k]['z']; q = w('soalan', 'tujuh'); b0 = w('00-buka', 'Tujuh')
neg = [n_('826', BATA, A('07-uk'), Z('07-uk')), n_('124', BATA, A('06-kanada'), Z('06-kanada')), n_('682', HIJAU, A('05-laut-merah'), Z('05-laut-merah')), n_('887', BATA, A('05-laut-merah', 1.1), Z('05-laut-merah')),
       n_('804', KUNING, A('04-ukraine'), Z('04-ukraine')), n_('643', NILA, A('04-ukraine', 1.1), Z('04-ukraine')), n_('192', BATA, A('02-cuba'), Z('02-cuba')),
       n_('364', BATA, A('01-iran'), Z('01-iran')), n_('634', KUNING, w('01-iran', 'Qatar') - .2, Z('01-iran')), n_('682', HIJAU, w('01-iran', 'Arab') - .2, Z('01-iran')), n_('458', BATA, S['malaysia']['a'] + .5, Z('malaysia'))]
for i, x in enumerate(('826', '124', '887', '804', '192', '364')):
    neg += [n_(x, BATA, b0 + i * .22, Z('00-buka') - .1), n_(x, BATA, q + i * .15, TAMAT + 9)]
mr = w('05-laut-merah', 'membuang'); import random; r = random.Random(4); titik = []
for i in range(26):
    u = (i + .5) / 26; lon = 39.3 + (42.55 - 39.3) * u + r.uniform(-.55, .55) * (1 - .55 * u); la = 18.9 + (14.1 - 18.9) * u + r.uniform(-.25, .25)
    titik.append([lon, la])
r.shuffle(titik); MULA_BUANG, TEMPOH_BUANG = w('05-laut-merah', '26') + .25, 2.5
titik = [dict(di=[round(a, 2), round(b, 2)], mula=S['05-laut-merah']['a'] + 1.0 + i * .03, hilang=round(MULA_BUANG + i * TEMPOH_BUANG / 25, 2)) for i, (a, b) in enumerate(titik)]
hv = w('02-cuba', 'menyerang'); ir = w('01-iran', 'Letupan'); nm = w('01-iran', 'berunding')
peta = dict(durasi=TAMAT, kamera=kam, negara=neg, titik=titik,
  garis=[dict(dari=[-83.0, 31.2], ke=[-82.35, 23.5], mula=hv - .1, tiba=hv + 1.0, tamat=Z('02-cuba'), warna='#1d2b40', angkat=.05),
         dict(dari=[51.4, 35.7], ke=[51.4, 25.9], mula=nm, tiba=w('01-iran', 'Qatar') + .2, tamat=Z('01-iran'), warna='#1d2b40', angkat=.06),
         dict(dari=[51.4, 35.7], ke=[46.7, 25.1], mula=nm + .5, tiba=w('01-iran', 'Saudi'), tamat=Z('01-iran'), warna='#1d2b40', angkat=.06)],
  gelang=[dict(t=hv + 1.0, di=[-82.35, 23.1], warna='#f6ead0'), dict(t=ir, di=[56.27, 27.18], warna='#1d2b40'), dict(t=ir + .45, di=[55.9, 26.8], warna='#1d2b40'), dict(t=ir + 1.1, di=[56.27, 27.18], warna='#1d2b40'), dict(t=S['03-kashmir']['a'] + 1.6, di=[74.85, 34.63], warna='#1d2b40')],
  pin=dict(gurez=[74.85, 34.63], saudi=[43.6, 21.5], yaman=[46.3, 15.6], washington=[-83.0, 31.2], havana=[-82.35, 23.1], bandar=[56.27, 27.18], doha=[51.5, 25.3], riyadh=[46.7, 24.7], tehran=[51.4, 35.7], kyiv=[31, 49], rusia=[45, 55]))
json.dump(peta, open('peta.json', 'w'))
import sys; sys.path.insert(0, 'alat'); import atlas
atlas.G['cfg'] = peta
def pos(nama, t): x = atlas.ke(atlas.kamera(t)[0], atlas.merc(atlas.np.array([peta['pin'][nama]], float)))[0]; return int(x[0]), int(x[1])

# ---------- HTML ----------
isi, js = [], []
def klip(i, a, z, html, tr): isi.append(f'      <div id="{i}" class="clip lapis" data-start="{a:.2f}" data-duration="{z - a:.2f}" data-track-index="{tr}">{html}</div>')
def masuk(s, t, d=.35, dari='y: 90, rotation: 6'): js.append(f'      tl.fromTo("{s}", {{ opacity: 0, {dari} }}, {{ opacity: 1, {", ".join(p.split(":")[0].strip() + (": 1" if "scale" in p else ": 0") for p in dari.split(","))}, duration: {d}, ease: "back.out(1.5)" }}, {t:.2f});')
def keluar(s, t): js.append(f'      tl.to("{s}", {{ opacity: 0, y: -40, duration: 0.18 }}, {t:.2f});')
def cap(s, t): js.append(f'      tl.fromTo("{s}", {{ opacity: 0, scale: 2.1 }}, {{ opacity: 1, scale: 1, duration: 0.16, ease: "power3.in" }}, {t:.2f});')
def label(i, nama, t, a, z, teks, dy=-40, dx=0, tr=6):
    x, y = pos(nama, t); klip(i, a, z, f'<div class="letak" style="left:{x + dx}px;top:{y + dy}px"><div class="label" id="{i}-l">{teks}</div></div>', tr); masuk(f'#{i}-l', a + .02, .25, 'scale: 0.5')
KEP = {'07-uk': (7, 'UNITED KINGDOM', '1 JAN 2027'), '06-kanada': (6, 'KANADA', '31 DIS 2026'), '05-laut-merah': (5, 'LAUT MERAH', '31 DIS 2026'), '04-ukraine': (4, 'UKRAINE', '30 DIS HINGGA 1 JAN'),
       '03-kashmir': (3, 'KASHMIR', 'SETAKAT 1 JAN 2027'), '02-cuba': (2, 'CUBA', '28 DIS 2026'), '01-iran': (1, 'IRAN', '1 JAN 2027')}
for k, (n, nama, tarikh) in KEP.items():
    a, z = S[k]['a'] + .25, S[k]['z']; bar = ''.join(f'<i class="{"kini" if x == n else "lepas" if x > n else ""}">{x}</i>' for x in range(7, 0, -1))
    klip(f'kep{n}', a, z, f'<div class="kep"><div class="nombor" id="n{n}">{n}</div><div class="jalur" id="j{n}"><b>{nama}</b><span>{tarikh}</span></div><div class="bar" id="b{n}">{bar}</div></div>', 3)
    cap(f'#n{n}', a + .02); js.append(f'      tl.fromTo("#j{n}", {{ opacity: 0, x: -120 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {a + .5:.2f});'); js.append(f'      tl.fromTo("#b{n}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {a + .6:.2f});')
# buka
k = '00-buka'; t7 = w(k, 'Tujuh')
klip('b27', 0, t7 - .05, '<div class="besar" id="b27t">2027</div>', 3); js.append('      tl.fromTo("#b27t", { scale: 1.25 }, { scale: 1, duration: 0.5, ease: "power3.out" }, 0);'); keluar('#b27t', t7 - .25)
klip('tj', t7 - .05, Z(k), '<div class="tajuk"><div id="tj7">7</div><div id="tjb">BERITA</div><div id="tjs">1 SOALAN</div></div>', 3)
cap('#tj7', t7); masuk('#tjb', w(k, 'berita'), .3); masuk('#tjs', w(k, 'bising'), .3)
# 7 UK
k = '07-uk'; a, z = w(k, 'lahir') - .1, Z(k)
klip('uk', a, z, '<div class="kad" id="ukk" style="left:150px;top:828px;width:780px;height:366px"><svg class="muka" viewBox="0 0 100 120"><rect width="100" height="120" fill="#c9bb9a"/><circle cx="50" cy="46" r="22" fill="#1d2b40"/><path d="M10 120c0-34 18-46 40-46s40 12 40 46z" fill="#1d2b40"/></svg><div class="teks" style="top:22px"><small>TARIKH LAHIR</small><strong>1 JAN 2009</strong><em>ATAU SELEPAS</em></div></div><div class="cap" id="ukc" style="left:432px;top:1054px"><div>DILARANG JUAL</div></div>', 4)
masuk('#ukk', a + .02); cap('#ukc', w(k, 'dijual'))
# 6 Kanada
k = '06-kanada'; a, z = w(k, 'kereta') - .1, Z(k); t0 = w(k, '25')
klip('ka', a, z, '<div class="kad" id="kak" style="left:140px;top:860px;width:800px;height:330px"><svg class="kereta" viewBox="0 0 220 100"><path d="M8 70V52c0-6 4-9 10-10l28-5 24-22c4-4 9-6 15-6h48c7 0 13 3 17 8l20 22 28 5c8 2 12 7 12 14v12z" fill="#d4512b"/><path d="M62 36l17-16c2-2 5-3 8-3h19v19zM114 17h18c4 0 8 2 11 5l12 14h-41z" fill="#f0e4cb"/><circle cx="52" cy="72" r="18" fill="#1d2b40"/><circle cx="168" cy="72" r="18" fill="#1d2b40"/><circle cx="52" cy="72" r="7" fill="#f0e4cb"/><circle cx="168" cy="72" r="7" fill="#f0e4cb"/></svg><div class="angka"><span id="kan">25</span>%</div><div class="nota" data-layout-allow-overlap>DIUMUMKAN, BELUM BERKUAT KUASA</div></div>', 4)
masuk('#kak', a + .02); js.append(f'      const tarif = {{ v: 25 }}; tl.to(tarif, {{ v: 35, duration: 0.95, ease: "power2.inOut", onUpdate: () => (document.getElementById("kan").textContent = Math.round(tarif.v)) }}, {t0 + .45:.2f});')
js.append(f'      tl.fromTo(".kereta", {{ x: -60 }}, {{ x: 0, duration: 0.7, ease: "power3.out" }}, {a:.2f});')
# 5 Laut Merah
k = '05-laut-merah'; a, z = w(k, 'mendakwa') - .1, Z(k)
label('lsa', 'saudi', a, S[k]['a'] + 1.6, z, 'ARAB SAUDI'); label('lya', 'yaman', a, S[k]['a'] + 1.8, z, 'YAMAN', -30, 20, 5)
klip('lm', a, z, '<div class="kad gelap" id="lmk" style="left:140px;top:960px;width:800px;height:220px"><div class="angka" style="left:50px;top:28px"><span id="lmn">26</span></div><div class="teks" style="left:330px;top:42px"><strong>PERIUK API</strong><em>DAKWAAN PAKATAN SAUDI</em></div></div>', 4)
masuk('#lmk', a + .02); js.append(f'      const periuk = {{ v: 26 }}; tl.to(periuk, {{ v: 0, duration: {TEMPOH_BUANG}, ease: "none", onUpdate: () => (document.getElementById("lmn").textContent = Math.ceil(periuk.v - 0.001)) }}, {MULA_BUANG:.2f});')
# 4 Ukraine
k = '04-ukraine'; a, z = w(k, '48') - .15, Z(k); u = w(k, 'saling') - .1
label('lua', 'kyiv', a, S[k]['a'] + 1.6, z, 'UKRAINE', -40, 0, 5); label('lru', 'rusia', a, S[k]['a'] + 1.8, z, 'RUSIA')
klip('jam', a, u, '<div class="jam" id="jamk"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="94" fill="#f0e4cb"/><circle cx="100" cy="100" r="82" fill="none" stroke="#d8c8a4" stroke-width="14"/><circle id="jamr" cx="100" cy="100" r="82" fill="none" stroke="#d4512b" stroke-width="14" stroke-dasharray="515.3" transform="rotate(-90 100 100)"/></svg><b>48</b><span>JAM</span></div>', 4)
masuk('#jamk', a + .02, .3, 'scale: 0.5'); js.append(f'      tl.fromTo("#jamr", {{ strokeDashoffset: 0 }}, {{ strokeDashoffset: 515.3, duration: {u - a - .3:.2f}, ease: "none" }}, {a + .2:.2f});'); keluar('#jamk', u - .2)
klip('td', u, z, '<div class="kad kecil" id="td1" style="left:110px;top:930px;width:560px;border-left:22px solid #e3a62f"><strong>UKRAINE</strong><em>menuduh Rusia melanggar</em></div><div class="kad kecil" id="td2" style="left:410px;top:1070px;width:560px;border-left:22px solid #46617f"><strong>RUSIA</strong><em>menuduh Ukraine melanggar</em></div>', 4)
masuk('#td1', u + .02, .3, 'x: -200'); masuk('#td2', w(k, 'menuduh'), .3, 'x: 200')
# 3 Kashmir
k = '03-kashmir'; a, z = S[k]['a'] + 1.2, Z(k); m, h = w(k, 'Sekurang-kurangnya') - .1, w(k, 'Lebih') - .1
klip('sejuk', S[k]['a'] + .6, z + .01, '<div id="sejukt"></div>', 1); js.append(f'      tl.fromTo("#sejukt", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.7 }}, {S[k]["a"] + .6:.2f});'); js.append(f'      tl.to("#sejukt", {{ opacity: 0, duration: 0.25 }}, {z - .28:.2f});')
r = random.Random(11); sal = []
for i in range(70): s_ = r.choice((6, 8, 10, 14)); sal.append(f'<i style="left:{r.randint(0, 1070)}px;top:{r.randint(-900, 1500)}px;width:{s_}px;height:{s_}px;opacity:{r.uniform(.5, .95):.2f}"></i>')
klip('salji', S[k]['a'] + .6, z, '<div id="saljit" data-layout-allow-overflow>' + ''.join(sal) + '</div>', 2); js.append(f'      tl.fromTo("#saljit", {{ y: -100, x: -20, opacity: 0 }}, {{ y: 560, x: 50, duration: {z - S[k]["a"] - .62:.2f}, ease: "none" }}, {S[k]["a"] + .6:.2f});'); js.append(f'      tl.to("#saljit", {{ opacity: 1, duration: 0.6 }}, {S[k]["a"] + .62:.2f});')
label('lgu', 'gurez', a + 2, a, z, 'GUREZ', -100); klip('pgu', a, z, '<div class="titik" style="left:%dpx;top:%dpx"></div>' % pos('gurez', a + 2), 8)
klip('ks', m, h, '<div class="kad gelap tengah" id="ksk" style="left:170px;top:880px;width:740px;height:300px"><em>SEKURANG-KURANGNYA</em><strong class="maut">72 MAUT</strong><small>WILAYAH GUREZ, 10 MASIH HILANG</small></div>', 4); js.append(f'      tl.fromTo("#ksk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {m:.2f});')
klip('hl', h, z, '<div class="kad" id="hlk" style="left:140px;top:900px;width:800px;height:270px"><svg id="hel" viewBox="0 0 200 110"><path d="M20 18h130v6H20z" fill="#1d2b40"/><path d="M82 22h6v14h-6z" fill="#1d2b40"/><path d="M40 62c0-18 18-28 44-28h22c10 0 16 6 20 14l58 4V34h8v32l-66 6c-6 14-16 20-32 20H72C52 92 40 80 40 62z" fill="#d4512b"/><path d="M48 60c2-10 12-17 26-18v20z" fill="#f0e4cb"/><path d="M52 100h72v6H52zM66 90h6v12h-6zM102 90h6v12h-6z" fill="#1d2b40"/></svg><div class="teks" style="left:380px;top:52px"><small>LEBIH</small><strong style="font-size:110px">195</strong><em>ORANG DIPINDAHKAN</em></div></div>', 4)
masuk('#hlk', h + .02); js.append(f'      tl.fromTo("#hel", {{ x: -60, y: 14 }}, {{ x: 10, y: -6, duration: {z - h:.2f}, ease: "sine.inOut" }}, {h:.2f});')
# 2 Cuba
k = '02-cuba'; a, z = w(k, 'Serangan') - .1, Z(k); y = w(k, '1961')
label('lwa', 'washington', a, S[k]['a'] + 1.5, z, 'AMERIKA SYARIKAT', -27, 210); label('lha', 'havana', a, w(k, 'Havana') - .1, z, 'HAVANA', 40, -70, 5)
klip('cu', a, z, '<div class="kad gelap tengah" id="cuk" style="left:170px;top:930px;width:740px;height:260px"><em>SERANGAN PERTAMA SEJAK</em><strong class="maut" id="cun">2026</strong></div>', 4)
masuk('#cuk', a + .02); js.append(f'      const tahun = {{ v: 2026 }}; tl.to(tahun, {{ v: 1961, duration: {y - a - .15:.2f}, ease: "power2.inOut", onUpdate: () => (document.getElementById("cun").textContent = Math.round(tahun.v)) }}, {a + .2:.2f});')
# 1 Iran
k = '01-iran'; z = Z(k); m, tr, ba, nn = w(k, 'Amerika') - .1, w(k, 'Trump') - .1, w(k, 'balas') - .25, w(k, 'Namun') - .1
label('lba', 'bandar', ir + 1, ir + .3, nn, 'BANDAR ABBAS <span class="soal">?</span>', -100, 0)
klip('bs', w(k, 'misteri'), m, '<div class="cap" id="bsc" style="left:220px;top:990px"><div>BELUM DISAHKAN</div></div>', 4); cap('#bsc', w(k, 'dilaporkan'))
klip('nf', m, tr, '<div class="kad kecil" id="nf1" style="left:120px;top:920px;width:400px;border-left:22px solid #46617f"><strong>AMERIKA</strong><em>MENAFIKAN</em></div><div class="kad kecil" id="nf2" style="left:560px;top:1020px;width:400px;border-left:22px solid #d4512b"><strong>IRAN</strong><em>MENAFIKAN</em></div>', 4); masuk('#nf1', m + .02, .3, 'x: -200'); masuk('#nf2', w(k, 'Iran', 1) - .05, .3, 'x: 200')
klip('pt', tr, ba, '<div class="kad petik" id="ptk" style="left:110px;top:870px;width:860px;height:320px"><p>“Nothing imminent, but Iran is <mark id="mis">misbehaving</mark>.”</p><small>DONALD TRUMP, 31 DIS 2026</small></div>', 4); masuk('#ptk', tr + .02); js.append(f'      tl.fromTo("#mis", {{ backgroundSize: "0% 100%" }}, {{ backgroundSize: "100% 100%", duration: 0.45, ease: "power2.out" }}, {w(k, "misbehaving"):.2f});')
klip('pi', ba, nn, '<div class="kad gelap petik" id="pik" style="left:110px;top:960px;width:860px;height:220px"><p>“Kami sedia berperang.”</p><small>ABBAS ARAGHCHI, MENTERI LUAR IRAN</small></div>', 4); masuk('#pik', ba + .02)
label('lte', 'tehran', nn + 1.5, nn + .9, z, 'TEHRAN', -90, 0, 4); label('ldo', 'doha', nn + 1.5, w(k, 'Qatar'), z, 'QATAR', 30, 110, 5); label('lri', 'riyadh', nn + 1.5, w(k, 'Arab'), z, 'ARAB SAUDI', 30, -60)
# Malaysia
k = 'malaysia'; a, z = w(k, 'Akta') - .1, Z(k); s_ = w(k, 'Sebar') - .1
klip('kepm', S[k]['a'] + .3, z, '<div class="kep"><div class="jalur" id="jm" style="left:0"><b>MALAYSIA</b><span>MULAI 1 JAN 2027</span></div></div>', 3); masuk('#jm', S[k]['a'] + .35, .35, 'x: -120')
klip('ak', a, s_, '<div class="kad gelap tengah" id="akk" style="left:170px;top:900px;width:740px;height:280px"><em>AKTA JENAYAH SIBER 2026</em><strong class="maut">AKTA 889</strong></div>', 4); masuk('#akk', a + .02)
klip('hk', s_, z, '<div class="kad" id="hkk" style="left:120px;top:830px;width:840px;height:360px"><div class="baris3"><small>SEBAR DEEPFAKE UNTUK MENIPU</small><strong id="h1">HINGGA RM500,000</strong><strong id="h2">HINGGA 7 TAHUN PENJARA</strong><em id="h3">ATAU KEDUA-DUANYA</em></div></div>', 4); masuk('#hkk', s_ + .02)
for i, t_ in (('#h1', w(k, 'RM500')), ('#h2', w(k, 'penjara')), ('#h3', w(k, 'atau'))): cap(i, t_)
# Soalan
k = 'soalan'; a, z = S[k]['a'] + .35, TAMAT; sen = [(n, KEP[x][1]) for x, (n, _, _) in KEP.items()]
klip('so', a, z, '<div class="senarai">' + ''.join(f'<div class="pilih" id="p{n}"><b>{n}</b><span>{x}</span></div>' for n, x in sen) + '</div>', 3)
for i, (n, _) in enumerate(sen): masuk(f'#p{n}', a + .05 + i * .16, .3, 'x: -160')
js.append(f'      tl.fromTo(".pilih b", {{ scale: 1 }}, {{ scale: 1.22, duration: 0.16, yoyo: true, repeat: 1, stagger: 0.07, immediateRender: false }}, {w(k, "Komen"):.2f});')
# kapsyen
kap, n = '', 0
for k, teks in B:
    kata = iter(KATA[k]); blok = []
    for g in teks.split('/'):
        brs = [];
        for l in g.split('|'):
            o = []
            for x in l.split():
                kk, m = next(kata); assert x.strip('*~') == kk, (x, kk)
                if x[0] != '~': o.append((round(S[k]['suara'] + m, 2), kk, x[0] == '*'))
            if o: brs.append(o)
        blok.append(brs)
    assert next(kata, None) is None, k
    for i, brs in enumerate(blok):
        m = brs[0][0][0] - .06; h = blok[i + 1][0][0][0] - .07 if i + 1 < len(blok) else S[k]['z'] - (.02 if k != 'soalan' else 0); n += 1
        kap += f'        <div class="ayat" id="a{n}" data-m="{m:.2f}" data-h="{h:.2f}">' + ''.join('<div class="brs">' + ''.join(f'<span data-t="{t_}"{" data-w=1" if e else ""}>{x}</span>' for t_, x, e in l) + '</div>' for l in brs) + '</div>\n'
aud = '\n'.join(f'      <audio id="s{k}" src="assets/{k}.wav" data-start="{v["suara"]}" data-duration="{v["d"]}" data-track-index="{20 + i % 2}"></audio>' for i, (k, v) in enumerate(S.items()) if v['ada'])
h = open('templat.html').read()
for a, b in (('TAMAT', str(TAMAT)), ('ISI', '\n'.join(isi)), ('AUDIO', aud), ('KAPSYEN', kap), ('JS', '\n'.join(js))): h = h.replace(f'@@{a}@@', b)
os.makedirs('video/assets', exist_ok=True); open('video/index.html', 'w').write(h)
for f in ('hyperframes.json', 'meta.json', 'package.json'): open(f'video/{f}', 'w').write(open(f'alat/projek/{f}').read().replace('@@NAMA@@', '7-berita-2027'))
from concurrent.futures import ThreadPoolExecutor
def setara(k):                                                     # setiap suara ke -15 LUFS, puncak maksimum -1.5 dB
    f = f'suara/{k}.mp3'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    g = -15 - float(r.rsplit('I:', 1)[1].split('LUFS')[0]); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:level=false', '-ar', '48000', f'video/assets/{k}.wav'], check=True); return k, round(g, 1)
if __name__ == '__main__': print(list(ThreadPoolExecutor(4).map(setara, [k for k, v in S.items() if v['ada']])))

# ---------- kesan bunyi (fungsi daripada alat/bunyi.py) ----------
I = '01-iran'; W_ = lambda a, l=-27: (a, 'whoosh(1.35,.55,170,750)', l)
ac = [(b0, 'dum()', -19), *[(b0 + i * .22, 'tik(660)', -31) for i in range(6)]]
for k, (n, _, _) in KEP.items():
    a = S[k]['a']
    if k == '03-kashmir': continue                                  # Kashmir senyap
    ac += [W_(a - .1, -24 if n in (7, 1) else -27), (a + .27, 'dum(.6)', -21)]
ac += [(w('07-uk', 'dijual') + .14, 'cap()', -18), (t0 + .45, 'harga(.95,25,35,1)', -21), (t0 + 1.4, 'ding()', -23), *[(MULA_BUANG + i * TEMPOH_BUANG / 25, 'pan(klik(1100+i*25),0)'.replace('i*25', str(i * 25)), -25) for i in range(26)],
  (w('04-ukraine', '48') + .05, 'jam(2.2,9)', -20), (u + 0, 'whoosh(.5,.6,300,900)', -28), (hv - .1, 'luncur(1.1,.4,-.2)', -20), (hv + 1.0, 'dentum()', -19), (w('02-cuba', 'Serangan') + .1, 'meter(1.5,20)', -25), (w('02-cuba', '1961'), 'cap()', -20),
  (ir, 'dentum()', -19), (ir + .45, 'dentum(1.2)', -22), (w(I, 'dilaporkan') + .14, 'cap()', -18), (m + 0, 'whoosh(.5,.6,300,900)', -28), (tr, 'whoosh(.5,.6,300,900)', -28), (ba, 'whoosh(.5,.6,300,900)', -28), (nn, 'whoosh(1.1,.55,170,650)', -27), (nm, 'luncur(1.1,-.3,.1)', -26),
  W_(S['malaysia']['a'] - .1), (w('malaysia', 'Akta'), 'dum(.6)', -22), (w('malaysia', 'RM500') + .14, 'cap()', -20), (w('malaysia', 'penjara') + .14, 'cap()', -20), (w('malaysia', 'atau') + .14, 'cap()', -22),
  W_(S['soalan']['a'] - .1), *[(S['soalan']['a'] + .4 + i * .16, 'tik(%d)' % (520 + i * 60), -28) for i in range(7)], (w('soalan', 'Komen'), 'ding(988)', -25)]
json.dump(dict(tamat=TAMAT, babak=S, acara=sorted(ac)), open('masa.json', 'w'), indent=1)
print('tamat', TAMAT, {k: (v['a'], v['z']) for k, v in S.items()})
