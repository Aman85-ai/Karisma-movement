#!/usr/bin/env python3
"""Jana video/index.html "Perang Kembali" (gaya kolaj kertas). Guna: python3 bina.py
Ubah kandungan babak dalam BABAK, kapsyen dalam KAPSYEN, masa animasi dalam JS."""
import random, json
TAMAT = 50.4
MASA = [0, 4.0, 10.9, 18.1, 24.88, 29.3, 34.84, 41.4, 44.05, TAMAT]   # mula setiap babak

# perkataan@saat; | = kumpulan kapsyen baru; *kata* = merah
KAPSYEN = """Hari@.086 kedua@.446 *2027.*@.966 | *Perang*@2.726 *kembali.*@3.126 |
Amerika@4.086 Syarikat@4.446 dan@4.886 Israel@5.046 | melancarkan@5.526 *serangan*@6.086 *besar*@6.486 ke@6.886 atas@7.046 Iran.@7.366 |
Israel@8.006 menamakannya@8.486 | Operasi@9.206 *True*@9.766 *Alliance.*@10.086 |
Pengebom@10.966 B-1@11.446 terbang@12.086 | lebih@12.446 *lima*@12.726 *belas*@13.046 *jam*@13.366 secara@13.606 rahsia.@14.006 |
Pegawai@14.726 Amerika@15.046 berkata,@15.446 | bom@16.166 *MOAB*@16.406 turut@16.886 digugurkan.@17.206 |
Sasaran@18.166 utama@18.646 dilaporkan@19.046 | pemimpin@19.659 tertinggi@20.166 Iran,@20.566 | *Mojtaba*@20.966 *Khamenei,*@21.446 di@22.006 Mashhad.@22.166 |
Nasibnya@22.859 *belum*@23.606 *diketahui.*@23.899 |
Media@24.939 Iran@25.126 melaporkan@25.366 | sekurang-kurangnya@26.006 dua@26.806 maut@27.046 | dan@27.486 dua@27.646 puluh@27.846 cedera@28.086 di@28.486 Mashhad.@28.606 |
Iran@29.366 membalas@29.526 dengan@30.086 | *peluru*@30.326 *berpandu*@30.646 ke@31.166 arah@31.286 Israel.@31.446 |
Letupan@32.273 turut@32.726 didengar@32.966 | di@33.366 *Dubai*@33.526 dan@34.006 *Iraq.*@34.166 |
Trump@34.886 mendakwa@35.046 Iran@35.686 membangunkan@35.926 | senjata@36.566 *kimia*@37.046 dan@37.446 *nuklear.*@37.566 |
Iran@38.326 sebelum@38.646 ini@38.966 *menafikan*@39.126 | dakwaan@39.766 senjata@40.166 kimia.@40.566 |
Internet@41.473 Iran@41.686 pula@41.926 | hampir@42.246 *terputus*@42.646 *sepenuhnya.*@43.286 |
Adakah@44.086 ini@44.486 berakhir@44.686 | dalam@45.126 *beberapa*@45.366 *hari,*@45.966 | atau@46.326 *merebak*@46.699 ke@47.046 seluruh@47.206 rantau?@47.526 |
Apa@48.246 *pendapat*@48.486 *anda?*@48.966"""

def sobek(w, h, benih, tepi="tblr", kasar=9, langkah=17):
    """clip-path kertas koyak; tepi yang tidak disenarai kekal lurus."""
    r = random.Random(benih); p = []
    def sisi(n, f, on):
        d = 0
        for i in range(0, n, langkah):
            d = max(0, min(kasar * 1.7, d + r.uniform(-1, 1) * kasar * .8)) if on else 0
            p.append(f(i, d + (r.uniform(0, 3) if on else 0)))
    sisi(w, lambda i, d: (i, d), "t" in tepi); sisi(h, lambda i, d: (w - d, i), "r" in tepi)
    sisi(w, lambda i, d: (w - i, h - d), "b" in tepi); sisi(h, lambda i, d: (d, h - i), "l" in tepi)
    return "polygon(" + ",".join(f"{x:.0f}px {y:.0f}px" for x, y in p) + ")"

