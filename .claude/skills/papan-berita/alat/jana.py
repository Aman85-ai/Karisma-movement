#!/usr/bin/env python3
"""Jana projek HyperFrames gaya Papan Berita daripada satu fail cerita.json.
Guna: python3 jana.py <folder projek>      (folder mesti ada cerita.json dan assets/)
Hasil: index.html, assets/kesan.wav (kesan bunyi kecil), dan amaran rentak jika ada.
Format cerita.json diterangkan dalam SKILL.md; contoh lengkap dalam contoh/cerita.json."""
import html, importlib.util, json, math, os, shutil, subprocess, sys, wave
import numpy as np
from PIL import ImageFont
SINI = os.path.dirname(os.path.abspath(__file__)); SKILL = os.path.dirname(SINI)
P = os.path.abspath(sys.argv[1]); C = json.load(open(f'{P}/cerita.json')); B = C['babak']; D = C['tempoh']
os.makedirs(f'{P}/assets/fonts', exist_ok=True); shutil.copy(f'{SKILL}/data/Anton-Regular.ttf', f'{P}/assets/fonts/')
for f in os.listdir(f'{SINI}/projek'):
    if not os.path.exists(f'{P}/{f}'):
        open(f'{P}/{f}', 'w').write(open(f'{SINI}/projek/{f}').read().replace('@@NAMA@@', os.path.basename(P)))
if not os.path.exists(f'{P}/.gitignore'): open(f'{P}/.gitignore', 'w').write('renders/\nsnapshots/\n.hyperframes/\nnode_modules/\n')

e = lambda s: html.escape(str(s))
n = lambda x: f'{x:.3f}'.rstrip('0').rstrip('.')
H, J, S, AMARAN = [], [], [], []          # html, js, bunyi, amaran
def js(x): J.append('      ' + x)
def bunyi(t, nama, aras): S.append((max(0, t), nama, aras))
def saiz(teks, lebar, maks):              # saiz Anton supaya teks muat sebaris
    return min(maks, int(lebar / (ImageFont.truetype(f'{SKILL}/data/Anton-Regular.ttf', 100).getlength(str(teks)) / 100)))
def dari(sel, a, b, t, d, ease='power3.out'): js(f'tl.fromTo("{sel}", {{{a}}}, {{{b}, duration: {n(d)}, ease: "{ease}"}}, {n(t)});')
def klip(i, b, isi, kelas='', z=2):
    H.append(f'<div id="{i}" class="clip lapis {kelas}" style="z-index:{z}" data-start="{n(b["mula"])}" data-duration="{n(b["tamat"] - b["mula"])}" data-track-index="2">{isi}</div>')
def tajuk(i, b):                          # tajuk putih besar di atas (y sekitar 330)
    if not b.get('tajuk'): return ''
    t = b.get('tajuk_masa', b['mula'] + .05); dari(f'#{i}-tj', 'opacity: 0, scale: 1.25', 'opacity: 1, scale: 1', t, .18)
    return f'<div id="{i}-tj" class="tajuk anton" data-layout-allow-overlap style="font-size:{saiz(b["tajuk"], 900, 150)}px">{e(b["tajuk"])}</div>'

# ---------- Papan: satu dinding, semua foto berkongsi kedudukan tetap ----------
LX, LY, KW = 1190, 1700, 810
kad = [b for b in B if b['jenis'] in ('foto', 'soalan')]
def pusat(k):                             # susunan ular: baris ganjil dari kanan ke kiri
    r, c = divmod(k, 3); c = 2 - c if r % 2 else c
    return 700 + c * LX, 800 + r * LY