n = [0]
def kertas(id, x, y, w, h, isi, warna="krim", tepi="tblr", kelas="", kasar=9):
    """Sekeping kertas koyak (bayang pada luar, koyakan pada dalam)."""
    n[0] += 1
    return (f'<div id="{id}" class="kt {kelas}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" data-layout-allow-overflow data-layout-allow-overlap>'
            f'<div class="in {warna}" style="clip-path:{sobek(w, h, n[0] * 31, tepi, kasar)}" data-layout-allow-overflow data-layout-allow-overlap>{isi}</div></div>')
def gbr(id, f, x, y, w, kelas=""):
    return f'<img id="{id}" class="gb {kelas}" src="assets/foto/{f}.png" alt="" style="left:{x}px;top:{y}px;width:{w}px" data-layout-allow-overflow data-layout-allow-overlap>'
def foto(id, f, x, y, w, h, label, fail=True, pos="50% 50%"):
    """Foto bercetak dengan bingkai putih dan pita."""
    return (f'<div id="{id}" class="foto" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" data-layout-allow-overflow data-layout-allow-overlap>'
            f'<div class="imej" style="background-image:url(assets/foto/{f}.jpg);background-position:{pos}"></div>'
            + (f'<div class="nama">{label}</div>' if label else '') + ('<div class="fail">GAMBAR FAIL</div>' if fail else '') + '<i class="pita"></i></div>')
def teks(id, x, y, w, isi, kelas, gaya=""):
    return f'<div id="{id}" class="t {kelas}" style="left:{x}px;top:{y}px;width:{w}px;{gaya}" data-layout-allow-overlap>{isi}</div>'
def cop(id, x, y, w, isi, saiz):
    return f'<div id="{id}" class="cop" style="left:{x}px;top:{y}px;font-size:{saiz}px" data-layout-allow-overflow data-layout-allow-overlap>{isi}</div>'
def svg(id, isi, kelas=""):
    return f'<svg id="{id}" class="sv {kelas}" viewBox="0 0 1080 1920" data-layout-allow-overflow data-layout-allow-overlap>{isi}</svg>'

PK = json.load(open("alat/peta.json")); PY = 150                       # kedudukan bandar pada peta, peta bermula di y 150
K = {k: (v[0], v[1] + PY) for k, v in PK.items()}
kotak = "".join(f'<path d="M0 {y}H1080" />' for y in range(0, 1920, 60)) + "".join(f'<path d="M{x} 0V1920" />' for x in range(0, 1080, 60))
def pin(id, k, warna="#c8321f"):
    x, y = K[k]
    return f'<g id="{id}"><circle cx="{x}" cy="{y}" r="46" fill="none" stroke="{warna}" stroke-width="8" stroke-dasharray="262 28"/><circle cx="{x}" cy="{y}" r="15" fill="{warna}" stroke="#fff" stroke-width="4"/></g>'
ix, iy = K["iran"]; tx, ty = K["telaviv"]

KALENDAR = ('<div class="kalatas">JANUARI 2027</div><div class="kalno">2</div><div class="kalhari">SABTU</div>')
BABAK = [
    # 1 kalendar koyak
    ("merah", foto("f1", "tehran", 50, 330, 980, 740, "TEHRAN, IRAN", pos="35% 50%")
     + kertas("k1", 60, 180, 960, 116, '<div class="tajuk" style="font-size:72px;line-height:112px">AS + ISRAEL SERANG IRAN</div>', "hitam", kelas="")
     + "".join(f'<div id="kal{s}" class="kal" style="left:265px;top:370px" data-layout-allow-overflow data-layout-allow-overlap><div class="kalin" style="clip-path:{c}" data-layout-allow-overflow data-layout-allow-overlap {"aria-hidden=true" if s == "b" else ""}>{KALENDAR}</div></div>'
               for s, c in (("a", "polygon(0 0,62% 0,55% 9%,60% 21%,50% 33%,56% 47%,44% 60%,50% 74%,40% 87%,44% 100%,0 100%)"),
                            ("b", "polygon(62% 0,100% 0,100% 100%,44% 100%,40% 87%,50% 74%,44% 60%,56% 47%,50% 33%,60% 21%,55% 9%)")))
     + cop("c1a", 175, 385, 780, "PERANG", 232) + cop("c1b", 130, 690, 860, "KEMBALI", 232)),
    # 2 Trump, Eisenkot, fail operasi
    ("krim", '<div class="jalurm" style="top:380px;height:330px"></div>'
     + teks("t2a", 60, 190, 960, "SERANGAN BESAR", "besar", "font-size:126px;line-height:165px")
     + gbr("g2a", "trump", 10, 392, 540) + gbr("g2b", "eisenkot", 540, 352, 510)
     + kertas("n2a", 60, 905, 430, 112, '<div class="nm">DONALD TRUMP<small>Presiden Amerika Syarikat</small></div>', "krim")
     + kertas("n2b", 580, 905, 440, 112, '<div class="nm">GADI EISENKOT<small>Perdana Menteri Israel</small></div>', "krim")
     + f'<div id="fl" class="failm" style="left:90px;top:578px" data-layout-allow-overflow data-layout-allow-overlap><div class="tab">FAIL OPERASI</div><div class="muka"><div class="ketik">Nama operasi yang diberi Israel:</div><div id="op1" class="op">TRUE</div><div id="op2" class="op">ALLIANCE</div></div></div>'),
    # 3 B-1 dan MOAB
    ("biru", svg("s3", '<path id="p3" d="M-40 900C260 760 420 700 600 560S980 300 1140 240" fill="none" stroke="#f0e5cc" stroke-width="9" stroke-dasharray="26 22"/>')
     + gbr("g3", "b1", 150, 300, 780)
     + kertas("k3", 60, 190, 560, 120, '<div class="tajuk" style="font-size:70px;line-height:116px;color:#1c1a18">PENGEBOM B-1</div>')
     + '<div id="l3a" class="fail" style="right:60px;top:1030px">GAMBAR FAIL</div>'
     + teks("t3", 575, 850, 440, "15 JAM+", "tangan", "font-size:100px;color:#ffd873")
     + cop("c3", 90, 870, 420, "RAHSIA", 130)
     + kertas("k3b", 60, 560, 960, 520, '<div class="ketik" style="left:50px;top:40px;position:absolute">GBU-43/B</div><div class="moabt">MOAB</div><div class="moabk">Bom hampir 10 tan</div>', "krim")
     + gbr("g3b", "moab", 110, 732, 860)
     + '<div id="l3" class="fail" style="left:780px;top:985px;right:auto;bottom:auto">GAMBAR FAIL</div>'
     + cop("c3b", 590, 600, 410, "MENURUT<br>PEGAWAI AS", 62)),
    # 4 papan siasatan
    ("gabus", foto("f4b", "mashhad", 560, 560, 460, 400, "MASHHAD, IRAN")
     + kertas("k4", 60, 185, 870, 116, '<div class="tajuk" style="font-size:66px;line-height:112px;color:#1c1a18">SASARAN YANG DILAPORKAN</div>')
     + kertas("k4b", 50, 350, 480, 650, '', "krim") + gbr("g4", "mojtaba", 62, 360, 456)
     + kertas("n4", 40, 925, 510, 130, '<div class="nm">MOJTABA KHAMENEI<small>Pemimpin tertinggi Iran</small></div>', "krim")
     + svg("s4", '<path id="p4" d="M290 362C420 300 680 420 790 556" fill="none" stroke="#c8321f" stroke-width="9" stroke-linecap="round"/><g id="pn4a"><circle cx="290" cy="362" r="18" fill="#c8321f" stroke="#7d1c10" stroke-width="4"/></g><g id="pn4b"><circle cx="790" cy="556" r="18" fill="#c8321f" stroke="#7d1c10" stroke-width="4"/></g>')
     + cop("c4", 165, 705, 820, "NASIB BELUM<br>DIKETAHUI", 140)),
    # 5 mangsa: senyap
    ("hitam", teks("t5a", 90, 380, 430, "2", "angka") + teks("t5b", 90, 720, 430, "maut", "angkak")
     + teks("t5c", 560, 380, 430, "20", "angka") + teks("t5d", 560, 720, 430, "cedera", "angkak")
     + teks("t5e", 90, 880, 900, "Sekurang-kurangnya, di Mashhad.<br>Menurut media Iran (Fars).", "ketik", "color:#d9cfba;text-align:center;font-size:36px;line-height:50px")),
    # 6 peta rata
    ("kraf", f'<div id="pt" class="peta" style="top:{PY}px" data-layout-allow-overflow><img src="assets/peta.svg" alt=""></div>'
     + svg("s6", f'<path id="p6" d="M{ix} {iy}C{ix-180} {iy-260} {tx+260} {ty-270} {tx+34} {ty-52}" fill="none" stroke="#c8321f" stroke-width="17" stroke-linecap="round"/><path id="p6b" d="M{tx+42} {ty-112}L{tx+24} {ty-42}L{tx+96} {ty-52}" fill="none" stroke="#c8321f" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>' + pin("pn6a", "dubai") + pin("pn6b", "baghdad"))
     + teks("l6a", ix - 120, iy - 8, 240, "IRAN", "lb", "font-size:92px;color:#fff")
     + kertas("l6b", 20, ty + 30, 230, 82, '<div class="lbk">ISRAEL</div>')
     + kertas("l6c", K["baghdad"][0] - 95, K["baghdad"][1] + 52, 190, 80, '<div class="lbk">IRAQ</div>')
     + kertas("l6d", K["dubai"][0] + 52, K["dubai"][1] - 42, 210, 80, '<div class="lbk">DUBAI</div>')
     + foto("f6", "misil", 40, 795, 330, 285, "PELURU BERPANDU IRAN", pos="50% 30%")
     + foto("f6b", "dubai", 430, 800, 300, 275, "DUBAI")),
    # 7 dakwaan lawan penafian
    ("merah", teks("t7a", 60, 185, 520, "DAKWAAN AS", "besar", "font-size:104px;line-height:140px;color:#fff")
     + gbr("g7", "trump", 590, 180, 470)
     + kertas("k7a", 60, 350, 500, 104, '<div class="tajuk k" style="line-height:100px">SENJATA KIMIA</div>')
     + kertas("k7b", 60, 470, 560, 104, '<div class="tajuk k" style="line-height:100px">SENJATA NUKLEAR</div>')
     + kertas("nafi", -30, 620, 1140, 1400, '<div class="imejb" style="background-image:url(assets/foto/tehran.jpg)"></div><div class="h7t">PENAFIAN IRAN</div><div class="h7k">Iran sebelum ini menafikan dakwaan senjata kimia.</div><div class="fail" style="right:70px;top:380px">GAMBAR FAIL</div>', "krim", "t", kasar=18)),
    # 8 graf internet
    ("krim", svg("s8", f'<g stroke="#a9bccb" stroke-width="2" fill="none">{kotak}</g><path d="M150 360V980H1000" fill="none" stroke="#1c1a18" stroke-width="9" stroke-linecap="round"/><path id="p8" d="M155 410L300 402L420 418L540 406L610 430L668 905L760 930L870 922L985 930" fill="none" stroke="#c8321f" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>')
     + kertas("k8", 60, 185, 620, 120, '<div class="tajuk" style="font-size:72px;line-height:116px">INTERNET IRAN</div>', "hitam")
     + teks("t8a", 170, 430, 200, "100%", "tangan", "font-size:64px;color:#1c1a18")
     + teks("t8b", 680, 660, 340, "±8%", "tangan", "font-size:190px;color:#c8321f;line-height:220px")
     + teks("t8c", 170, 1000, 800, "Sumber: NetBlocks. Lakaran, bukan data penuh.", "ketik", "font-size:30px;color:#1c1a18")),
    # 9 papan penuh + soalan
    ("gabus", '<div id="papan" data-layout-allow-overflow data-layout-allow-overlap>'
     + foto("f9a", "tehran", 40, 180, 420, 300, "", False) + foto("f9b", "dubai", 640, 170, 400, 300, "", False) + foto("f9c", "telaviv", 40, 760, 380, 300, "", False) + foto("f9d", "mashhad", 660, 770, 380, 300, "", False)
     + gbr("g9a", "trump", 20, 420, 300) + gbr("g9b", "eisenkot", 250, 180, 260) + gbr("g9c", "mojtaba", 790, 420, 260) + gbr("g9d", "b1", 430, 140, 320)
     + svg("s9", '<path id="p9" d="M170 200L690 190L930 470L860 790L230 790L170 200" fill="none" stroke="#c8321f" stroke-width="7"/>') + '</div>'
     + teks("q9", 290, 300, 500, "?", "tangan", "font-size:640px;line-height:640px;color:#c8321f;-webkit-text-stroke:22px #f6eedb;paint-order:stroke fill")
     + kertas("k9a", 40, 900, 490, 150, '<div class="pil">BEBERAPA HARI?</div>', "krim") + kertas("k9b", 550, 900, 490, 150, '<div class="pil" style="color:#fff">MEREBAK?</div>', "merah")),
]