def kamera(k, s=1): x, y = pusat(k); return f'x: {n(540 - s * x)}, y: {n(740 - s * y)}, scale: {n(s)}'
def papan():
    baris = math.ceil(len(kad) / 3); isi = []
    for k, b in enumerate(kad):
        x, y = pusat(k); i = f'kad{k}'; cond = (-1.2, .9, -.7, 1.3)[k % 4]; warna = ('#4d84e0', '#e0a83c', '#d8414b')[k % 3]
        t = b['mula']; m = ''
        if b.get('video'): m = f'<video id="{i}-v" class="clip" muted playsinline src="assets/{e(b["video"])}" data-start="{n(t)}" data-duration="{n(b["tamat"] - t)}" data-track-index="{20 + k}"></video>'
        if b.get('video') and not b.get('gambar'):    # bingkai pegun supaya kad tidak kosong semasa papan didedahkan
            b['gambar'] = b['video'].rsplit('.', 1)[0] + '-pegun.jpg'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.5', '-i', f'{P}/assets/{b["video"]}', '-frames:v', '1', f'{P}/assets/{b["gambar"]}'], check=True)
        if b.get('gambar'): m = f'<img id="{i}-g" src="assets/{e(b["gambar"])}" alt="{e(b.get("nama", ""))}" style="object-position:{b.get("fokus", "50% 30%")}" />' + m
        lab = ''; ya = 850
        if b.get('kredit'): lab += f'<div class="kreditkad">{e(b["kredit"])}</div>'; ya = 880
        if b['jenis'] == 'soalan':
            tb = b.get('butang_masa', t + 1.3); a, z = b.get('butang', ['YA', 'TIDAK'])
            lab += f'<div class="butang anton" id="{i}-ya" style="left:0;background:#16803f">{e(a)}</div><div class="butang anton" id="{i}-no" style="right:0;background:#c5121f">{e(z)}</div>'
            for j, q in enumerate(('ya', 'no')): dari(f'#{i}-{q}', 'opacity: 0, scale: .5', 'opacity: 1, scale: 1', tb + j * .28, .22, 'back.out(1.8)'); bunyi(tb + j * .28, 'klik', -22)
        else:
            for key, dt, mx, kel in (('nama', .45, 92, ''), ('sub', 1.0, 54, ' kecil')):
                if not b.get(key): continue
                fs = saiz(b[key], 740, mx); tt = b.get(key + '_masa', t + dt)
                lab += f'<div class="plat anton{kel}" id="{i}-{key}" data-layout-allow-overlap style="top:{ya}px;font-size:{fs}px"><span>{e(b[key])}</span></div>'; ya += int(fs * 1.28) + 32
                dari(f'#{i}-{key}', 'opacity: 0, y: -24', 'opacity: 1, y: 0', tt, .16)
        isi.append(f'<div class="kad" style="left:{x - KW // 2}px;top:{y - KW // 2}px"><div id="{i}" class="kadisi" style="rotate:{cond}deg"><div class="bingkai">{m}</div><i class="pin" style="background:{warna}"></i></div>{lab}</div>')
    W, T = 700 + 2 * LX + 700, 800 + (baris - 1) * LY + 1200
    H.append(f'<div id="papan" class="lapis" style="z-index:1"><div id="dunia" data-layout-allow-overflow style="width:{W}px;height:{T}px">{"".join(isi)}</div><div class="vignet"></div></div>')
    akhir = None
    for k, b in enumerate(kad):
        t, u = b['mula'], b['tamat']
        if b['jenis'] == 'soalan':        # dedah seluruh papan, kemudian menyelam ke kad terakhir
            s = min(1000 / (2 * LX + KW + 60), 1150 / ((baris - 1) * LY + KW + 260)) if len(kad) > 2 else .42
            x0, y0 = pusat(0); cx = 700 + LX if len(kad) > 2 else 700 + LX / 2; cy = 800 + (baris - 1) * LY / 2
            f = lambda q: f'x: {n(540 - q * cx)}, y: {n(790 - q * cy)}, scale: {n(q)}'
            td = b.get('selam_masa', t + .75)
            js(f'tl.set("#dunia", {{{f(s * 1.06)}}}, {n(t)});'); js(f'tl.to("#dunia", {{{f(s)}, duration: {n(td - t)}, ease: "none"}}, {n(t)});')
            js(f'tl.to("#dunia", {{{kamera(k, .98)}, duration: .5, ease: "power3.inOut"}}, {n(td)});'); js(f'tl.to("#dunia", {{{kamera(k, 1.03)}, duration: {n(max(.1, u - td - .5))}, ease: "none"}}, {n(td + .5)});')
            bunyi(td - .1, 'whoosh', -20); continue
        if akhir is not None and abs(akhir - t) < .02:      # foto bersebelahan: undur sedikit, luncur, masuk
            x1, y1 = pusat(k - 1); x2, y2 = pusat(k); q = .9
            js(f'tl.to("#dunia", {{x: {n(540 - q * (x1 + x2) / 2)}, y: {n(740 - q * (y1 + y2) / 2)}, scale: {q}, duration: .2, ease: "power2.in"}}, {n(t - .2)});')
            js(f'tl.to("#dunia", {{{kamera(k)}, duration: .25, ease: "power3.out"}}, {n(t)});'); mula = t + .25; bunyi(t - .35, 'whoosh_pendek', -24)
        else:
            js(f'tl.set("#dunia", {{{kamera(k, 1.05)}}}, {n(t)});'); js(f'tl.to("#dunia", {{{kamera(k)}, duration: .25, ease: "power3.out"}}, {n(t)});'); mula = t + .25
        nx = kad[k + 1] if k + 1 < len(kad) else None
        hujung = u - (.2 if nx and nx['jenis'] == 'foto' and abs(nx['mula'] - u) < .02 else 0)
        js(f'tl.to("#dunia", {{{kamera(k, 1.04)}, duration: {n(max(.1, hujung - mula))}, ease: "none"}}, {n(mula)});'); akhir = u