def babak():
    o = []
    for i, (latar, isi) in enumerate(BABAK):
        a = max(0, MASA[i] - .3) if i else 0; b = TAMAT if i == 8 else MASA[i + 1] + .2
        o.append(f'<section id="b{i+1}" class="clip babak" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="{1 + i % 2}" style="z-index:{i+1}" data-layout-allow-overflow>'
                 f'<div id="h{i+1}" class="helaian" data-layout-allow-overflow><div class="alas {latar}" data-layout-allow-overflow></div><div id="m{i+1}" class="kam" data-layout-allow-overflow>{isi}</div></div></section>')
    return "\n".join(o)
def kapsyen():
    o, js, kump = [], [], [[w.rsplit("@", 1) for w in g.split()] for g in KAPSYEN.split("|")]
    for i, g in enumerate(kump):
        a = float(g[0][1]) - .06; b = min(float(kump[i + 1][0][1]) - .06 if i + 1 < len(kump) else TAMAT, TAMAT)
        if i == 0: a = 0
        s = "".join(f'<span id="w{i}_{j}" class="w">{w.strip("*")}</span>' for j, (w, _) in enumerate(g))
        o.append(f'<div id="kp{i}" class="clip kps" data-start="{a:.3f}" data-duration="{b-a-.001:.3f}" data-track-index="5"><div class="kpj">{s}</div></div>')
        js += [[f"#w{i}_{j}", max(0, float(t) - .03), "#b3261a" if w.startswith("*") else "#15130f"] for j, (w, t) in enumerate(g)]
    return "\n".join(o), json.dumps(js)

CSS = """
@font-face{font-family:"Oswald";font-weight:200 700;src:url(assets/font/oswald.woff2)}
@font-face{font-family:"Permanent Marker";src:url(assets/font/permanent-marker-latin-400-normal.woff2)}
@font-face{font-family:"Special Elite";src:url(assets/font/special-elite-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#2a2018}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Oswald",sans-serif;color:#1c1a18}
.babak,.helaian,.alas,.kam,.sv{position:absolute;left:0;top:0;width:1080px;height:1920px}
.babak{overflow:hidden}.helaian{box-shadow:0 0 70px rgba(0,0,0,.6)}
.alas{left:-40px;top:-60px;width:1160px;height:2040px;background-size:100% 100%}
.krim{background-image:url(assets/krim.jpg)}.kraf{background-image:url(assets/kraf.jpg)}.biru{background-image:url(assets/biru.jpg)}
.merah{background-image:url(assets/merah.jpg)}.hitam{background-image:url(assets/hitam.jpg);color:#f6eedb}.gabus{background-image:url(assets/gabus.jpg)}
.kt,.gb,.foto,.t,.cop,.kal,.failm,.peta{position:absolute}
.kt,.gb{filter:drop-shadow(0 12px 9px rgba(0,0,0,.42))}
.in{position:absolute;inset:0;background-size:1080px 1920px}
.sv{overflow:visible}
.tajuk{text-align:center;font-weight:700;letter-spacing:1px;white-space:nowrap}.tajuk.k{font-size:62px;color:#b3261a}
.foto{background:#f8f2e4;padding:16px 16px 62px;box-shadow:0 16px 26px rgba(0,0,0,.45)}
.imej{width:100%;height:100%;background-size:cover}
.nama{position:absolute;left:18px;right:10px;bottom:10px;font-family:"Special Elite";font-size:30px;line-height:40px;white-space:nowrap}
.fail{position:absolute;right:24px;top:24px;background:#1c1a18;color:#fff;font-family:"Special Elite";font-size:28px;line-height:42px;padding:2px 12px 0;white-space:nowrap}
.pita{position:absolute;left:50%;top:-24px;width:150px;height:46px;margin-left:-75px;background:rgba(232,210,150,.82)}
#f6 .nama{font-size:28px;letter-spacing:-1.6px}
.cop{font-weight:700;text-align:center;line-height:1.08;color:#c8321f;border:14px solid #c8321f;border-radius:16px;background:rgba(250,243,228,.93);padding:.04em .16em .08em;letter-spacing:2px;white-space:nowrap}
.kal{width:550px;height:620px;filter:drop-shadow(0 18px 14px rgba(0,0,0,.5))}
.kalin{position:absolute;inset:0;background:#f8f2e4;text-align:center;font-weight:700}
.kalatas{background:#b3261a;color:#fff;font-size:66px;line-height:120px;letter-spacing:3px}
.kalno{font-size:390px;line-height:390px}.kalhari{font-size:62px;line-height:80px;color:#4b443a;letter-spacing:10px}
.jalurm{position:absolute;left:-40px;width:1160px;background:#c8321f}
.besar{font-weight:700;letter-spacing:1px;white-space:nowrap;text-align:center;color:#b3261a}
.nm{font-weight:700;font-size:48px;line-height:54px;text-align:center;padding-top:10px;white-space:nowrap}.nm small{display:block;font-family:"Special Elite";font-weight:400;font-size:30px;line-height:38px}
.failm{width:900px;height:500px;filter:drop-shadow(0 20px 18px rgba(0,0,0,.5))}
.tab{position:absolute;left:30px;top:0;width:330px;height:80px;background:#c99e5c;border-radius:16px 16px 0 0;font-family:"Special Elite";font-size:34px;line-height:62px;text-align:center}
.muka{position:absolute;left:0;top:54px;width:900px;height:446px;background:#dcb673;border-radius:10px;padding:34px 50px}
.ketik{font-family:"Special Elite";font-size:38px;line-height:50px}
.op{font-weight:700;font-size:150px;line-height:165px;color:#9c1f13;letter-spacing:4px;text-align:center}
.tangan{font-family:"Permanent Marker";white-space:nowrap;text-align:center}
.moabt{position:absolute;left:46px;top:74px;font-weight:700;font-size:130px;line-height:140px}.moabk{position:absolute;left:50px;bottom:34px;font-family:"Special Elite";font-size:40px}
.angka{font-weight:700;font-size:300px;line-height:330px;text-align:center;color:#f6eedb}.angkak{font-size:80px;line-height:100px;text-align:center;color:#f6eedb}
.peta{left:0;width:1080px;height:1000px;border-top:12px solid #f8f2e4;border-bottom:12px solid #f8f2e4;box-shadow:0 14px 26px rgba(0,0,0,.4);overflow:hidden}.peta img{position:absolute;left:0;top:-12px;width:1080px}
.lb{font-weight:700;text-align:center;line-height:100px}.lbk{font-weight:700;font-size:50px;line-height:78px;text-align:center}
.imejb{position:absolute;left:0;top:0;width:1140px;height:1400px;background-size:cover;background-position:30% 60%}
.h7t{position:absolute;left:90px;top:60px;background:#f6eedb;color:#1c1a18;font-weight:700;font-size:104px;line-height:130px;padding:0 30px 8px}
.h7k{position:absolute;left:90px;top:225px;width:800px;background:#1c1a18;color:#fff;font-family:"Special Elite";font-size:44px;line-height:60px;padding:16px 26px 8px}
.pil{font-weight:700;font-size:64px;line-height:144px;text-align:center;white-space:nowrap}
#papan{position:absolute;left:0;top:0;width:1080px;height:1920px}
.kps{position:absolute;left:0;top:1110px;width:1080px;height:200px;z-index:40;display:flex;align-items:center;justify-content:center}
.kpj{background:#fbf5e6;box-shadow:0 10px 20px rgba(0,0,0,.45);padding:10px 20px 16px 34px;max-width:1000px;text-align:center;font-weight:700;font-size:64px;line-height:80px;text-transform:uppercase}
.w{display:inline-block;margin-right:16px;color:#746b5d}
#akaun{position:absolute;left:290px;top:1395px;width:500px;text-align:center;z-index:41;background:#1c1a18;color:#fff;font-family:"Special Elite";font-size:32px;line-height:54px;padding-top:4px}
"""
JS = """
const tl=gsap.timeline({paused:true});
// gerak henti (stop motion): setiap langkah ditahan 3 bingkai (10 gambar sesaat)
const H=(e,d)=>{const f=gsap.parseEase(e),n=Math.max(1,Math.round(d*10));return p=>p>=1?1:f(Math.floor(p*n+1e-6)/n)};
const masuk=(s,t,r=0,o={})=>nampak(s,t).fromTo(s,{scale:o.s||1.45,rotation:r+(o.dr??9),x:o.x||0,y:o.y||-30},{scale:1,rotation:r,x:0,y:0,duration:.4,ease:H('power3.out',.4)},t);
const luncur=(s,t,r,x,y,d=.5)=>tl.fromTo(s,{x,y,rotation:r*3},{x:0,y:0,rotation:r,duration:d,ease:H('power3.out',d)},t);
const cop=(s,t,r)=>nampak(s,t).fromTo(s,{scale:2.1,rotation:r},{scale:1,rotation:r,duration:.2,ease:H('power2.in',.2)},t);
const lukis=(s,t,d,e='power1.inOut')=>{const p=document.querySelector(s),L=p.getTotalLength()+20;tl.fromTo(p,{strokeDasharray:L,strokeDashoffset:L},{strokeDashoffset:0,duration:d,ease:H(e,d)},t)};
const nampak=(s,t,d=.01)=>tl.fromTo(s,{opacity:0},{opacity:1,duration:d,ease:'none'},t);
const M=__MASA__;
// helaian baru menutup helaian lama
[[0,1900,2],[1150,0,-3],[0,-1950,2],[-1150,0,3],[0,1900,-2],[1150,0,3],[0,1900,2],[0,-1950,-2]].forEach(([x,y,r],i)=>{const t=M[i+1]-.28;
  if(i===3)nampak('#h5',t,.35);else tl.fromTo('#h'+(i+2),{x,y,rotation:r},{x:0,y:0,rotation:0,duration:.4,ease:H('power2.out',.4)},t)});
// kamera rapat perlahan
for(let i=1;i<9;i++)tl.fromTo('#m'+i,{scale:1},{scale:i===5?1.02:1.045,duration:M[i]-M[i-1]+.2,ease:'none'},M[i-1]);
// 1
tl.set('#k1',{rotation:-1.5},0);tl.set('#f1',{rotation:1.2},0);
tl.fromTo('#kala',{rotation:-3,x:0,y:0},{rotation:-34,x:-700,y:900,duration:.9,ease:H('power2.in',.9)},2.3);
tl.fromTo('#kalb',{rotation:-3,x:0,y:0},{rotation:30,x:760,y:800,duration:.9,ease:H('power2.in',.9)},2.3);
tl.set('#f1 .nama',{opacity:0},2.6);cop('#c1a',2.62,-5);cop('#c1b',3.06,-3);
// 2
luncur('#g2a',4.05,-2,-700,60);masuk('#n2a',4.4,-2);luncur('#g2b',5.0,2,700,60);masuk('#n2b',5.35,2);masuk('#t2a',6.05,-2);
luncur('#fl',8.0,-2,0,1500,.6);tl.to('#g2a',{y:-195,duration:.5,ease:H('power2.inOut',.5)},8.0);tl.to('#g2b',{y:-150,duration:.5,ease:H('power2.inOut',.5)},8.0);tl.to('#t2a',{y:-420,duration:.4,ease:H('power2.in',.4)},7.95);tl.to('.jalurm',{y:-150,duration:.5,ease:H('power2.inOut',.5)},8.0);masuk('#op1',9.74,0,{dr:0,y:0});masuk('#op2',10.06,0,{dr:0,y:0});
// 3
masuk('#k3',10.98,-2);lukis('#p3',11.2,2.6,'none');
tl.fromTo('#g3',{x:-900,y:620,rotation:-118,scale:.72},{x:0,y:-10,rotation:-118,scale:.92,duration:1.5,ease:H('power2.out',1.5)},11.1);
tl.to('#g3',{x:70,y:-50,duration:2,ease:H('none',2)},12.6);
masuk('#t3',12.7,-6);cop('#c3',13.98,-7);
tl.to('#g3',{x:210,y:-250,scale:.55,duration:.5,ease:H('power2.inOut',.5)},14.62);
luncur('#k3b',14.65,-1,0,1400);cop('#c3b',15.4,5);luncur('#g3b',16.3,-2,1100,-60);masuk('#l3',16.5,0,{dr:0});
// 4
masuk('#k4',18.15,-1.5);luncur('#k4b',19.5,-2,-700,0);luncur('#g4',19.6,-2,-700,0);masuk('#n4',20.95,-2);nampak('#pn4a',21.3);
lukis('#p4',21.5,.6);masuk('#f4b',21.95,3);nampak('#pn4b',22.15);cop('#c4',23.55,-6);
// 5 (tenang, tiada gerak henti)
nampak('#t5a',26.75,.35);nampak('#t5b',26.95,.35);nampak('#t5c',27.6,.35);nampak('#t5d',28.0,.35);nampak('#t5e',25.4,.5);
// 6
nampak('#l6a',29.35);masuk('#f6',29.95,-3);lukis('#p6',30.35,.95,'power1.in');lukis('#p6b',31.3,.2);masuk('#l6b',31.4,-3);
cop('#pn6a',33.5,0);masuk('#l6d',33.55,2);masuk('#f6b',33.65,3);cop('#pn6b',34.05,0);masuk('#l6c',34.0,-2);
// 7
luncur('#g7',34.9,2,700,0);masuk('#t7a',35.05,-2);masuk('#k7a',36.55,-2);masuk('#k7b',37.5,1.5);
tl.fromTo('#nafi',{y:1400,rotation:3},{y:0,rotation:-1.5,duration:.5,ease:H('power3.out',.5)},38.25);masuk('.h7t',38.5,-2,{dr:0});masuk('.h7k',38.7,1,{dr:2});
// 8
masuk('#k8',41.5,-2);nampak('#t8a',41.7);lukis('#p8',41.75,1.15,'power1.in');cop('#t8b',42.95,-5);nampak('#t8c',42.0);
// 9
tl.set('#m9',{scale:1},M[8]);
[['#f9a',-5],['#f9b',4],['#f9c',4],['#f9d',-4],['#g9a',-4],['#g9b',3],['#g9c',3],['#g9d',-20]].forEach(([s,r])=>tl.set(s,{rotation:r},0));
tl.fromTo('#papan',{scale:2.1},{scale:1,duration:1.1,ease:H('power2.out',1.1)},43.95);lukis('#p9',44.4,1.2);
masuk('#k9a',45.3,-3);masuk('#k9b',46.66,3);cop('#q9',47.5,-4);
tl.fromTo('#q9',{rotation:-4,scale:1},{rotation:4,scale:1.06,duration:.6,ease:H('sine.inOut',.6),immediateRender:false},48.25);tl.to('#q9',{rotation:-3,scale:1,duration:.6,ease:H('sine.inOut',.6)},48.85);
// kapsyen
__KATA__.forEach(([s,t,c])=>tl.set(s,{color:c},t));
tl.set({}, {}, __TAMAT__);
window.__timelines=window.__timelines||{};window.__timelines['perang']=tl;
"""
if __name__ == "__main__":
    kp, kata = kapsyen()
    js = JS.replace("__MASA__", json.dumps(MASA)).replace("__KATA__", kata).replace("__TAMAT__", str(TAMAT))
    open("video/index.html", "w").write(f"""<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>Perang Kembali</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="perang" data-start="0" data-duration="{TAMAT}" data-width="1080" data-height="1920">
{babak()}
{kp}
<div id="akaun">@penulis_berita_semasa</div>
<audio id="suara" class="clip" src="assets/suara.wav" data-start="0" data-duration="49.3" data-track-index="8" data-volume="1"></audio>
</div><script>{js}</script></body></html>""")
    print("video/index.html siap")