# ---------- Babak lain ----------
def latar_isi(i, b):                      # gambar, video, atau latar terbina: api | langit | malam | senja
    d = b['tamat'] - b['mula']
    if b.get('video'): m = f'<video id="{i}-v" class="clip penuh" muted playsinline src="assets/{e(b["video"])}" data-start="{n(b["mula"])}" data-duration="{n(d)}" data-track-index="18"></video>'
    elif b.get('gambar'): m = f'<img class="penuh" src="assets/{e(b["gambar"])}" alt="" style="object-position:{b.get("fokus", "50% 50%")}" />'
    else: m = f'<div class="penuh gaya-{b.get("gaya", "malam")}"></div>'
    js(f'tl.fromTo("#{i}-l", {{scale: 1}}, {{scale: 1.1, duration: {n(d)}, ease: "none"}}, {n(b["mula"])});')
    isi = f'<div id="{i}-l" class="penuh" data-layout-allow-overflow>{m}</div>'
    if b.get('video'): H.append(isi.replace('class="penuh"', 'class="penuh" style="z-index:2"', 1)); isi = ''   # video tidak boleh bersarang dalam babak bermasa
    return isi + '<div class="gelapatas"></div>'
def hook(i, b):
    a, z = b['atas'], b['bawah']; t = b['mula']
    if max(len(a), len(z)) > 26: AMARAN.append(f'hook {i}: tulisan lebih 26 huruf jadi terlalu kecil; pendekkan')
    klip(i, b, latar_isi(i, b) + f'<div id="{i}-h" class="hook anton"><div class="putih" data-layout-allow-overlap style="font-size:{saiz(a, 800, 170)}px">{e(a)}</div><div class="merah" data-layout-allow-overlap style="font-size:{saiz(z, 860, 120)}px">{e(z)}</div></div>')
    dari(f'#{i}-h', 'scale: 1.12', 'scale: 1', t, .25); js(f'tl.to("#{i}-h", {{scale: 1.05, duration: {n(b["tamat"] - t - .25)}, ease: "none"}}, {n(t + .25)});'); bunyi(t, 'dentum', -18)
def latar(i, b): klip(i, b, latar_isi(i, b) + tajuk(i, b))
def telefon(i, b):
    t = b['mula']; d = b['tamat'] - t; f = f'<img src="assets/{e(b["gambar"])}" alt="" />' if b.get('gambar') else f'<b class="anton">{e(b.get("huruf", b["nama"][0]))}</b>'
    fs = saiz(b['nama'], 480, 84)
    klip(i, b, f'''<div class="meja"></div><div id="{i}-m" class="penuh"><div class="kertas"></div><div id="{i}-t" class="fon" style="rotate:6deg"><div class="skrin">
<p class="kecilfon">{e(b.get("atas", "Panggilan masuk"))}</p><div class="bulat"><i id="{i}-r1"></i><i id="{i}-r2"></i><div>{f}</div></div><p class="anton namafon" style="font-size:{fs}px">{e(b["nama"])}</p><p class="kecilfon">{e(b.get("sub", ""))}</p>
<div class="jawab"><span style="background:#e5484d"><svg viewBox="0 0 24 24" style="rotate:135deg"><path d="{IKON["fon"]}"/></svg></span><span style="background:#3fbf62"><svg viewBox="0 0 24 24"><path d="{IKON["fon"]}"/></svg></span></div></div></div></div>''')
    js(f'tl.fromTo("#{i}-m", {{scale: 1}}, {{scale: 1.09, duration: {n(d)}, ease: "none"}}, {n(t)});')
    for k in range(int(d / .9) + 1):      # dering: getar + gelombang setiap 0.9 saat
        q = t + .05 + k * .9
        if q + .85 > b['tamat']: break
        js(f'tl.fromTo("#{i}-t", {{rotation: -1.2}}, {{rotation: 1.2, duration: .05, repeat: 7, yoyo: true, ease: "none", immediateRender: false}}, {n(q)});')
        for j in (1, 2): js(f'tl.fromTo("#{i}-r{j}", {{scale: 1, opacity: .8}}, {{scale: {1.25 + j * .18}, opacity: 0, duration: .75, ease: "power1.out"}}, {n(q + (j - 1) * .08)});')
        bunyi(q, 'dering', -25)
def mikrofon(i, b):
    t = b['mula']; w = ['#d8262f', '#2f6fd0', '#e8c52f', '#1e9e55', '#f2f2f2', '#7a35c9']; nm = b.get('nama', ['BERITA', 'LIVE', 'TV', 'RADIO', 'MEDIA', 'DUNIA'])[:6]; m = ''
    for k, x in enumerate(nm):
        g = '#111' if w[k] in ('#e8c52f', '#f2f2f2') else '#fff'; sd = (k - (len(nm) - 1) / 2)
        m += f'<div class="mik" id="{i}-k{k}" style="left:{n(540 + sd * 165 - 75)}px;top:{[700, 670, 730, 715, 680, 705][k]}px;--r:{n(sd * 3.2)}deg"><div class="batang"></div><div class="kepala"></div><div class="kotak anton" style="background:{w[k]};color:{g}"><span style="font-size:{saiz(x, 118, 46)}px">{e(x)}</span></div></div>'
        dari(f'#{i}-k{k}', 'y: 420', 'y: 0', t + k * .035, .32, 'back.out(1.3)')
    klip(i, b, f'<div class="tirai"></div><div id="{i}-m" class="penuh">{m}<div class="podium"></div></div><i class="kilat" id="{i}-f1" style="left:120px;top:420px"></i><i class="kilat" id="{i}-f2" style="left:760px;top:520px"></i>{tajuk(i, b)}')
    js(f'tl.fromTo("#{i}-m", {{scale: 1}}, {{scale: 1.07, duration: {n(b["tamat"] - t)}, ease: "none"}}, {n(t)});')
    for j, q in ((1, .5), (2, 1.05)):
        if t + q + .3 < b['tamat']: js(f'tl.fromTo("#{i}-f{j}", {{opacity: 1, scale: .6}}, {{opacity: 0, scale: 1.5, duration: .3, immediateRender: false}}, {n(t + q)});'); bunyi(t + q, 'klik', -26)
def neraca(i, b):                         # dua versi cerita: beban bergerak dari kiri ke kanan
    t = b['mula']; d = b['tamat'] - t; L = 330
    def pan(s, teks, w):
        x = 540 + s * L; fs = saiz(teks, 250, 62)
        return f'<div id="{i}-p{"k" if s < 0 else "n"}" class="dulang" style="left:{x - 150}px"><svg viewBox="0 0 300 330"><path d="M150 0 L20 250 M150 0 L280 250" stroke="#d9a83a" stroke-width="5" fill="none"/><path d="M5 250 H295 Q270 318 150 318 Q30 318 5 250Z" fill="#a97818"/><path d="M5 250 H295" stroke="#ffdf8a" stroke-width="6"/></svg><div class="beban anton" style="background:{w};font-size:{fs}px">{e(teks)}</div></div>'
    klip(i, b, f'<div class="lantai"></div><div id="{i}-m" class="penuh">{pan(-1, b["kiri"], "#1f5fbf")}{pan(1, b["kanan"], "#b3141f")}<div class="tiang"></div><div id="{i}-g" class="galang"></div><div class="bola"></div><div class="tapak"></div></div>{tajuk(i, b)}')
    a = 8; dy = L * math.sin(math.radians(a)); half = d * .55
    js(f'tl.fromTo("#{i}-g", {{rotation: {-a}}}, {{rotation: {a}, duration: {n(half)}, ease: "power2.inOut"}}, {n(t + .25)});')
    js(f'tl.fromTo("#{i}-pk", {{y: {n(dy)}}}, {{y: {n(-dy)}, duration: {n(half)}, ease: "power2.inOut"}}, {n(t + .25)});'); js(f'tl.fromTo("#{i}-pn", {{y: {n(-dy)}}}, {{y: {n(dy)}, duration: {n(half)}, ease: "power2.inOut"}}, {n(t + .25)});')
    js(f'tl.fromTo("#{i}-m", {{scale: 1}}, {{scale: 1.05, duration: {n(d)}, ease: "none"}}, {n(t)});'); bunyi(t + .25 + half - .1, 'dum', -24)
def tiket(i, b):                          # timbunan kad dicop satu demi satu
    t = b['mula']; w = ['#1f4fb5', '#15806f', '#8a2fa0', '#c4601a', '#1f4fb5', '#15806f']; m = ''; K = b['kad'][:5]; jar = b.get('jarak', .24)
    for k, x in enumerate(K):
        r = (-5, -2, 3, -3, 1.5)[k]; q = t + .08 + k * jar
        m += f'<div class="tiket" id="{i}-c{k}" data-layout-allow-overlap style="top:{470 + k * 178}px;rotate:{r}deg"><div class="jalur" style="background:{w[k]}">{e(b.get("kepala", "TIKET"))}</div><div class="isitiket anton" style="font-size:{saiz(x, 300 if len(x) < 14 else 620, 92)}px"><span data-layout-allow-overlap data-layout-allow-occlusion>{e(x)}</span></div><div class="bar"></div><div class="cop anton" id="{i}-s{k}" data-layout-allow-overlap><span data-layout-allow-occlusion>{e(b.get("cop", "DIBATALKAN"))}</span></div></div>'
        dari(f'#{i}-c{k}', 'opacity: 0, y: 500', 'opacity: 1, y: 0', q, .2); dari(f'#{i}-s{k}', 'opacity: 0, scale: 1.9', 'opacity: 1, scale: 1', q + .2, .12, 'power3.in'); bunyi(q + .3, 'cap', -22)
    klip(i, b, f'<div class="meja"></div><div id="{i}-m" class="penuh">{m}</div>{tajuk(i, b)}')
    js(f'tl.fromTo("#{i}-m", {{scale: 1}}, {{scale: 1.05, duration: {n(b["tamat"] - t)}, ease: "none"}}, {n(t)});')

# ---------- Peta vektor (Natural Earth 1:50m, domain awam) ----------
ATLAS = None
def negara():
    global ATLAS
    if ATLAS: return ATLAS
    a = json.load(open(f'{SKILL}/data/countries-50m.json')); sc, tr = np.array(a['transform']['scale']), np.array(a['transform']['translate'])
    ark = [np.cumsum(np.array(x), 0) * sc + tr for x in a['arcs']]; o = []
    def ring(r):
        g = [ark[k] if k >= 0 else ark[~k][::-1] for k in r]; return np.concatenate([g[0]] + [q[1:] for q in g[1:]])
    for g in a['objects']['countries']['geometries']:
        poli = [] if not g.get('arcs') else ([g['arcs']] if g['type'] == 'Polygon' else g['arcs'])
        o.append((str(g.get('id', '')), g['properties']['name'], [ring(r) for p in poli for r in p]))
    # Crimea dipindahkan dari Rusia ke Ukraine (pengiktirafan PBB; sama seperti skill video-rekap)
    rus, ukr = (next(x[2] for x in o if x[1] == q) for q in ('Russia', 'Ukraine'))
    k = [r for r in rus if 32 < r[:, 0].min() and r[:, 0].max() < 37 and 44 < r[:, 1].min() and r[:, 1].max() < 46.5]
    assert k, 'poligon Crimea tidak ditemui'
    for r in k: ukr.append(r)
    rus[:] = [r for r in rus if not any(r is q for q in k)]
    ATLAS = o; return o
def peta(i, b):
    t = b['mula']; d = b['tamat'] - t; lon, lat = b['pusat']; W, Hh = 2160, 3840; k = 1080 / math.radians(b['lebar'])
    my = lambda q: np.log(np.tan(np.pi / 4 + np.radians(np.clip(q, -84, 84)) / 2))
    def xy(a, o): return W / 2 + k * np.radians(np.asarray(a) - lon), Hh / 2 - 200 - k * (my(np.asarray(o)) - my(lat))
    fokus = [str(q) for q in b.get('fokus', [])]; kumpul = {False: '', True: ''}; jumpa = set()
    for kod, nama, rings in negara():
        f = kod in fokus or nama in fokus
        if f: jumpa.update({kod, nama})
        for r in rings:
            x, y = xy(r[:, 0], r[:, 1])
            if x.max() < 0 or x.min() > W or y.max() < 0 or y.min() > Hh: continue
            p = [(x[0], y[0])]
            for q in zip(x, y):
                if abs(q[0] - p[-1][0]) + abs(q[1] - p[-1][1]) > 2.5: p.append(q)
            if len(p) > 2: kumpul[f] += 'M' + 'L'.join(f'{a:.0f} {c:.0f}' for a, c in p) + 'Z'
    for q in fokus:
        if q not in jumpa: AMARAN.append(f'peta {i}: negara "{q}" tiada dalam data (guna nama Inggeris atau kod ISO angka)')
    L = ''; zoom = min(.9, d * .35); garis = ''
    for j, r in enumerate(b.get('laluan', [])):
        (x1, y1), (x2, y2) = [tuple(float(v) for v in xy(*r[q])) for q in ('dari', 'ke')]; pj = math.hypot(x2 - x1, y2 - y1); sdt = math.degrees(math.atan2(y2 - y1, x2 - x1)); q = r.get('masa', t + zoom); dr = r.get('tempoh', min(1.2, b['tamat'] - q - .2)); w = r.get('warna', '#ff5a4d')
        garis += f'<defs><mask id="{i}-mk{j}"><line id="{i}-g{j}" x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="#fff" stroke-width="30" stroke-dasharray="{n(pj)}" stroke-dashoffset="{n(pj)}"/></mask></defs><line mask="url(#{i}-mk{j})" x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{w}" stroke-width="7" stroke-dasharray="20 14"/>'
        dari(f'#{i}-g{j}', f'strokeDashoffset: {n(pj)}', 'strokeDashoffset: 0', q, dr, 'power1.inOut')
        L += f'<div class="ikon" id="{i}-i{j}" style="left:{n(x1 - 55)}px;top:{n(y1 - 55)}px"><svg viewBox="-2 -2 28 28" style="rotate:{n(sdt + 90)}deg"><path d="{IKON[r.get("ikon", "pesawat")]}"/></svg></div>'
        js(f'tl.fromTo("#{i}-i{j}", {{x: 0, y: 0}}, {{x: {n(x2 - x1)}, y: {n(y2 - y1)}, duration: {n(dr)}, ease: "power1.inOut"}}, {n(q)});'); bunyi(q, 'whoosh_pendek', -26)
    for j, r in enumerate(b.get('label', [])):
        x, y = (float(v) for v in xy(*r['di'])); q = r.get('masa', t + zoom + j * .5); fs = r.get('saiz', 68); L += f'<div class="titik" style="left:{n(x)}px;top:{n(y)}px"><i id="{i}-o{j}"></i><b></b></div><div class="labelpeta anton" id="{i}-b{j}" style="left:{n(x)}px;top:{n(y - 190)}px;font-size:{fs}px"><span>{e(r["teks"])}</span><u></u></div>'
        dari(f'#{i}-b{j}', 'opacity: 0, y: 40', 'opacity: 1, y: 0', q, .2); js(f'tl.fromTo("#{i}-o{j}", {{scale: .4, opacity: 1}}, {{scale: 2.4, opacity: 0, duration: .7, repeat: {max(0, int((b["tamat"] - q) / .7) - 1)}}}, {n(q)});'); bunyi(q, 'klik', -24)
    klip(i, b, f'<div class="laut"></div><div id="{i}-m" class="petadunia" data-layout-allow-overflow><svg viewBox="0 0 {W} {Hh}"><path d="{kumpul[False]}" fill="#35504a" stroke="#5d7a70" stroke-width="2"/><path d="{kumpul[True]}" fill="#8d8a35" stroke="#f0c03c" stroke-width="5"/>{garis}</svg>{L}</div><div class="gelapatas"></div>{tajuk(i, b)}')
    js(f'tl.fromTo("#{i}-m", {{scale: .55}}, {{scale: 1, duration: {n(zoom)}, ease: "power3.inOut"}}, {n(t)});'); js(f'tl.to("#{i}-m", {{scale: 1.04, duration: {n(d - zoom)}, ease: "none"}}, {n(t + zoom)});'); bunyi(t, 'whoosh', -23)
IKON = {'pesawat': 'M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z', 'panah': 'M12 1l9 21-9-5-9 5z',
        'fon': 'M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z'}

# ---------- Kapsyen pil: perkataan menyala ikut suara ----------
def kapsyen():
    W = C.get('perkataan') or []
    if not W:
        for a, z, teks in C.get('ayat', []):
            q = teks.split(); pj = [len(x) + 2 for x in q]; p = a
            for x, l in zip(q, pj): W.append([round(p, 3), round(p + (z - a) * l / sum(pj), 3), x]); p += (z - a) * l / sum(pj)
    F, G = [], []                         # frasa: putus pada tanda baca dan jeda
    for w in W:
        if not F or F[-1][-1][2][-1] in '.,?!:;' or w[0] - F[-1][-1][1] > .45: F.append([])
        F[-1].append(w)
    panjang = lambda g: len(' '.join(x[2] for x in g))
    for f in F:                           # setiap pil paling banyak 4 perkataan atau 24 huruf, dibahagi sama rata
        for k in range(1, len(f) + 1):
            q = [[] for _ in range(k)]; a = 0
            for x in f: q[min(k - 1, int((a + len(x[2]) / 2) / (panjang(f) + 1) * k))].append(x); a += len(x[2]) + 1
            q = [g for g in q if g]
            if all(len(g) <= 4 and (panjang(g) <= 24 or len(g) == 1) for g in q): break
        G += q
    h = ''
    for k, g in enumerate(G):
        a = g[0][0]; z = min(G[k + 1][0][0] if k + 1 < len(G) else D, g[-1][1] + .6)
        h += f'<div class="pil" id="pil{k}"><p>' + ''.join(f'<span id="p{k}-{j}">{e(x[2])}</span>' for j, x in enumerate(g)) + '</p></div>'
        js(f'tl.fromTo("#pil{k}", {{opacity: 0}}, {{opacity: 1, duration: .08}}, {n(a)});')
        for j, x in enumerate(g): js(f'tl.to("#p{k}-{j}", {{color: "#ffffff", duration: .06}}, {n(x[0])});')
        if z < D - .05: js(f'tl.set("#pil{k}", {{opacity: 0}}, {n(z)});')
    if h: H.append(f'<div id="kapsyen" class="clip lapis" style="z-index:9" data-start="0" data-duration="{n(D)}" data-track-index="9" data-layout-allow-overlap>{h}</div>')

JENIS = dict(hook=hook, latar=latar, telefon=telefon, mikrofon=mikrofon, neraca=neraca, tiket=tiket, peta=peta)
lalu = 0
for k, b in enumerate(B):
    d = b['tamat'] - b['mula']
    if abs(b['mula'] - lalu) > .02: AMARAN.append(f'babak {k + 1}: mula {b["mula"]} tetapi babak sebelumnya tamat {lalu} (lompang atau bertindih)')
    if d > 4.3: AMARAN.append(f'babak {k + 1} ({b["jenis"]}): {d:.1f} saat, terlalu lama untuk gaya ini (sasaran 1.5 hingga 4)')
    lalu = b['tamat']
    if b['jenis'] in JENIS: JENIS[b['jenis']](f'b{k}', b)
    elif b['jenis'] not in ('foto', 'soalan'): sys.exit(f'babak {k + 1}: jenis "{b["jenis"]}" tidak dikenali')
if abs(lalu - D) > .02: AMARAN.append(f'babak terakhir tamat {lalu}, tetapi tempoh {D}')
if kad: papan()
kapsyen()
if C.get('kulit'):                        # bingkai pertama = cover (0.1 saat), seperti video asal
    q = C['kulit']; g = f'<img class="penuh" src="assets/{e(q["gambar"])}" alt="" />' if q.get('gambar') else '<div class="penuh gaya-merah"></div>'
    klip('kulit', dict(mula=0, tamat=.1), f'{g}<div class="hook anton tengah"><div class="putih" data-layout-allow-overlap style="font-size:{saiz(q["atas"], 860, 200)}px">{e(q["atas"])}</div><div class="merah" data-layout-allow-overlap style="font-size:{saiz(q["bawah"], 900, 160)}px">{e(q["bawah"])}</div></div>', z=12)
if C.get('akaun'): H.append(f'<div id="akaun" class="clip lapis" style="z-index:8" data-start="0" data-duration="{n(D)}" data-track-index="8"><p data-layout-allow-overlap><span>{e(C["akaun"])}</span></p></div>')

# ---------- Kesan bunyi kecil (guna semula penjana skill video-rekap) ----------
sp = importlib.util.spec_from_file_location('bn', f'{SKILL}/../video-rekap/alat/bunyi.py'); bn = importlib.util.module_from_spec(sp); sp.loader.exec_module(bn)
def dering(): t = bn.masa(.4); return bn.pan((np.sin(2 * np.pi * 1050 * t) + np.sin(2 * np.pi * 1320 * t) * .7) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, t * 200) * np.minimum(1, (.4 - t) * 30), 0)
BUAT = dict(whoosh=lambda: bn.whoosh(.9, .6, 180, 900), whoosh_pendek=lambda: bn.whoosh(.6, .55, 200, 1100), dum=bn.dum, dentum=lambda: bn.dentum(1.3), cap=bn.cap, klik=lambda: bn.pan(bn.klik(), 0), dering=dering)
if C.get('bunyi', True):
    fx = np.zeros((int(D * bn.SR), 2))
    for t, nm, aras in S:
        i = int(t * bn.SR); x = BUAT[nm](); x = x * bn.db(aras - bn.kuat(x)); x = x[:max(0, len(fx) - i)]; fx[i:i + len(x)] += x
    fx = np.clip(fx, -.7, .7); fx[-2400:] *= np.linspace(1, 0, 2400)[:, None]
    with wave.open(f'{P}/assets/kesan.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(bn.SR); w.writeframes((fx * 32767).astype('<i2').tobytes())
    H.append(f'<audio id="kesan" src="assets/kesan.wav" data-start="0" data-duration="{n(D)}" data-track-index="30" data-volume="1"></audio>')
if C.get('suara'): H.append(f'<audio id="suara" src="assets/{e(C["suara"])}" data-start="{n(C.get("suara_mula", 0))}" data-duration="{n(D - C.get("suara_mula", 0))}" data-track-index="31" data-volume="1"></audio>')

T = open(f'{SKILL}/templat.html').read()
for a, z in (('@@TAJUK@@', e(C.get('tajuk', 'Papan Berita'))), ('@@TEMPOH@@', n(D)), ('@@BADAN@@', '\n'.join(H)), ('@@JS@@', '\n'.join(J))): T = T.replace(a, z)
open(f'{P}/index.html', 'w').write(T)
print(f'Siap: {P}/index.html | {len(B)} babak, {D} saat, purata {D / len(B):.1f} saat sebabak, {len(kad)} kad pada papan')
for a in AMARAN: print('AMARAN:', a)
